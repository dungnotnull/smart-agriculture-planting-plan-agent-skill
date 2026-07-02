# CLUSTER-SHARED.md - science-industry cluster

> Cross-skill wiring for the `science-industry` cluster. Defines the shared
> sub-skill references and the standardized output contract so that sibling
> skills reuse - rather than duplicate - the scoring, roadmap and challenge
> logic. Canonical source of truth: `smart-agriculture-planting-plan`.

## Cluster: `science-industry`
Science, Engineering & Industry skills that evaluate an artifact against named
frameworks, score across fixed dimensions, challenge their own conclusions and
emit a prioritized improvement roadmap.

## Shared sub-skill references (single source of truth)
These sub-skills are owned by `smart-agriculture-planting-plan` and referenced -
not reimplemented - by cluster siblings:

| Sub-skill | File | Role |
|-----------|------|------|
| evaluation-framework-selector | `skills/sub-evaluation-framework-selector.md` | Scope the artifact + lock the active framework subset. |
| scoring-engine | `skills/sub-scoring-engine.md` | Lock frameworks, weights, 0/2/5 anchors, evidence policy. |
| improvement-roadmap | `skills/sub-improvement-roadmap.md` | Score 6 dimensions, build the calendar-sequenced roadmap. |
| quality-reviewer | `skills/sub-quality-reviewer.md` | Devil's-advocate challenge; rotation/water/regulation checks. |
| **_shared-scoring-roadmap** | `skills/_shared-scoring-roadmap.md` | Canonical 6-dim scoring + roadmap + challenge contract. |

## Standardized roadmap output (cluster-wide)
All cluster skills emit the prioritized roadmap in this exact row format so that
consumers (dashboards, downstream agents) can parse any cluster report uniformly:

```
| # | Recommendation | Impact (H/M/L) | Effort (H/M/L) | Framework basis | Expected lift | Sequence |
```
- Ranked by **Impact DESC, Effort ASC** (do-first list first).
- Every row traceable to a named framework basis.
- The roadmap lift reconciles with the score delta (re-score hypothetically with
  the roadmap applied).

Full schema, weight rules, anchor convention, challenge contract and evidence
policy: `skills/_shared-scoring-roadmap.md`.

## Wiring rules for sibling skills (no duplicated logic)
1. A sibling skill's `sub-scoring-engine` and `sub-improvement-roadmap` MUST
   reference `skills/_shared-scoring-roadmap.md` for the schema/contract.
2. A sibling overrides ONLY its dimension names, frameworks and anchor text.
3. The shared roadmap row, weight rules, challenge-phase contract and evidence
   policy are reused verbatim - never re-implemented.
4. Validation uses the parameterized gate set; each skill supplies its mode and
   dimension list (`tests/validate_report.py` is mode-driven).

## Standardized evidence + degradation contract (cluster-wide)
- Hierarchy: Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog.
- Degraded/offline mode: `Research mode: DEGRADED` banner + every citation labeled
  `fallback / SECOND-KNOWLEDGE-BRAIN (tier-N)`.
- Quantitative claims require Tier-1/2 sources or an explicit fallback label.

## Knowledge-base sharing
Each cluster skill maintains its own `SECOND-KNOWLEDGE-BRAIN.md` (domain
knowledge) but the **update pipeline** contract is shared:
`tools/knowledge_updater.py` (ArXiv + Crossref + crawl4ai/stdlib domain crawl,
dedup by URL/DOI hash, scored + dated append, idempotent weekly). Siblings reuse
the same pipeline class/config shape with their own categories, queries and
domain URLs.

## Cross-skill references
- `smart-agriculture-planting-plan` (this repo) - canonical scoring/roadmap/challenge contract owner.
- Sibling skills (when added to the cluster) link here instead of duplicating
  sub-skill logic.
