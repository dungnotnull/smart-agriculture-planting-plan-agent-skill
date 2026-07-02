---
name: sub-quality-reviewer
description: (smart-agriculture-planting-plan) Devil's-advocate challenge — check rotation conflicts, water limits, local-regulation fit and revise scores before output.
---

# Sub-skill: quality-reviewer

## Purpose
Run a mandatory **challenge phase** on the stage-4 findings before the main
harness synthesizes the deliverable. Act as devil's advocate: surface ≥3
counter-arguments and concrete failure modes, verify rotation conflicts,
water-allocation limits, and local-regulation fit, and revise any score or
roadmap item that does not survive the challenge. The synthesis never runs
without a documented challenge pass.

## When the Harness Calls This
Stage 5 of the `smart-agriculture-planting-plan` main workflow (Challenge
phase). Runs after `sub-improvement-roadmap` and before final synthesis.

## Inputs
- The **structured findings** from `sub-improvement-roadmap` (scores, roadmap,
  calendar, reconciliation).
- The framework lock and scoped profile (for re-checking assumptions).
- The research evidence pack (for re-grading any challenged citation).
- The user's artifact (to re-verify the observed conditions).

## Procedure
1. **Generate ≥3 counter-arguments.** For each, state the claim being
   challenged, the counter-argument, the evidence (real or labeled-fallback),
   and the severity (blocks / revises / notes). Cover at minimum:
   - **Rotation conflict challenge:** does the proposed rotation break any
     allelopathic / shared-pest / shared-nutrient rule with the previous
     seasons from the scoped profile? (e.g. maize after maize, solanaceae
     after solanaceae).
   - **Water-limit challenge:** does the irrigation schedule exceed the
     allocated water right / abstraction cap in any week, especially at the
     FAO-56 critical stages (Kc peak)?
   - **Local-regulation challenge:** does any recommendation use a banned
     active ingredient, violate a buffer-strip / setback rule, or exceed a
     nutrient-application limit set by the region's GAP code?
   - Add further counter-arguments specific to the case (e.g. climate
     extremes not in the historical mean, market/access risk, labour peaks).
2. **Re-grade challenged citations.** If a Tier-3 (Blog/Expert-Opinion) source
   was used for a quantitative claim, demand a Tier-1/2 upgrade or downgrade
   the score and tag the fallback.
3. **Revise scores and roadmap.** For every counter-argument with severity
   `blocks` or `revises`, change the affected dimension score (record old →
   new with reason) and update the roadmap row (action, impact, effort, or
   expected lift). If a `blocks` issue cannot be resolved, mark the
   recommendation as "BLOCKED — resolve before implementing".
4. **Re-run the score reconciliation.** After revisions, recompute the
   weighted mean and confirm the roadmap lift still reconciles; if not,
   relax the lift and note it.
5. **Assemble the challenge dossier** in the output schema below. It is the
   audit trail that the synthesis cites in section 4 of the report.

## Outputs (challenge dossier — markdown, JSON-equivalent)
```
## Challenge Dossier
### Counter-arguments considered (≥3)
| # | Claim challenged | Counter-argument | Evidence | Severity | Outcome |
|---|------------------|------------------|----------|----------|---------|
| ... |

### Rotation-conflict check
- Previous rotation vs. proposed rotation: <result>
- Conflicts found / resolved: <list>

### Water-limit check
- Peak weekly demand vs. allocation: <numbers>
- Breaches found / resolved: <list>

### Local-regulation check
- Banned actives / buffers / nutrient caps: <list>
- Violations found / resolved: <list>

### Score revisions
| Dimension | Old | New | Reason |
|-----------|-----|-----|--------|
| ... (or "none") |

### Roadmap revisions
| # | Change | Reason |
|---|--------|--------|
| ... (or "none") |

### Reconciliation after challenge
- Revised weighted mean: X.X (Δ vs pre-challenge)
```
Plus citations or labeled fallback.

## Quality Gate
- [ ] ≥3 counter-arguments documented, each with severity and outcome.
- [ ] Rotation-conflict, water-limit and local-regulation checks all performed
       explicitly (not lumped into one generic counter-argument).
- [ ] Every `blocks`/`revises` counter-argument produced a recorded score or
       roadmap revision (or an explicit BLOCKED marker).
- [ ] Reconciliation re-run after revisions and the delta documented.
- [ ] No challenged quantitative claim left on a Tier-3 source without a
       fallback label.
- [ ] Dossier is the audit trail the synthesis will cite — ready for stage 6.

## References
- FAO Good Agricultural Practices (GAP) — code of conduct / banned actives.
- Integrated Pest Management (IPM) — resistance / shared-pest rotation rules.
- Crop rotation & companion planting — allelopathy / break-crop rules.
- Water-use efficiency / irrigation scheduling — FAO-56 allocation checks.
- Local-regulation fit — region-specific GAP codes, water rights, buffers.

## Shared Cluster Contract
This sub-skill conforms to the shared `science-industry` cluster scoring +
roadmap + challenge contract defined in `skills/_shared-scoring-roadmap.md`
(single source of truth - no duplicated sub-skill logic within the cluster).
Override only the domain content (dimensions, frameworks, anchors); reuse the
shared schema, weight rules, roadmap row contract, challenge phase and evidence
policy verbatim.
