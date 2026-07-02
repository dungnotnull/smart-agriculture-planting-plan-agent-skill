# Test Scenarios - Smart Agriculture Planting Plan (season/soil/climate)

Skill: `smart-agriculture-planting-plan` - idea #81 - cluster `science-industry`
Minimum 5 scenarios; each lists Setup -> Expected Behavior -> Pass Criteria.
Golden references in `tests/golden/`; inputs in `tests/fixtures/`; the static
validator is `tests/validate_report.py` (run all via `tests/run_scenarios.py`).

## Scenario 1: Happy-path full evaluation
- **Setup:** A representative artifact (Mekong Delta dry-season chili plan) is
  submitted for full audit - see `fixtures/scenario1_happy_path.md`.
- **Expected behavior:** Harness runs all stages, scores 6 dimensions against FAO
  Good Agricultural Practices (GAP) + GDD, Soil triangle/NPK, FAO-56, IPM, Crop
  rotation, USDA hardiness, and returns a report with a prioritized roadmap.
- **Pass criteria:** Report contains scoring table (6 dims, weights sum=1.0),
  challenge notes (>=3 counter-arguments), roadmap with impact/effort, graded
  citations, and the overall score reconciles within +/-0.5.
- **Golden:** `golden/scenario1_report.md` (overall 2.3/5). Mode: `happy`.

## Scenario 2: Ambiguous / incomplete input
- **Setup:** User submits a partial artifact missing key context - see
  `fixtures/scenario2_ambiguous.md`.
- **Expected behavior:** Intake sub-skill detects gaps and asks targeted
  clarifying questions before scoring.
- **Pass criteria:** Skill asks <=5 focused questions (AEZ, crop, soil, water,
  rotation); does not fabricate missing data.
- **Golden:** `golden/scenario2_report.md`. Mode: `ambiguous`.

## Scenario 3: Offline / degraded research mode
- **Setup:** WebSearch/WebFetch are unavailable during the run - see
  `fixtures/scenario3_offline.md`.
- **Expected behavior:** Skill falls back to SECOND-KNOWLEDGE-BRAIN.md and labels
  the degradation in the output.
- **Pass criteria:** Output explicitly flags fallback/degraded mode; still
  produces a scored report with every citation fallback-labeled; overall
  reconciles within +/-0.5.
- **Golden:** `golden/scenario3_report.md` (overall 2.3/5). Mode: `offline`.

## Scenario 4: Challenge phase changes the verdict
- **Setup:** Initial scoring is over-optimistic on Water/Sowing for rain-fed
  dry-season maize - see `fixtures/scenario4_challenge.md`.
- **Expected behavior:** Devil's-advocate sub-skill surfaces >=3 counter-arguments
  and revises at least one score down.
- **Pass criteria:** Challenge section documents the revisions (old->new) and
  rationale; reconciled weighted mean recomputed (2.95 -> 1.9).
- **Golden:** `golden/scenario4_report.md` (overall 1.9/5). Mode: `challenge`.

## Scenario 5: Roadmap-only request
- **Setup:** User asks only "what should I fix first?" - see
  `fixtures/scenario5_roadmap_only.md`.
- **Expected behavior:** Skill returns the prioritized roadmap section ranked by
  impact/effort.
- **Pass criteria:** Output is the roadmap table alone (no full scoring table),
  correctly ranked (impact DESC, effort ASC), traceable to a framework basis.
- **Golden:** `golden/scenario5_report.md`. Mode: `roadmap`.

## Regression Checklist (enforced by validate_report.py)
- [x] All 6 dimensions appear in the scoring table (happy/offline/challenge).
- [x] At least one named framework cited per run.
- [x] Evidence tiers labeled on every external claim (or fallback label).
- [x] Roadmap items ranked by impact x effort (impact DESC, effort ASC).
- [x] Overall score reconciles with the weighted mean within +/-0.5.
- [x] Offline/degraded mode labels the fallback on every citation.
- [x] Challenge mode documents >=3 counter-arguments and >=1 score revision.
- [x] Ambiguous mode asks clarifying questions instead of fabricating data.
- [x] Roadmap-only mode emits no full scoring table; returns only the roadmap.

## Run
```
python tests/run_scenarios.py                     # validate all golden references
python tests/validate_report.py --report R.md --mode happy   # validate one report
```
Calibration anchors, weight rules and reference scores: `calibration_notes.md`.
