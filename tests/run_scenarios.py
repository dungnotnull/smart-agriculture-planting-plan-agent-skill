# -*- coding: utf-8 -*-
"""
run_scenarios.py - scenario runner for the smart-agriculture-planting-plan
skill tests.

Runs validate_report.py against every golden reference report and prints a
summary. Used as the deterministic regression backbone (no LLM, no network).

Two modes of use:
  1. Validate the golden references (default):
        python tests/run_scenarios.py
  2. Validate agent-produced reports placed in tests/outputs/ that mirror the
     golden file names:
        python tests/run_scenarios.py --dir tests/outputs

Exit code: 0 if all scenarios pass, 1 if any fail.
"""
from __future__ import annotations

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GOLDEN = os.path.join(HERE, "golden")

SCENARIOS = [
    ("scenario1", "happy"),
    ("scenario2", "ambiguous"),
    ("scenario3", "offline"),
    ("scenario4", "challenge"),
    ("scenario5", "roadmap"),
]


def run_one(report_path: str, mode: str) -> tuple[bool, str]:
    from validate_report import validate
    # validate() prints its own per-gate table; capture pass/fail via exit code.
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = validate(report_path, mode)
    output = buf.getvalue()
    return code == 0, output


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Run all scenario tests.")
    p.add_argument("--dir", default=GOLDEN,
                   help="Directory holding the report files to validate "
                        "(default: tests/golden).")
    args = p.parse_args(argv)

    sys.path.insert(0, HERE)
    print("=" * 70)
    print("smart-agriculture-planting-plan - scenario test runner")
    print(f"Validating reports in: {args.dir}")
    print("=" * 70)

    all_pass = True
    for name, mode in SCENARIOS:
        path = os.path.join(args.dir, f"{name}_report.md")
        print(f"\n--- {name} (mode={mode}) ---")
        if not os.path.exists(path):
            print(f"  MISSING: {path}")
            all_pass = False
            continue
        ok, output = run_one(path, mode)
        print(output.rstrip())
        print(f"  RESULT: {'PASS' if ok else 'FAIL'}")
        if not ok:
            all_pass = False

    print("\n" + "=" * 70)
    print("SUMMARY: " + ("ALL SCENARIOS PASSED" if all_pass else "FAILURES PRESENT"))
    print("=" * 70)
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
