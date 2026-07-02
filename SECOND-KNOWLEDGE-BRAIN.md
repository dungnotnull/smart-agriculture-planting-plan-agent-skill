# SECOND-KNOWLEDGE-BRAIN.md — Smart Agriculture Planting Plan (season/soil/climate)

> Self-improving domain knowledge base for `smart-agriculture-planting-plan` (idea #81, cluster `science-industry`).
> Grown weekly by `tools/knowledge_updater.py`. Last manual seed: 2026-06-18.

## Core Concepts & Frameworks
This skill grounds every judgment in named, citable methodologies:

| Framework / Method | Type | Role in this skill |
|--------------------|------|--------------------|
| FAO Good Agricultural Practices (GAP) | core methodology | applied in scoring |
| Growing Degree Days (GDD) & phenology | core methodology | applied in scoring |
| Soil triangle & nutrient (NPK) management | core methodology | applied in scoring |
| Integrated Pest Management (IPM) | core methodology | applied in scoring |
| Crop rotation & companion planting | core methodology | applied in scoring |
| USDA hardiness & agro-ecological zoning | core methodology | applied in scoring |
| Water-use efficiency / irrigation scheduling | core methodology | applied in scoring |

### Scoring Dimensions
1. Crop-climate fit
2. Soil & nutrient suitability
3. Sowing-window timing
4. Water & irrigation plan
5. Pest/disease risk (IPM)
6. Rotation & sustainability

## Key Research Papers
| Title | Authors | Year | Venue | DOI/Link | Relevance |
|-------|---------|------|-------|----------|-----------|
| _(seed pending first crawl)_ | — | — | eess.SP | — | Establish baseline state-of-the-art |

## State-of-the-Art Methods & Tools
- Apply the highest-tier framework available for each dimension.
- Prefer current standards and benchmarks over legacy heuristics.
- Cross-check at least two independent sources for any quantitative claim.

## Authoritative Data Sources
- FAO crop & GAP databases
- USDA / CABI crop guides
- arXiv / journals: agronomy, remote sensing
- Local meteorological & soil-survey data
- CGIAR research
- ArXiv categories: eess.SP

## Analytical Frameworks (world-renowned)
- FAO Good Agricultural Practices (GAP)
- Growing Degree Days (GDD) & phenology
- Soil triangle & nutrient (NPK) management
- Integrated Pest Management (IPM)
- Crop rotation & companion planting
- USDA hardiness & agro-ecological zoning
- Water-use efficiency / irrigation scheduling

## Self-Update Protocol
- **Tool:** `tools/knowledge_updater.py` (crawl4ai)
- **Sources:** ArXiv (eess.SP) + domain URLs above
- **Search queries:** crop planting calendar climate; soil nutrient management agronomy; integrated pest management
- **Frequency:** weekly (cron)
- **Append format:** `| Title | Authors | Year | Venue | DOI/URL | Relevance |` rows + dated log entry
- **Dedup:** skip entries whose URL/DOI hash already exists

## Knowledge Update Log
- **2026-06-18** — Seeded knowledge base: 7 frameworks, 6 scoring dimensions, 5 authoritative sources registered. Awaiting first automated crawl.

- **2026-07-02** -- Auto-seed registered 7 core framework + source entries.
| FAO Good Agricultural Practices (GAP) - core rubric | FAO | 2026 | FAO | https://www.fao.org/agriculture/crops/ | seed | <!--h:e1c13dac6038-->
| Growing Degree Days (GDD) & phenology - thermal-time model | agronomy refs | 2026 | Agronomy | https://en.wikipedia.org/wiki/Growing_degree-day | seed | <!--h:5b76e69ebb07-->
| USDA NRCS soil texture triangle & NPK management | USDA NRCS | 2026 | USDA | https://www.nrcs.usda.gov/soils | seed | <!--h:0c8724b694af-->
| Integrated Pest Management (IPM) - FAO threshold rubric | FAO | 2026 | FAO | https://www.fao.org/agriculture/crops/thematic-sitemap/ | seed | <!--h:f93d1e1ae3d9-->
| Crop rotation & companion planting - diversification principles | CGIAR | 2026 | CGIAR | https://www.cgiar.org/research/ | seed | <!--h:10cfcc937e32-->
| USDA hardiness & agro-ecological zoning (AEZ) | USDA | 2026 | USDA | https://planthardiness.ars.usda.gov/ | seed | <!--h:72e92b5b64fb-->
| Water-use efficiency / irrigation scheduling - FAO-56 ET-Kc | FAO | 2026 | FAO | https://www.fao.org/land-water/databases-and-software/crop-information/ | seed | <!--h:a1625ad7d400-->

