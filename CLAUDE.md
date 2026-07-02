# CLAUDE.md — Smart Agriculture Planting Plan (season/soil/climate)

**Skill name:** `smart-agriculture-planting-plan`
**Tagline:** Smart Agriculture Planting Plan (season/soil/climate)
**Source idea:** #81  |  **Cluster:** `science-industry` (Science, Engineering & Industry)
**Current phase:** All phases 0-5 complete. Sub-skills fully authored; harness + quality gates wired; knowledge pipeline productionized (`tools/knowledge_updater.py`); deterministic test suite (`tests/`) passing; cross-skill cluster contract shared (`CLUSTER-SHARED.md`, `skills/_shared-scoring-roadmap.md`).

## Problem This Skill Solves
Farmers plant without matching crop, soil and climate windows, losing yield. This skill builds and scores a planting plan against agronomic best practices and local climate data.

## Harness Flow Summary
1. **Intake / scoping** → `sub-evaluation-framework-selector.md` gathers context and constraints.
2. **Framework selection** → `sub-scoring-engine.md` chooses the named evaluation frameworks for this case.
3. **Research / evidence** → WebSearch + WebFetch pull authoritative sources; fall back to SECOND-KNOWLEDGE-BRAIN.md if offline.
4. **Scoring / analysis** → `sub-improvement-roadmap.md` scores across the 6 dimensions.
5. **Challenge phase** → devil's-advocate review (`sub-quality-reviewer.md`).
6. **Synthesis** → main harness assembles the final professional deliverable (score + prioritized roadmap).

Standard quality gates apply (see Quality Gates below).

## Sub-skills
- `skills/sub-evaluation-framework-selector.md` — Select agro-ecological zone, crop set and the right GAP/IPM rubric.
- `skills/sub-scoring-engine.md` — Score the plan across six dimensions using GDD, soil and climate data.
- `skills/sub-improvement-roadmap.md` — Sequence sowing, irrigation, fertilization and pest-control actions by calendar.
- `skills/sub-quality-reviewer.md` — Check rotation conflicts, water limits and local-regulation fit before output.

## Tools Required
- WebSearch, WebFetch (research-first evidence gathering)
- Read, Write (deliverable assembly)
- Bash / Python (run `tools/knowledge_updater.py`)

## Knowledge Sources
- ArXiv categories: eess.SP
- Domain sources: FAO crop & GAP databases, USDA / CABI crop guides, arXiv / journals: agronomy, remote sensing, Local meteorological & soil-survey data, CGIAR research

## Supporting Python Tools
- `tools/knowledge_updater.py` — crawl4ai pipeline that refreshes `SECOND-KNOWLEDGE-BRAIN.md` weekly.

## Active Development Tasks
- [x] Scaffold folder + 8 required deliverables
- [x] Define 7 named evaluation frameworks
- [x] Implement 4 sub-skills (full domain content, inputs/outputs/tools/quality gate)
- [x] Wire shared cluster sub-skills across `science-industry` (CLUSTER-SHARED.md)
- [x] Productionize knowledge pipeline + framework/source seed (live network crawl deferred to production stage per resource plan)
- [x] Deterministic test suite + golden reports (5 scenarios pass the quality gates)
- [x] Calibration notes + regression runner
## Reference Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base
- `CLUSTER-SHARED.md` - science-industry cross-skill wiring
- `skills/_shared-scoring-roadmap.md` - shared scoring/roadmap/challenge contract
- `tests/` - deterministic test suite (validator + runner + golden reports + calibration)


