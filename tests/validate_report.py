# -*- coding: utf-8 -*-
"""
validate_report.py - structural quality-gate validator for reports produced by
the `smart-agriculture-planting-plan` skill.

This is a static validator (no LLM, no network): it parses a markdown report and
checks every Quality Gate from skills/main.md against the report. It is the
deterministic regression backbone used by tests/run_scenarios.py and by CI to
confirm that an agent-produced (or golden) report conforms to the contract.

Modes (select which gate set applies):
  happy       - full evaluation report (all gates).
  ambiguous   - intake-clarification path; expects a clarifying-questions block.
  offline     - degraded mode; expects an explicit fallback label.
  challenge   - expects >=3 counter-arguments AND at least one score revision.
  roadmap     - roadmap-only request; expects the prioritized roadmap ranked.

Exit code: 0 if all gates pass, 1 if any fail. Prints a per-gate result table.

Usage:
  python tests/validate_report.py --report path/to/report.md --mode happy
  python tests/validate_report.py --report golden/scenario1_report.md --mode happy
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from dataclasses import dataclass, field

DIMENSIONS = [
    "crop-climate fit",
    "soil & nutrient suitability",
    "sowing-window timing",
    "water & irrigation plan",
    "pest/disease risk",
    "rotation & sustainability",
]

FRAMEWORKS = [
    "fao good agricultural practices",
    "gap",
    "growing degree days",
    "gdd",
    "soil triangle",
    "npk",
    "integrated pest management",
    "ipm",
    "crop rotation",
    "companion planting",
    "usda hardiness",
    "agro-ecological zoning",
    "aez",
    "water-use efficiency",
    "irrigation scheduling",
    "fao-56",
]

TIER_RE = re.compile(r"tier[-_ ]?([123])", re.I)
FALLBACK_RE = re.compile(r"(fallback|second-knowledge-brain|degraded)", re.I)


@dataclass
class GateResult:
    name: str
    passed: bool
    detail: str = ""


@dataclass
class Report:
    text: str
    lower: str = field(init=False)

    def __post_init__(self) -> None:
        self.lower = self.text.lower()

    def has_section(self, name: str) -> bool:
        return re.search(rf"^#+\s*.*\b{re.escape(name)}\b", self.lower, re.M) is not None

    def section(self, name: str) -> str:
        """Return the body of the header whose line contains `name` (word
        match, case-insensitive). The body runs until the next header at the
        SAME or HIGHER level (so subsections are included), or end of file."""
        lines = self.text.splitlines()
        start = None
        level = 0
        for i, line in enumerate(lines):
            m = re.match(r"^(#+)\s+(.*)$", line)
            if m:
                hdr = m.group(2).lower()
                if re.search(rf"\b{re.escape(name)}\b", hdr):
                    start = i + 1
                    level = len(m.group(1))
                    break
        if start is None:
            return ""
        body: list[str] = []
        for line in lines[start:]:
            m = re.match(r"^(#+)\s+", line)
            if m and len(m.group(1)) <= level:
                break
            body.append(line)
        return "\n".join(body)

    def _table_header(self, section: str) -> dict[str, int]:
        """Map column-name -> index from the first header row that contains
        a 'dimension' column. Returns {} if no usable header found."""
        for line in section.splitlines():
            if not line.strip().startswith("|") or "---" in line:
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            joined = " ".join(cells).lower()
            if "dimension" not in joined and not any(
                    d in joined for d in DIMENSIONS):
                continue
            mapping = {}
            for i, c in enumerate(cells):
                cl = c.lower()
                if "dimension" in cl or any(d in cl for d in DIMENSIONS):
                    mapping.setdefault("dim", i)
                if "weight" in cl:
                    mapping["weight"] = i
                if "score" in cl:
                    mapping["score"] = i
            return mapping
        return {}

    def find_score_rows(self) -> list[dict]:
        """Parse rows of the Scoring Table using a column header map. Each row
        yields dim, weight, score. Robust to column reordering."""
        rows = []
        section = self.section("scoring table")
        if not section:
            section = self.text
        header = self._table_header(section)
        if not header:
            return rows
        dim_idx = header["dim"]
        weight_idx = header.get("weight", dim_idx + 1)
        score_idx = header.get("score", dim_idx + 2)
        for line in section.splitlines():
            if not line.strip().startswith("|") or "---" in line:
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) <= max(dim_idx, weight_idx, score_idx):
                continue
            joined = cells[dim_idx].lower()
            dim = next((d for d in DIMENSIONS if d in joined), None)
            if not dim:
                continue
            score = self._first_float(cells[score_idx], r"\b([0-5](?:\.5)?)\b")
            weight = self._first_float(cells[weight_idx], r"\b(0?\.\d+|1(?:\.0+)?|0)\b")
            rows.append({"dim": dim, "score": score, "weight": weight,
                         "raw": " ".join(cells)})
        return rows

    @staticmethod
    def _first_float(cell: str, pattern: str) -> float | None:
        m = re.search(pattern, cell)
        if not m:
            return None
        try:
            return float(m.group(1))
        except ValueError:
            return None

    def overall_score(self) -> float | None:
        m = re.search(r"weighted mean[^:]*:\s*([0-5](?:\.\d+)?)\s*/\s*5",
                      self.lower)
        if m:
            return float(m.group(1))
        m = re.search(r"overall score[^:]*:\s*([0-5](?:\.\d+)?)\s*/\s*5",
                      self.lower)
        return float(m.group(1)) if m else None

    def count_counterargs(self) -> int:
        section = self.section("challenge") or self.section("counter") or self.text
        # numbered table rows or bullet items mentioning counter-argument
        rows = len(re.findall(r"^\s*\|\s*\d+\s*\|", section, re.M))
        bullets = len(re.findall(r"^\s*[-*]\s+.*(counter|rebut|challenge|failure)",
                                 section, re.I | re.M))
        explicit = len(re.findall(r"counter-argument", section, re.I))
        return max(rows, bullets, explicit) if (rows or bullets or explicit) else 0

    def roadmap_rows(self) -> list[str]:
        section = self.section("roadmap") or self.section("prioritized")
        return [ln for ln in section.splitlines()
                if ln.strip().startswith("|") and "---" not in ln and "recommendation" not in ln.lower()]


# ---------------------------------------------------------------------------
# Gate checks
# ---------------------------------------------------------------------------

def gate_dimensions_scored(r: Report) -> GateResult:
    rows = r.find_score_rows()
    found = {row["dim"] for row in rows}
    missing = [d for d in DIMENSIONS if d not in found]
    passed = not missing
    return GateResult("All 6 dimensions scored", passed,
                      f"found={sorted(found)}" if passed else f"missing={missing}")


def gate_citations_or_fallback(r: Report) -> GateResult:
    rows = r.find_score_rows()
    bad = []
    for row in rows:
        if row["score"] is None:
            bad.append(f"{row['dim']}: no score")
            continue
        # citation present if row has a tier label or a url/doi or fallback
        has_cite = bool(TIER_RE.search(row["raw"]) or
                        re.search(r"https?://|doi:|10\.\d{4,}", row["raw"]) or
                        FALLBACK_RE.search(row["raw"]))
        if not has_cite:
            bad.append(f"{row['dim']}: no citation/fallback")
    return GateResult("Every score cited or fallback-labeled", not bad,
                      "ok" if not bad else "; ".join(bad))


def gate_framework_applied(r: Report) -> GateResult:
    applied = [f for f in FRAMEWORKS if f in r.lower]
    return GateResult(">=1 named framework applied", len(applied) >= 1,
                      f"frameworks={applied[:6]}" if applied else "none found")


def gate_weights_sum(r: Report) -> GateResult:
    rows = [row for row in r.find_score_rows() if row["weight"] is not None]
    if not rows:
        return GateResult("Weights sum to 1.0", False, "no weights parsed")
    total = sum(row["weight"] for row in rows)
    passed = abs(total - 1.0) <= 0.05
    return GateResult("Weights sum to 1.0", passed,
                      f"sum={total:.3f} (rows={len(rows)})")


def gate_challenge(r: Report) -> GateResult:
    n = r.count_counterargs()
    return GateResult("Challenge: >=3 counter-arguments", n >= 3,
                      f"count={n}")


def gate_roadmap_impact_effort(r: Report) -> GateResult:
    rows = r.roadmap_rows()
    if len(rows) < 1:
        return GateResult("Roadmap items carry impact+effort", False, "no roadmap rows")
    bad = []
    for ln in rows:
        has_impact = bool(re.search(r"\b(High|Medium|Low|H|M|L)\b", ln, re.I))
        has_effort = len(re.findall(r"\b(High|Medium|Low|H|M|L)\b", ln, re.I)) >= 2
        if not (has_impact and has_effort):
            bad.append(ln.strip()[:60])
    return GateResult("Roadmap impact+effort", not bad,
                      "ok" if not bad else f"{len(bad)} rows missing ratings")


def gate_reconciliation(r: Report) -> GateResult:
    rows = [row for row in r.find_score_rows()
            if row["score"] is not None and row["weight"] is not None]
    if not rows:
        return GateResult("Score reconciliation", False, "no scored/weighted rows")
    computed = sum(row["score"] * row["weight"] for row in rows)
    overall = r.overall_score()
    if overall is None:
        return GateResult("Score reconciliation", False, "no overall score found")
    passed = abs(computed - overall) <= 0.5
    return GateResult("Overall reconciles within +/-0.5", passed,
                      f"computed={computed:.2f} stated={overall:.2f}")


def gate_offline_label(r: Report) -> GateResult:
    found = bool(FALLBACK_RE.search(r.text))
    return GateResult("Offline fallback label present", found,
                      "labeled" if found else "MISSING fallback/degraded label")


def gate_clarifying_questions(r: Report) -> GateResult:
    section = r.section("clarif") or r.section("intake") or r.text
    qs = re.findall(r"^\s*[-*]\s+.*\?", section, re.M)
    return GateResult("Clarifying questions present", len(qs) >= 1,
                      f"questions={len(qs)}")


def gate_score_revision(r: Report) -> GateResult:
    section = r.section("revision") or r.section("challenge") or r.text
    revised = bool(re.search(r"(old|new|->|→|revis)", section, re.I))
    return GateResult("At least one score revision", revised,
                      "revision documented" if revised else "no revision found")


def gate_roadmap_only(r: Report) -> GateResult:
    has_roadmap = r.has_section("roadmap") or r.has_section("prioritized")
    # roadmap-only should NOT include a full scoring table section header
    has_full_table = r.has_section("scoring table")
    ranked = bool(re.search(r"impact\s*desc|effort\s*asc|do-first|prioritized",
                            r.lower))
    passed = has_roadmap and (not has_full_table) and ranked
    return GateResult("Roadmap-only shape", passed,
                      f"roadmap={has_roadmap} table={has_full_table} ranked={ranked}")


MODE_GATES = {
    "happy":     [gate_dimensions_scored, gate_citations_or_fallback,
                  gate_framework_applied, gate_weights_sum, gate_challenge,
                  gate_roadmap_impact_effort, gate_reconciliation],
    "ambiguous": [gate_clarifying_questions, gate_framework_applied],
    "offline":   [gate_dimensions_scored, gate_citations_or_fallback,
                  gate_offline_label, gate_reconciliation],
    "challenge": [gate_dimensions_scored, gate_challenge, gate_score_revision,
                  gate_reconciliation],
    "roadmap":   [gate_roadmap_impact_effort, gate_roadmap_only],
}


def validate(report_path: str, mode: str) -> int:
    if not os.path.exists(report_path):
        print(f"FAIL: report not found: {report_path}")
        return 2
    with open(report_path, "r", encoding="utf-8") as f:
        text = f.read()
    report = Report(text)
    gates = MODE_GATES.get(mode)
    if gates is None:
        print(f"FAIL: unknown mode '{mode}'. valid: {list(MODE_GATES)}")
        return 2
    results = [g(report) for g in gates]
    width = max(len(g.name) for g in results)
    all_pass = True
    print(f"=== validate_report :: mode={mode} :: {os.path.basename(report_path)} ===")
    for g in results:
        mark = "PASS" if g.passed else "FAIL"
        if not g.passed:
            all_pass = False
        print(f"  [{mark}] {g.name.ljust(width)}  {g.detail}")
    print("=== " + ("ALL GATES PASSED" if all_pass else "ONE OR MORE GATES FAILED") + " ===")
    return 0 if all_pass else 1


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Quality-gate validator for "
                                           "smart-agriculture-planting-plan reports.")
    p.add_argument("--report", required=True, help="Path to the markdown report to validate.")
    p.add_argument("--mode", required=True, choices=list(MODE_GATES),
                   help="Scenario mode selecting the gate set.")
    args = p.parse_args(argv)
    return validate(args.report, args.mode)


if __name__ == "__main__":
    sys.exit(main())


