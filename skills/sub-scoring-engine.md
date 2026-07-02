---
name: sub-scoring-engine
description: (smart-agriculture-planting-plan) Score the plan across six dimensions using GDD, soil and climate data and lock framework weights.
---

# Sub-skill: scoring-engine

## Purpose
Take the scoped profile from stage 1 and produce the **framework lock** — the
exact subset of the seven named frameworks that will score this case, the per-
dimension weights (justified, not arbitrary), and the evidence-grade policy
governing each citation. This stage does not yet assign the 0–5 scores; it sets
the rubric the next stage scores against.

## When the Harness Calls This
Stage 2 of the `smart-agriculture-planting-plan` main workflow (Framework
selection). Runs after the scoped profile exists and before research/scoring.

## Inputs
- The **scoped planting profile** from `sub-evaluation-framework-selector`.
- The user's artifact (planting plan / schedule / rotation log / soil report).
- The seven-framework catalog and the six scoring dimensions.

## Procedure
1. **Carry forward the active frameworks** from the scoped profile. For each
   framework that was `marginal`, decide promote-to-active or drop with reason.
2. **Map frameworks → dimensions.** Each of the six dimensions must be backed
   by at least one named framework (the architecture invariant). Produce the
   coverage matrix:
   | Dimension | Primary framework | Supporting framework(s) |
   |-----------|-------------------|------------------------|
   | 1. Crop-climate fit | USDA hardiness & agro-ecological zoning | GDD & phenology |
   | 2. Soil & nutrient suitability | Soil triangle & nutrient (NPK) management | GAP |
   | 3. Sowing-window timing | GDD & phenology | USDA hardiness & agro-ecological zoning |
   | 4. Water & irrigation plan | Water-use efficiency / irrigation scheduling | GAP |
   | 5. Pest/disease risk (IPM) | Integrated Pest Management (IPM) | Crop rotation & companion planting |
   | 6. Rotation & sustainability | Crop rotation & companion planting | GAP |
3. **Assign dimension weights.** Weights are case-specific and must be
   justified from the scoped profile, never default 1/6. Rules:
   - If the zone is water-scarce (LGP short or rainfall < crop ET demand), raise
     dimension 4 (Water) weight.
   - If the soil report shows pH/EC/NPK imbalance, raise dimension 2 (Soil).
   - If the rotation history shows a single-crop monoculture, raise dimension 6.
   - If frost/sowing-window risk is acute, raise dimension 3 (Sowing window).
   - All weights are non-negative and sum to 1.0; record each weight's rationale.
4. **Set the scoring rubric per dimension (0–5 anchors).** Write the 0, 2, 5
   anchor descriptions for every dimension using the framework's own language,
   so a 3 means the same thing every run. Example anchors:
   - **Crop-climate fit (USDA/GDD):** 0 = crop outside hardiness zone / GDD not
     reachable; 2 = marginal, needs protective measures; 5 = native fit, GDD met
     with margin, photoperiod aligned, low climate risk.
   - **Soil & nutrient (USDA triangle/NPK):** 0 = texture/pH hostile to crop;
     2 = workable with amendments; 5 = ideal pH/EC/texture, NPK balanced to
     crop uptake, OM ≥ target.
   - **Sowing-window (GDD/frost):** 0 = sowing date guarantees frost/heat stress
     at a sensitive stage; 2 = narrow window, high risk; 5 = window centered on
     the thermal optimum with frost/heat margins on both sides.
   - **Water & irrigation (WUE/scheduling):** 0 = demand >> allocation or
     critical-stage water stress certain; 2 = allocation tight, scheduling
     improves it; 5 = allocation covers full ET with buffer, scheduling matches
     critical stages (e.g. FAO-56 Kc stages).
   - **Pest/disease (IPM):** 0 = no monitoring/rotation, high-pressure pest
     endemic; 2 = reactive control only; 5 = preventive + monitoring + threshold
     based intervention + rotation/resistance variety selected.
   - **Rotation & sustainability:** 0 = continuous monoculture, soil mining;
     2 = weak rotation; 5 = diversified rotation with cover crop, N-fixing
     break, residue retention, nutrient budget balanced.
5. **Set the evidence-grade policy.** Reuse the hierarchy
   Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog.
   - Each dimension score must cite ≥1 source.
   - Quantitative claims (GDD thresholds, Kc values, ET formulas) require a
     Tier-1/2 source or an explicit `SECOND-KNOWLEDGE-BRAIN.md` fallback label.
6. **Emit the framework lock** in the output schema below.

## Outputs (framework lock — markdown, JSON-equivalent)
```
## Framework Lock
- Active frameworks (final): <list with reasons>
- Framework→dimension coverage matrix: <table>
- Dimension weights (sum=1.0) + rationale: <list>
- Per-dimension 0/2/5 anchors: <list>
- Evidence-grade policy: hierarchy + required tiers per claim type
- Open research queries for stage 3: <list of search strings>
```
Plus citations or labeled fallback.

## Quality Gate
- [ ] Every one of the six dimensions has a primary named framework.
- [ ] Weights sum to 1.0 and each weight has a written rationale.
- [ ] Each dimension has explicit 0/2/5 anchors in framework language.
- [ ] Evidence-grade policy states which claim types need Tier-1/2 sources.
- [ ] At least one open research query per dimension is defined for stage 3.
- [ ] No unsupported claims; ready for the research stage.

## References
- FAO Good Agricultural Practices (GAP) — FAO-56 for Kc/ET scheduling basis.
- Growing Degree Days (GDD) & phenology — base temp / thermal time models.
- Soil triangle & nutrient (NPK) management — USDA NRCS texture triangle.
- Integrated Pest Management (IPM) — FAO IPM threshold + monitoring rubric.
- Crop rotation & companion planting — diversification / break-crop principles.
- USDA hardiness & agro-ecological zoning — hardiness + FAO AEZ.
- Water-use efficiency / irrigation scheduling — FAO-56 ET-Kc scheduling.

## Shared Cluster Contract
This sub-skill conforms to the shared `science-industry` cluster scoring +
roadmap + challenge contract defined in `skills/_shared-scoring-roadmap.md`
(single source of truth - no duplicated sub-skill logic within the cluster).
Override only the domain content (dimensions, frameworks, anchors); reuse the
shared schema, weight rules, roadmap row contract, challenge phase and evidence
policy verbatim.
