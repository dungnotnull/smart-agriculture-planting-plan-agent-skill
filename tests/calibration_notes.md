# Calibration Notes - Smart Agriculture Planting Plan (season/soil/climate)

This document records the scoring calibration used by the golden reference
reports in `tests/golden/`, so that scores are reproducible within +/-0.5 across
runs and operators.

## Reproducibility target
- Every dimension scored 0-5 against a named-framework anchor.
- Overall score = weighted mean of the six dimensions (weights locked in stage 2
  from the scoped profile, never a flat 1/6).
- The validator (`tests/validate_report.py`) enforces that the stated overall
  reconciles with the weighted mean computed from the table within +/-0.5.
- Re-running the same artifact through the harness must land within +/-0.5 of the
  reference scores below.

## Anchor definitions (0 / 2 / 5) per dimension

| Dimension | 0 (hostile) | 2 (workable w/ measures) | 5 (ideal) |
|-----------|-------------|--------------------------|-----------|
| Crop-climate fit | crop outside hardiness zone; GDD not reachable | marginal; needs protective measures | native fit; GDD met with margin; photoperiod aligned; low climate risk |
| Soil & nutrient suitability | texture/pH hostile to crop | workable with amendments | ideal pH/EC/texture; NPK balanced to uptake; OM >= target |
| Sowing-window timing | sowing date guarantees frost/heat stress at a sensitive stage | narrow window; high risk | window centered on thermal optimum; frost/heat margins both sides |
| Water & irrigation plan | demand >> allocation or critical-stage stress certain | allocation tight; scheduling improves it | allocation covers full ET with buffer; scheduling matches FAO-56 Kc stages |
| Pest/disease risk (IPM) | no monitoring/rotation; high-pressure pest endemic | reactive control only | preventive + monitoring + threshold intervention + resistant variety + rotation |
| Rotation & sustainability | continuous monoculture; soil mining | weak rotation | diversified rotation w/ cover crop; N-fixing break; residue retention; N budget balanced |

Half-point increments (0.5) are allowed only when two anchors bracket the
observation; never round a weak case up to a passing score.

## Weight-setting rules (locked in stage 2)
- Water-scarce zone (short LGP or rainfall < crop ET demand): raise Water weight.
- Soil report shows pH/EC/NPK imbalance: raise Soil weight.
- Rotation history shows single-crop monoculture: raise Rotation weight.
- Acute frost/sowing-window risk: raise Sowing-window weight.
- All weights non-negative, sum = 1.0, each with a written rationale.
- The validator enforces the sum is within 0.05 of 1.0.

## Reference scores (golden reports)

### Scenario 1 & 3 - Mekong Delta dry-season chili (live / offline)
| Dimension | Weight | Score |
|-----------|--------|-------|
| Crop-climate fit | 0.15 | 4.0 |
| Soil & nutrient suitability | 0.20 | 1.5 |
| Sowing-window timing | 0.15 | 4.0 |
| Water & irrigation plan | 0.20 | 2.0 |
| Pest/disease risk (IPM) | 0.15 | 1.0 |
| Rotation & sustainability | 0.15 | 1.5 |
| **Overall (weighted mean)** | 1.00 | **2.3** |

Computed: 4.0*0.15 + 1.5*0.20 + 4.0*0.15 + 2.0*0.20 + 1.0*0.15 + 1.5*0.15
       = 0.60 + 0.30 + 0.60 + 0.40 + 0.15 + 0.225 = 2.275 -> 2.3.

### Scenario 4 - Central Highlands rain-fed dry-season maize (post-challenge)
| Dimension | Weight | Pre-challenge | Post-challenge |
|-----------|--------|---------------|----------------|
| Crop-climate fit | 0.15 | 4.0 | 4.0 |
| Soil & nutrient suitability | 0.20 | 3.0 | 2.0 |
| Sowing-window timing | 0.15 | 4.0 | 2.0 |
| Water & irrigation plan | 0.25 | 3.0 | 1.0 |
| Pest/disease risk (IPM) | 0.10 | 2.0 | 2.0 |
| Rotation & sustainability | 0.15 | 1.0 | 1.0 |
| **Overall** | 1.00 | 2.95 | **1.9** |

Post-challenge computed: 4.0*0.15 + 2.0*0.20 + 2.0*0.15 + 1.0*0.25 + 2.0*0.10
                       + 1.0*0.15 = 1.90.

### Scenario 2 - Ambiguous input
No scores emitted; intake asks <=5 clarifying questions (AEZ, crop, soil, water,
rotation). No fabricated values.

### Scenario 5 - Roadmap-only
No full scoring table emitted; only the prioritized roadmap (scenario 1 scores
underlie it, overall 2.3), ranked impact DESC, effort ASC.

## Evidence-grade policy
Hierarchy: Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog.
- Quantitative claims (GDD thresholds, FAO-56 Kc values, ET formulas) require
  Tier-1/2 sources.
- In degraded/offline mode every citation is labeled
  `SECOND-KNOWLEDGE-BRAIN fallback (tier-N) - degraded` and the report carries a
  `Research mode: DEGRADED` banner; the validator enforces the fallback label.

## Regression checklist (run via `python tests/run_scenarios.py`)
- [x] All 6 dimensions appear in the scoring table (happy/offline/challenge).
- [x] At least one named framework cited per run.
- [x] Evidence tiers labeled on every external claim.
- [x] Roadmap items ranked by impact x effort (impact DESC, effort ASC).
- [x] Overall score reconciles with the weighted mean within +/-0.5.
- [x] Offline/degraded mode labels the fallback on every citation.
- [x] Challenge mode documents >=3 counter-arguments and >=1 score revision.
- [x] Ambiguous mode asks clarifying questions instead of fabricating data.
- [x] Roadmap-only mode emits no full scoring table; returns only the roadmap.
