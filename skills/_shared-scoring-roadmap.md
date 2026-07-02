---
name: _shared-scoring-roadmap
description: (science-industry cluster / shared) Canonical 6-dimension scoring + prioritized-roadmap output contract reused across cluster skills to avoid duplicated sub-skill logic.
---

# Shared Contract: 6-dimension scoring + prioritized roadmap

> **Cluster:** `science-industry`. **Single source of truth** for the scoring and
> roadmap output schema. Sub-skills in cluster siblings reference this file
> instead of re-implementing the logic, so no sub-skill logic is duplicated
> within the cluster.

## Why this exists
The `science-industry` cluster has several skills that score an artifact across a
fixed set of dimensions and emit a prioritized improvement roadmap. To keep them
consistent and DRY, the canonical schema, anchor definitions, weight rules and
roadmap row contract live here. A skill overrides only the *dimension names* and
*frameworks*; the structural contract is shared.

## Shared 6-dimension scoring schema
Every cluster skill that scores must emit a table of the form:

```
| Dimension | Weight | Score (0-5) | Framework / anchor | Justification | Citation (tier) |
|-----------|--------|-------------|---------------------|---------------|-----------------|
| ... |
Weighted mean overall: X.X / 5
```

Rules (shared):
- Score 0-5 per dimension; half-point increments only when two anchors bracket
  the observation.
- Overall score = weighted mean of the six dimensions (NOT a flat average).
- Weights are non-negative, sum to 1.0, and each carries a written rationale
  locked from the scoped profile (stage 2). The skill sets weights from case
  context; the schema is shared.
- Every score row carries a citation graded by the shared evidence hierarchy
  (Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog), or
  an explicit `SECOND-KNOWLEDGE-BRAIN fallback (tier-N)` label in degraded mode.

## Shared 0 / 2 / 5 anchor convention
Each dimension defines three anchors in plain language:
- **0** = hostile / guaranteed failure.
- **2** = workable only with protective measures / narrow margin.
- **5** = ideal / native fit with margin on both sides.

(Skill-specific anchor text lives in the skill's `sub-scoring-engine`; the
anchor *convention* and the 0/2/5 scale are shared here.)

## Shared prioritized-roadmap row contract
Every roadmap row must have exactly these columns:

```
| # | Recommendation | Impact (H/M/L) | Effort (H/M/L) | Framework basis | Expected lift | Sequence |
```

Shared rules:
- **Recommendation** is concrete and (where applicable) calendar-anchored, not a
  generic "improve X".
- **Impact** = function of `weight x (5 - score)` and the affected area.
- **Effort** = function of cost / labour / equipment and biological-vs-managerial
  speed.
- **Framework basis** names the framework + anchor that justifies the row.
- **Expected lift** states the affected dimension(s) and the target score.
- **Sequence** = ordering by Impact DESC, Effort ASC (the do-first list first).
- The roadmap and the score delta must reconcile: re-scoring hypothetically
  *with* the roadmap applied must yield the claimed lift.

## Shared challenge-phase contract
The devil's-advocate stage must (shared):
- produce >=3 counter-arguments each with severity (blocks / revises / notes)
  and an outcome;
- perform three explicit checks - **rotation / inter-system conflict**,
  **resource-limit** (water / allocation / budget), and **local-regulation fit**;
- record any score or roadmap revision old->new with a reason;
- re-run the weighted-mean reconciliation after revisions and document the delta.

## Shared evidence-grade policy
- Quantitative claims require Tier-1/2 sources or an explicit fallback label.
- Degraded/offline mode must (a) carry a `Research mode: DEGRADED` banner and
  (b) label every citation `fallback / SECOND-KNOWLEDGE-BRAIN (tier-N)`.

## How cluster siblings use this
Sibling skills in `science-industry` (e.g. other evaluation/scoring skills):
1. Reference this file in their `sub-scoring-engine` and `sub-improvement-roadmap`
   as the canonical schema/contract.
2. Override only their dimension names, frameworks and anchor text.
3. Reuse the shared roadmap row, weight rules, challenge contract and evidence
   policy verbatim - no re-implementation.
4. Validate any produced report with the shared gate set
   (`tests/validate_report.py` is parameterized per skill via its mode and
   dimension list).

This keeps the cluster DRY: the scoring + roadmap + challenge *logic* is defined
once here and reused, while the *domain content* (dimensions, frameworks,
anchors) is skill-specific.
