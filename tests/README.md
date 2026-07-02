# Tests - Smart Agriculture Planting Plan (season/soil/climate)

Deterministic, model-free regression suite for the skill's Quality Gates. No LLM
and no network are required, so the suite can run in CI.

## Layout
```
tests/
  test-scenarios.md         canonical 5-scenario spec (Setup / Expected / Pass)
  validate_report.py        static quality-gate validator for any report markdown
  run_scenarios.py         runs validate_report.py over the golden/ reports
  calibration_notes.md     anchor definitions, weight rules, reference scores
  fixtures/                 input artifacts fed to the harness per scenario
  golden/                   golden reference reports (pass every gate)
```

## Running
```
python tests/run_scenarios.py                      # validate golden references
python tests/validate_report.py --report R.md --mode happy   # validate one report
```

## How production runs are validated
When the skill produces a report for a real scenario, save it as
`tests/outputs/scenarioN_report.md` and run:
```
python tests/run_scenarios.py --dir tests/outputs
```
The validator checks the Quality Gates defined in `skills/main.md` for the
matching mode (happy / ambiguous / offline / challenge / roadmap) and exits 0 on
pass, 1 on any gate failure.

## Scenario -> mode mapping
| Scenario | Mode | Golden report |
|----------|------|---------------|
| 1 Happy-path full evaluation | happy | golden/scenario1_report.md |
| 2 Ambiguous / incomplete input | ambiguous | golden/scenario2_report.md |
| 3 Offline / degraded research mode | offline | golden/scenario3_report.md |
| 4 Challenge phase changes the verdict | challenge | golden/scenario4_report.md |
| 5 Roadmap-only request | roadmap | golden/scenario5_report.md |
