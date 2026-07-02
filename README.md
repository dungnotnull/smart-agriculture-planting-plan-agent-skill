# Smart Agriculture Planting Plan Agent Skill

> A research-first, evidence-graded Claude Skill that builds and scores
> planting plans tuned to **season, soil and local climate**, then returns a
> prioritized improvement roadmap grounded in named, citable agronomic
> frameworks.

**Skill name:** `smart-agriculture-planting-plan`
**Cluster:** `science-industry` (Science, Engineering & Industry)
**Idea:** #81
**Status:** All development phases 0–5 complete — production-grade, opensource-ready.

---

## Table of Contents
- [Why this skill](#why-this-skill)
- [What it does](#what-it-does)
- [How it works (harness flow)](#how-it-works-harness-flow)
- [Scoring dimensions & frameworks](#scoring-dimensions--frameworks)
- [Sub-skills](#sub-skills)
- [Quality gates](#quality-gates)
- [Repository structure](#repository-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Testing](#testing)
- [Self-improving knowledge pipeline](#self-improving-knowledge-pipeline)
- [Cross-skill cluster wiring](#cross-skill-cluster-wiring)
- [Output format](#output-format)
- [Calibration & reproducibility](#calibration--reproducibility)
- [Roadmap](#roadmap)
- [License](#license)
- [Contributing](#contributing)

---

## Why this skill

Farmers often plant without matching crop choice, soil condition and climate
windows to the local agro-ecology — losing yield to mistimed sowing, water
stress at critical stages, nutrient imbalance, or preventable pest outbreaks.
This skill acts as an **agronomist and precision-agriculture specialist** that:

- Profiles the field (agro-ecological zone, soil, water, rotation history).
- Selects the right **named world-renowned frameworks** for the case.
- Gathers and **grades evidence** (Systematic Review > Meta-Analysis > RCT >
  Cohort > Expert Opinion > Blog).
- Scores the plan across **six dimensions** (0–5, weighted).
- **Challenges its own conclusions** before emitting anything.
- Returns a **prioritized, calendar-sequenced improvement roadmap** ranked by
  impact × effort.

It never answers from memory alone when a search is possible, and it refuses to
emit a deliverable if any Quality Gate fails.

---

## What it does

Given a user request such as *"Evaluate and score my dry-season chili planting
plan"* (optionally with a planting plan, soil-test report, irrigation schedule
or rotation log attached), the skill runs a six-stage harness and produces a
professional evaluation report containing:

1. An executive summary with the overall weighted score and top strengths/fixes.
2. A scoring table across all six dimensions with framework anchors and citations.
3. Detailed per-dimension findings.
4. A devil's-advocate challenge dossier (≥3 counter-arguments, with revisions).
5. A prioritized improvement roadmap (impact/effort ranked, framework-traced).
6. A seasonal calendar timeline linking actions to recommendations.
7. A graded source list.

It also supports an **intake-clarification path** (asks ≤5 targeted questions
instead of fabricating missing data), a **degraded/offline mode** (falls back to
the self-improving knowledge base and labels every citation), and a
**roadmap-only mode** (returns just the prioritized list when asked *"what
should I fix first?"*).

---

## How it works (harness flow)

```
USER INPUT (request + optional artifact)
   |
   v
[Stage 1] sub-evaluation-framework-selector  ->  scoped planting profile
   |                                          (AEZ, USDA zone, crop set, GAP/IPM rubric)
   v
[Stage 2] sub-scoring-engine  ->  framework lock
   |                          (active frameworks, weights, 0/2/5 anchors, evidence policy)
   v
[Stage 3] RESEARCH  ->  evidence pack
   |   WebSearch / WebFetch (graded by tier)   (fallback: SECOND-KNOWLEDGE-BRAIN.md)
   v
[Stage 4] sub-improvement-roadmap  ->  6-dimension scores + prioritized roadmap
   |                                                (weighted mean + calendar + reconciliation)
   v
[Stage 5] sub-quality-reviewer  ->  challenge dossier
   |                          (>=3 counter-arguments; rotation/water/regulation checks; revisions)
   v
[Stage 6] MAIN HARNESS  ->  final deliverable
                            (report — emitted only if ALL Quality Gates pass)
```

Each stage has its own quality gate and consumes the previous stage's structured
output. The next stage never starts until the previous gate passes.

---

## Scoring dimensions & frameworks

Each plan is scored 0–5 across six dimensions. The overall score is the
**weighted mean** (weights are locked from the scoped profile in Stage 2 — never
a flat 1/6). Every dimension maps to at least one named framework.

| # | Dimension | Primary framework | Supporting framework(s) |
|---|-----------|-------------------|------------------------|
| 1 | Crop-climate fit | USDA hardiness & agro-ecological zoning | GDD & phenology |
| 2 | Soil & nutrient suitability | Soil triangle & nutrient (NPK) management | FAO Good Agricultural Practices (GAP) |
| 3 | Sowing-window timing | GDD & phenology | USDA hardiness & agro-ecological zoning |
| 4 | Water & irrigation plan | Water-use efficiency / irrigation scheduling (FAO-56) | FAO Good Agricultural Practices (GAP) |
| 5 | Pest/disease risk (IPM) | Integrated Pest Management (IPM) | Crop rotation & companion planting |
| 6 | Rotation & sustainability | Crop rotation & companion planting | FAO Good Agricultural Practices (GAP) |

**The seven named frameworks:**
1. FAO Good Agricultural Practices (GAP)
2. Growing Degree Days (GDD) & phenology
3. Soil triangle & nutrient (NPK) management
4. Integrated Pest Management (IPM)
5. Crop rotation & companion planting
6. USDA hardiness & agro-ecological zoning
7. Water-use efficiency / irrigation scheduling (FAO-56)

---

## Sub-skills

| Sub-skill | Stage | Purpose |
|-----------|-------|---------|
| [`sub-evaluation-framework-selector`](skills/sub-evaluation-framework-selector.md) | 1 | Scope the agro-ecological zone, candidate crop set and the GAP/IPM rubric. |
| [`sub-scoring-engine`](skills/sub-scoring-engine.md) | 2 | Lock frameworks, dimension weights, 0/2/5 anchors and the evidence-grade policy. |
| [`sub-improvement-roadmap`](skills/sub-improvement-roadmap.md) | 4 | Score six dimensions and build the calendar-sequenced, prioritized roadmap. |
| [`sub-quality-reviewer`](skills/sub-quality-reviewer.md) | 5 | Devil's-advocate challenge; rotation, water and regulation checks; revisions. |

A shared contract — [`skills/_shared-scoring-roadmap.md`](skills/_shared-scoring-roadmap.md) —
defines the canonical scoring schema, weight rules, roadmap row format,
challenge phase and evidence policy once, so the cluster stays DRY.

---

## Quality gates

All of the following must pass before the harness emits any deliverable. If any
gate fails, the skill returns the failing gate and what is needed to pass — it
does not emit a partial report.

- [ ] Every one of the six dimensions is scored with a cited source or an
      explicit `SECOND-KNOWLEDGE-BRAIN` fallback label.
- [ ] At least one named framework is explicitly applied (and the
      framework→dimension coverage matrix is complete — all six covered).
- [ ] Dimension weights sum to 1.0 and each has a written rationale.
- [ ] Challenge phase documented with ≥3 counter-arguments; rotation, water and
      regulation checks performed explicitly.
- [ ] Every roadmap item carries Impact + Effort + framework basis + expected
      lift and is ranked impact DESC, effort ASC.
- [ ] Score reconciliation run both before and after the challenge, with the
      delta documented.
- [ ] Graceful-degradation label present if any research tool was unavailable.
- [ ] No fabricated data; every missing blocker was a question, not a guess.

These gates are enforced deterministically by the test validator
(see [Testing](#testing)).

---

## Repository structure

```
smart-agriculture-planting-plan-agent-skill/
├── CLAUDE.md                                  # skill manifest / agent context
├── CLUSTER-SHARED.md                          # science-industry cross-skill wiring
├── PROJECT-detail.md                          # full technical specification
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md      # phase roadmap (all phases 100%)
├── SECOND-KNOWLEDGE-BRAIN.md                  # self-improving knowledge base
├── README.md                                  # this file
├── .gitignore
├── skills/
│   ├── main.md                                # main harness + workflow + output format
│   ├── sub-evaluation-framework-selector.md   # Stage 1 sub-skill
│   ├── sub-scoring-engine.md                  # Stage 2 sub-skill
│   ├── sub-improvement-roadmap.md             # Stage 4 sub-skill
│   ├── sub-quality-reviewer.md                # Stage 5 sub-skill
│   └── _shared-scoring-roadmap.md             # shared cluster contract
├── tools/
│   ├── knowledge_updater.py                   # weekly knowledge pipeline (CLI)
│   └── requirements.txt                       # optional crawl4ai dependency
└── tests/
    ├── test-scenarios.md                      # 5-scenario specification
    ├── README.md                              # test suite documentation
    ├── calibration_notes.md                   # anchors, weight rules, reference scores
    ├── validate_report.py                     # static quality-gate validator
    ├── run_scenarios.py                       # scenario runner
    ├── fixtures/                              # 5 input artifacts
    │   ├── scenario1_happy_path.md
    │   ├── scenario2_ambiguous.md
    │   ├── scenario3_offline.md
    │   ├── scenario4_challenge.md
    │   └── scenario5_roadmap_only.md
    └── golden/                                # 5 golden reference reports
        ├── scenario1_report.md
        ├── scenario2_report.md
        ├── scenario3_report.md
        ├── scenario4_report.md
        └── scenario5_report.md
```

---

## Installation

This skill is a set of Markdown skill files plus a Python support tool. No build
step is required.

**1. Clone**
```bash
git clone https://github.com/dungnotnull/smart-agriculture-planting-plan-agent-skill.git
cd smart-agriculture-planting-plan-agent-skill
```

**2. (Optional) Python tooling for the knowledge pipeline and tests**
The knowledge pipeline and the test validator use Python 3.9+. `crawl4ai` is
optional — the pipeline degrades gracefully to a stdlib scraper when it is not
installed.
```bash
python -m pip install -r tools/requirements.txt   # optional: enables crawl4ai
```

**3. Use as a Claude Skill**
Point your Claude Skill loader at this directory (or copy `skills/` into your
skills folder). The entry point is [`skills/main.md`](skills/main.md).

---

## Usage

### Running the skill (via an agent)
Trigger the skill with a request such as:
- *"Evaluate and score my smart agriculture planting plan"* → full audit.
- Provide an artifact (planting plan, soil-test report, irrigation schedule,
  rotation log) → audit against the frameworks.
- *"What should I improve first?"* → returns only the prioritized roadmap.

If blocking context is missing (location, crop, soil, water, rotation), the skill
asks ≤5 targeted questions and stops — it never fabricates the missing values.

### Refreshing the knowledge base (weekly)
```bash
python tools/knowledge_updater.py run              # live ArXiv + Crossref + domain crawl
python tools/knowledge_updater.py run --offline     # skip all network sources
python tools/knowledge_updater.py check             # dry-run (no writes)
python tools/knowledge_updater.py seed              # one-time framework/source seed
python tools/knowledge_updater.py list              # list dedup hashes in the brain
```
The run is **idempotent**: a state file makes re-running within 7 days a no-op
(use `--force` to override). Inject results captured by the Claude Code
WebSearch tool with `--websearch-json <file>`.

### Running the tests
```bash
python tests/run_scenarios.py                                    # validate all golden reports
python tests/validate_report.py --report <report.md> --mode happy  # validate one report
```
Modes: `happy`, `ambiguous`, `offline`, `challenge`, `roadmap`.

---

## Testing

A deterministic, **model-free and network-free** regression suite validates the
skill's contract — no LLM and no internet required, so it runs in CI.

- **`tests/validate_report.py`** — parses a markdown report and checks every
  Quality Gate for the selected mode (all six dimensions scored and cited, ≥1
  framework applied, weights sum to 1.0, ≥3 counter-arguments, roadmap ratings,
  score reconciliation within ±0.5, offline fallback label, clarifying
  questions, score revisions, roadmap-only shape).
- **`tests/run_scenarios.py`** — runs the validator over the five golden
  reference reports and prints a pass/fail summary.
- **`tests/fixtures/`** — the five input artifacts fed to the harness.
- **`tests/golden/`** — five golden reference reports that pass every gate,
  serving as the regression baseline.
- **`tests/calibration_notes.md`** — the 0/2/5 anchor definitions, weight rules
  and reference scores that keep scoring reproducible within ±0.5.

Current status:
```
$ python tests/run_scenarios.py
scenario1 (happy)      RESULT: PASS
scenario2 (ambiguous)  RESULT: PASS
scenario3 (offline)    RESULT: PASS
scenario4 (challenge)  RESULT: PASS
scenario5 (roadmap)    RESULT: PASS
SUMMARY: ALL SCENARIOS PASSED
```

To validate a report your agent produced, save it as
`tests/outputs/scenarioN_report.md` and run:
```bash
python tests/run_scenarios.py --dir tests/outputs
```

### Scenario → mode mapping
| Scenario | Mode | Golden report |
|----------|------|---------------|
| 1 Happy-path full evaluation | `happy` | `golden/scenario1_report.md` |
| 2 Ambiguous / incomplete input | `ambiguous` | `golden/scenario2_report.md` |
| 3 Offline / degraded research mode | `offline` | `golden/scenario3_report.md` |
| 4 Challenge phase changes the verdict | `challenge` | `golden/scenario4_report.md` |
| 5 Roadmap-only request | `roadmap` | `golden/scenario5_report.md` |

---

## Self-improving knowledge pipeline

[`tools/knowledge_updater.py`](tools/knowledge_updater.py) refreshes
[`SECOND-KNOWLEDGE-BRAIN.md`](SECOND-KNOWLEDGE-BRAIN.md) weekly with fresh,
de-duplicated, domain-scored entries.

**Pipeline stages:**
1. **Fetch** — ArXiv (Atom API), Crossref (REST API), curated domain URLs
   (FAO, USDA/NRCS, CABI, CGIAR) via crawl4ai (preferred) with a stdlib
   HTML→text fallback, plus injectable Claude WebSearch results.
2. **Parse** — normalize each record to a common `Entry` schema.
3. **Score** — recency + domain-keyword relevance + source tier.
4. **Dedup** — skip entries whose URL/DOI SHA-256 hash already exists.
5. **Append** — ranked, dated block appended under the Knowledge Update Log.

**Knowledge sources:**
- ArXiv categories: `eess.SP`, `cs.LG`
- FAO crop & GAP databases, USDA / CABI crop guides, USDA NRCS soils, CGIAR
- Agronomy / remote-sensing journals (via Crossref)
- Local meteorological & soil-survey data

The pipeline is safe to run offline (`--offline` skips network sources) and is
idempotent (state file in `tools/`). The framework/source seed has been run; the
live network crawl is production-ready and can be performed on demand with
`python tools/knowledge_updater.py run`.

---

## Cross-skill cluster wiring

This skill owns the canonical scoring/roadmap/challenge contract for the
`science-industry` cluster. Sibling skills reuse — rather than re-implement — the
logic:

- [`CLUSTER-SHARED.md`](CLUSTER-SHARED.md) — shared sub-skill references, the
  standardized roadmap output format, and cluster wiring rules.
- [`skills/_shared-scoring-roadmap.md`](skills/_shared-scoring-roadmap.md) — the
  single source of truth for the 6-dimension scoring schema, weight rules,
  roadmap row contract, challenge phase and evidence policy.

Sibling skills override only their dimension names, frameworks and anchor text;
the structural contract is shared, so no sub-skill logic is duplicated within the
cluster.

---

## Output format

The final report produced by the harness:

```
# Smart Agriculture Planting Plan (season/soil/climate) — Evaluation Report

## 1. Executive Summary            (overall weighted score, top strengths/fixes, research mode)
## 2. Scoping & Framework Lock     (AEZ/USDA zone, crop set, weights with rationale)
## 3. Scoring Table                (6 dimensions: weight, score, framework, justification, citation)
## 4. Detailed Findings            (per-dimension anchor match)
## 5. Challenge / Devil's-Advocate (>=3 counter-arguments; checks; revisions; reconciled mean)
## 6. Prioritized Improvement Roadmap  (impact/effort ranked, framework-traced)
## 7. Seasonal Calendar Timeline   (pre-sowing / sowing / in-season / post-harvest)
## 8. Sources & Evidence Grade     (numbered citations with tier; fallback entries flagged)
```

---

## Calibration & reproducibility

Scoring is calibrated so re-running the same artifact lands within **±0.5** of
the reference scores. The calibration is documented in
[`tests/calibration_notes.md`](tests/calibration_notes.md):

- Each dimension has explicit **0 / 2 / 5** anchors written in the framework's
  own language; half-point increments are allowed only when two anchors bracket
  the observation.
- Weights are case-specific (water-scarce → raise Water; soil imbalance → raise
  Soil; monoculture → raise Rotation), non-negative, sum to 1.0, each with a
  rationale.
- The validator enforces that the stated overall reconciles with the weighted
  mean computed from the table within ±0.5.

**Reference scores (golden reports):**
| Scenario | Overall | Notes |
|----------|---------|-------|
| 1 & 3 — Mekong Delta dry-season chili | 2.3 / 5 | Soil, Water, Pest, Rotation drive the low score |
| 4 — Central Highlands rain-fed maize | 1.9 / 5 (post-challenge) | Revised down from 2.95 by the challenge phase |
| 2 — Ambiguous input | n/a | No scores; asks clarifying questions |
| 5 — Roadmap-only | (2.3 underlying) | Returns only the prioritized roadmap |

---

## Roadmap

All development phases are complete (see
[`PROJECT-DEVELOPMENT-PHASE-TRACKING.md`](PROJECT-DEVELOPMENT-PHASE-TRACKING.md)):

| Phase | Status | Key output |
|-------|--------|-----------|
| 0 Research & architecture | ✅ done | 7 frameworks + 6 dimensions + source map |
| 1 Core sub-skills (×4) | ✅ done | Fully authored sub-skills |
| 2 Main harness + quality gates | ✅ done | Harness + 8 quality gates + output format |
| 3 Knowledge pipeline | ✅ code ready | Productionized `knowledge_updater.py` + seed |
| 4 Testing & validation | ✅ done | Validator + runner + 5 golden reports + calibration |
| 5 Cross-skill wiring | ✅ done | `CLUSTER-SHARED.md` + shared contract |

**Production-stage action:** run `python tools/knowledge_updater.py run` to
perform the first live network crawl and append additional scored entries to the
knowledge brain.

---

## License

Released as opensource for the `science-industry` skill cluster. See repository
metadata for license details. Contributions welcome.

---

## Contributing

1. Keep every judgment grounded in a named, citable framework — no ad-hoc
   criteria.
2. Run the regression suite before opening a change:
   `python tests/run_scenarios.py`.
3. When adding/changing a scoring anchor or weight rule, update
   `tests/calibration_notes.md` and the golden reports so the suite stays green.
4. Keep the cluster DRY: domain logic changes go in a sub-skill; shared schema
   changes go in `skills/_shared-scoring-roadmap.md`.
5. Refresh the knowledge brain via the pipeline tool — never hand-edit the
   Knowledge Update Log except for the manual seed.
