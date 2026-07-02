---
name: sub-evaluation-framework-selector
description: (smart-agriculture-planting-plan) Scope the agro-ecological zone, crop set and the GAP/IPM rubric that will drive scoring.
---

# Sub-skill: evaluation-framework-selector

## Purpose
Convert a raw user request + artifact into a **scoped planting profile** that pins
down the agro-ecological zone, candidate crop set, applicable FAO Good Agricultural
Practices (GAP) rubric, and the subset of the seven named frameworks that will be
applied downstream. No scoring happens here — this stage only narrows scope so the
later stages reason over a bounded, evidence-grounded problem.

## When the Harness Calls This
Stage 1 of the `smart-agriculture-planting-plan` main workflow (Intake & scoping).
It runs **before** any WebSearch, before framework selection and before scoring.

## Inputs
- **User request** (free text) describing the field/region/crop intent.
- **Artifact** (optional): a planting plan, rotation log, soil-test report,
  irrigation schedule, or farm-management dataset supplied as text/file/tables.
- **Local context clues** that may appear in the request:
  - Latitude/longitude or place name (drives Köppen → USDA hardiness → FAO AEZ).
  - Elevation, slope, aspect.
  - Reported annual rainfall, dry/wet season structure, frost dates.
  - Soil texture (% sand/silt/clay), pH, EC, organic matter %, NPK / micronutrient tests.
  - Water source & allocated volume, irrigation method, legal water rights.
  - Previous rotation history, pest/disease pressure history.
- **Framework catalog** (the seven named methodologies, see References).

## Procedure
1. **Parse the artifact & request.** Extract every quantitative field
   (coordinates, rainfall mm, soil %, pH, frost dates, water allocation,
   previous crops, dates). Record the field name → value → source-of-truth.
2. **Detect gaps.** Compare what was supplied against the minimum context set
   below. If a *blocking* field is missing, stop and ask ≤5 targeted intake
   questions (one per missing blocker); never fabricate the value.
   - Blockers: location/zone OR latitude, at least one crop or crop intent,
     a soil texture data point (or ability to infer from soil survey),
     and a source of water information.
3. **Resolve the agro-ecological zone.**
   - If coordinates/place are given, map to **Köppen-Geiger** climate class.
   - Convert Köppen class to **USDA hardiness zone** (use the canonical
     average-minimum-temperature bands) and to **FAO Agro-Ecological Zone (AEZ)**.
   - Record elevation, length of growing period (LGP) estimate, and the
     expected frost-free window.
4. **Lock the candidate crop set.** From the AEZ + LGP + GDD availability,
   enumerate the crops whose thermal/photoperiod/water needs are realistically
   met. If the user named a crop, validate its feasibility in the zone and flag
   the risk if marginal. Capture per-crop: base temp (Tbase), optimum range,
     total GDD requirement to maturity, critical photoperiod, water demand (mm),
     sensitive growth stages.
5. **Select the GAP/IPM rubric variant.**
   - Pick the FAO GAP module that matches the production system
     (rainfed / irrigated / protected; smallholder vs. mechanised).
   - Pick the IPM rubric variant (preventive, monitoring-led, or
     intervention-led) from the crop's dominant pest/disease profile.
   - Note any region-specific restriction (e.g. banned actives, water
     abstraction caps, buffer-strip rules).
6. **Choose the active framework subset.** From the seven named frameworks,
   mark each as `applies` / `marginal` / `n/a` for *this* case, with a one-line
   reason. At least one must be `applies`; usually 4–6 apply.
7. **Emit the scoped profile** in the structured output schema below.

## Outputs (structured profile — markdown, JSON-equivalent)
```
## Scoped Planting Profile
- Location / coordinates: ...
- Köppen class / USDA zone / FAO AEZ: ...
- Elevation / slope / aspect: ...
- LGP (days) / frost-free window: ...
- Annual rainfall / dry-wet season structure: ...
- Soil texture class (USDA triangle) / pH / EC / OM% / NPK: ...
- Water source / allocation / method: ...
- Candidate crop set (with per-crop GDD/photoperiod/water needs): ...
- Previous rotation (last 3 seasons): ...
- Active frameworks: <list of applies/marginal/n-a with reasons>
- GAP module selected: ...
- IPM rubric variant: ...
- Region-specific constraints / bans: ...
- Missing-info questions asked (if any): ...
```
Plus explicit citations or a labeled fallback to `SECOND-KNOWLEDGE-BRAIN.md`.

## Quality Gate
- [ ] Every blocker field is resolved (real value or an explicit question).
- [ ] AEZ, USDA zone and Köppen class all derived and internally consistent.
- [ ] Candidate crop set is feasibility-checked against GDD + LGP + water.
- [ ] At least one named framework marked `applies` with a reason.
- [ ] No fabricated values; missing data is a question, not a guess.
- [ ] Output is complete, evidence-linked, and within scope — ready for stage 2.

## References (framework catalog)
- FAO Good Agricultural Practices (GAP)
- Growing Degree Days (GDD) & phenology
- Soil triangle & nutrient (NPK) management
- Integrated Pest Management (IPM)
- Crop rotation & companion planting
- USDA hardiness & agro-ecological zoning
- Water-use efficiency / irrigation scheduling

## Shared Cluster Contract
This sub-skill conforms to the shared `science-industry` cluster scoring +
roadmap + challenge contract defined in `skills/_shared-scoring-roadmap.md`
(single source of truth - no duplicated sub-skill logic within the cluster).
Override only the domain content (dimensions, frameworks, anchors); reuse the
shared schema, weight rules, roadmap row contract, challenge phase and evidence
policy verbatim.
