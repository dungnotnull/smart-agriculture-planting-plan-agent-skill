---
name: sub-improvement-roadmap
description: (smart-agriculture-planting-plan) Score the six dimensions and sequence sowing, irrigation, fertilization and pest-control actions into a calendar roadmap.
---

# Sub-skill: improvement-roadmap

## Purpose
Take the framework lock + research evidence and (a) assign the 0–5 score per
dimension with a cited justification, and (b) turn the gaps found into a
**prioritized, calendar-sequenced improvement roadmap** ranked by impact ×
effort, each item traceable to a named framework. This stage is the analytical
core that the challenge phase (stage 5) will pressure-test.

## When the Harness Calls This
Stage 4 of the `smart-agriculture-planting-plan` main workflow (Scoring /
analysis). Runs after research evidence is gathered (stage 3) and before the
challenge phase (stage 5).

## Inputs
- The **framework lock** from `sub-scoring-engine` (active frameworks, weights,
  anchors, evidence-grade policy).
- The **research evidence pack** from stage 3 (WebSearch/WebFetch hits graded
  by tier, or a labeled `SECOND-KNOWLEDGE-BRAIN.md` fallback).
- The user's artifact (planting plan / schedule / rotation log / soil report).
- The scoped planting profile from stage 1.

## Procedure
1. **Score each dimension 0–5** using the locked anchors. For every dimension:
   - State the observed condition in the artifact (with the data point).
   - State the framework's expected condition (with the anchor text).
   - Map observed → anchor → score. Allow 0.5 increments only when two anchors
     bracket the observation; never round a weak case up to a passing score.
   - Attach the highest-tier citation available; if research failed, attach a
     `SECOND-KNOWLEDGE-BRAIN.md` fallback label and drop the confidence flag.
2. **Compute the overall score.** Weighted mean of the six dimension scores
   using the locked weights. Round to one decimal. Record the weighted
   contribution of each dimension so the synthesis can show drivers.
3. **List strengths and weaknesses.** Strengths = dimensions scoring ≥4.
   Weaknesses = dimensions scoring ≤2, ordered by weight × (5 − score).
4. **Build the prioritized improvement roadmap.** One row per recommendation.
   Each recommendation must specify:
   - **Action** (concrete, e.g. "Shift sowing from date X to date Y" not "improve
     timing"). Calendar-anchored to a sowing/season week where applicable.
   - **Impact** H/M/L — driven by weight × (5 − score) and the affected area.
   - **Effort** H/M/L — driven by cost, labour, equipment, and whether the
     constraint is biological (slow) vs. managerial (fast).
   - **Framework basis** — the named framework + anchor that justifies it.
   - **Expected score lift** — the dimension(s) and the target score after fix.
   - **Sequence** — order by impact DESC, effort ASC, so high-impact/low-effort
     items come first (the "do first" list).
5. **Calendar the actions** into a seasonal timeline:
   - Pre-sowing (soil prep, amendment, variety selection, irrigation setup).
   - Sowing (date, depth, density, row spacing from the GAP module).
   - In-season (irrigation schedule by FAO-56 Kc stage, side-dress N timing,
     IPM scouting cadence, threshold-based interventions).
   - Post-harvest (residue management, cover crop, rotation break, soil test).
   Each calendar row links back to the recommendation that produced it.
6. **Self-consistency check.** Re-score hypothetically *with* the roadmap
   applied and confirm the weighted mean rises by the claimed lift; if not,
   relax the expected lift. The roadmap and the score delta must reconcile.
7. **Emit the structured findings** in the output schema below.

## Outputs (structured findings — markdown, JSON-equivalent)
```
## Dimension Scores
| Dimension | Weight | Score | Observed | Framework/anchor | Citation | Confidence |
|-----------|--------|-------|----------|------------------|----------|------------|
| ... 6 rows ... |
Weighted mean overall: X.X / 5

## Strengths (score ≥4)
- ...

## Weaknesses (score ≤2, ranked)
- ...

## Prioritized Improvement Roadmap
| # | Action | Impact | Effort | Framework basis | Expected lift | Sequence |
|---|--------|--------|--------|-----------------|---------------|----------|
| ... |

## Seasonal Calendar Timeline
| Stage | Week/date | Action | Linked recommendation |
|-------|-----------|--------|-----------------------|
| Pre-sowing / Sowing / In-season / Post-harvest rows |

## Score Reconciliation
- Hypothetical weighted mean with roadmap applied: X.X (+Δ)
```
Plus citations or labeled fallback.

## Quality Gate
- [ ] All six dimensions scored with cited source or labeled fallback.
- [ ] Overall score is the weighted mean and reconciles with the row scores.
- [ ] Every roadmap row has Impact, Effort, framework basis and expected lift.
- [ ] Roadmap is ranked impact DESC, effort ASC (the do-first ordering).
- [ ] Seasonal calendar links each action back to its recommendation.
- [ ] Self-consistency check reconciles roadmap lift with the score delta.
- [ ] No unsupported claims; ready for the challenge phase.

## References
- FAO Good Agricultural Practices (GAP) — operation timing, depth, density.
- Growing Degree Days (GDD) & phenology — sowing window + stage timing.
- Soil triangle & nutrient (NPK) management — amendment + side-dress timing.
- Integrated Pest Management (IPM) — scouting cadence + threshold intervention.
- Crop rotation & companion planting — rotation break + cover-crop timing.
- USDA hardiness & agro-ecological zoning — variety selection by zone.
- Water-use efficiency / irrigation scheduling — FAO-56 Kc-stage scheduling.

## Shared Cluster Contract
This sub-skill conforms to the shared `science-industry` cluster scoring +
roadmap + challenge contract defined in `skills/_shared-scoring-roadmap.md`
(single source of truth - no duplicated sub-skill logic within the cluster).
Override only the domain content (dimensions, frameworks, anchors); reuse the
shared schema, weight rules, roadmap row contract, challenge phase and evidence
policy verbatim.
