# Smart Agriculture Planting Plan (season/soil/climate) - Evaluation Report

> Scenario 1 (happy path) - Mekong Delta dry-season chili plan. Golden reference
> report; produced under the live-research mode. Reproducible within +/-0.5
> (see tests/calibration_notes.md).

## 1. Executive Summary
- Overall score: 2.3 / 5 (weighted mean)
- Top 3 strengths: (1) Crop-climate fit 4.0 - chili suits USDA zone 13 tropical
  lowland with adequate GDD; (2) Sowing-window 4.0 - 15 Nov transplant sits in the
  cool dry window, lowering heat/pest stress; (3) a functioning drip system is
  already in place.
- Top 3 priority fixes (do-first): (a) start an IPM monitoring + threshold
  schedule (Pest 1.0 -> target 3.5); (b) correct soil acidity and rebalance NPK
  to chili uptake (Soil 1.5 -> 3.0); (c) replace fixed 6 L/plant/day with
  FAO-56 Kc-stage scheduling (Water 2.0 -> 3.5).
- Research mode: live (WebSearch/WebFetch available).

## 2. Scoping & Framework Lock (summary)
- Location: Can Tho, Mekong Delta, Vietnam (10.03 N, 105.78 E, 4 m).
- Koppen Am / USDA zone 13 / FAO AEZ tropical lowland (wet).
- LGP ~300 days; frost-free year-round; dry season Nov-Apr.
- Soil: sandy clay loam (55/22/23), pH 5.3, OM 2.1%, low N / P-Olsen 8 / K 0.18.
- Water: 4,500 m3/ha dry-season allocation, drip installed.
- Candidate crop: Capsicum annuum (chili) - GDD ~1,500 (Tbase 10 C), feasible.
- Previous rotation: Spring rice -> Autumn rice -> Spring rice (rice monoculture).
- Active frameworks: USDA hardiness & agro-ecological zoning; GDD & phenology;
  Soil triangle & NPK management; Water-use efficiency / irrigation scheduling
  (FAO-56); Integrated Pest Management (IPM); Crop rotation & companion planting;
  FAO Good Agricultural Practices (GAP).
- Dimension weights (sum=1.0) + rationale: crop-climate 0.15 (good fit, default);
  soil 0.20 (pH + NPK imbalance flagged); sowing 0.15 (window good); water 0.20
  (allocation tight, scheduling weak); pest 0.15 (no IPM); rotation 0.15
  (monoculture). Sum = 1.00.

## 3. Scoring Table

| Dimension | Weight | Score (0-5) | Framework / anchor | Justification | Citation (tier) |
|-----------|--------|-------------|---------------------|---------------|-----------------|
| Crop-climate fit | 0.15 | 4.0 | USDA hardiness & AEZ / GDD | Chili in USDA 13 tropical lowland; GDD ~1,500 reachable with margin; photoperiod neutral; low frost risk. | USDA Plant Hardiness + FAO AEZ (tier-2) |
| Soil & nutrient suitability | 0.20 | 1.5 | Soil triangle & NPK | Sandy clay loam workable but pH 5.3 below chili optimum (5.5-6.8); P-Olsen 8 (low), K 0.18 (low); 15-15-15 not matched to chili K demand. | FAO soil nutrient mgmt (tier-1) |
| Sowing-window timing | 0.15 | 4.0 | GDD & phenology | 15 Nov transplant in cool dry season; flowering/fruiting avoids wet-season anthracnose peak; heat/frost margins both present. | GDD phenology refs (tier-2) |
| Water & irrigation plan | 0.20 | 2.0 | Water-use efficiency / irrigation scheduling (FAO-56) | Fixed 6 L/plant/day ignores FAO-56 Kc stages; no critical-stage buffer; allocation 4,500 m3/ha tight vs dry-season ET. | FAO-56 (tier-1) |
| Pest/disease risk (IPM) | 0.15 | 1.0 | Integrated Pest Management (IPM) | No monitoring, no thresholds; chili prone to thrips, anthracnose, Phytophthora in wet tropics; rice monoculture raises shared pest carryover. | FAO IPM rubric (tier-1) |
| Rotation & sustainability | 0.15 | 1.5 | Crop rotation & companion planting | Rice->rice->rice->chili, no break crop, no cover crop, no residue-N budget; soil mining risk. | CGIAR rotation (tier-2) |

Weighted mean overall: 2.3 / 5

## 4. Detailed Findings
(See per-dimension anchor match in section 3; each score maps observed ->
framework anchor. Crop-climate and Sowing both at anchor 4-5; Soil, Water, Pest,
Rotation at anchor 0-2, driving the low overall.)

## 5. Challenge / Devil's-Advocate Notes

### Counter-arguments considered (>=3)
| # | Claim challenged | Counter-argument | Evidence | Severity | Outcome |
|---|------------------|------------------|----------|----------|---------|
| 1 | Crop-climate 4.0 | Late-dry-season heat > 35 C at fruit-set can cut yield even in zone 13. | Local met data (tier-2) | revises | None - 4.0 retained, but add heat-watch to roadmap. |
| 2 | Water 2.0 | 4,500 m3/ha may breach allocation at Kc peak (mid-season) if all rows run fixed 6 L/day. | FAO-56 Kc table (tier-1) | revises | Roadmap: switch to stage-based schedule + flow meter. |
| 3 | Rotation 1.5 | Rice->chili is a functional break vs continuous chili, so rotation is not zero. | Crop rotation lit (tier-2) | notes | Score kept 1.5 (break exists but no diversification/residue plan). |
| 4 | Pest 1.0 | Dry-season planting already lowers wet-season disease pressure, so 1.0 may be too harsh. | IPM refs (tier-2) | notes | 1.0 retained - the lack of any monitoring is the dominant risk. |

### Rotation-conflict check
- Previous (rice x3) vs proposed (chili): no shared host-family conflict
  (rice=Poaceae, chili=Solanaceae). No allelopathic conflict. Resolved: OK.

### Water-limit check
- Peak weekly demand at mid-season (FAO-56 Kc ~1.05) ~ 60 m3/ha/day over the
  block; with fixed 6 L/plant/day x ~27,800 plants/ha = ~167 m3/ha/day, which
  EXCEEDS the allocation-derived sustainable rate. Breach found -> roadmap fix.

### Local-regulation check
- No banned actives proposed (no actives proposed yet); buffer-strip and
  nutrient-cap rules not violated by current plan. Resolved: monitor at input
  purchase.

### Score revisions
| Dimension | Old | New | Reason |
|-----------|-----|-----|--------|
| (none) | - | - | Counter-arguments revised the roadmap, not the scores. |

### Reconciliation after challenge
- Revised weighted mean: 2.3 (delta 0.0 vs pre-challenge).

## 6. Prioritized Improvement Roadmap

| # | Recommendation | Impact | Effort | Framework basis | Expected lift | Sequence |
|---|----------------|--------|--------|-----------------|---------------|----------|
| 1 | Start weekly IPM scouting (thrips/anthracnose/Phytophthora) + action thresholds; choose resistant variety. | H | L | IPM | 1.0 -> 3.5 | 1 |
| 2 | Lime to raise pH to 6.0; switch to a chili-tuned N-K blend (e.g. 12-11-18) and split K to flowering/fruiting. | H | M | Soil triangle & NPK | 1.5 -> 3.5 | 2 |
| 3 | Replace fixed 6 L/plant/day with FAO-56 Kc-stage drip schedule; add flow meter; protect mid-season Kc peak. | H | M | Water-use efficiency / FAO-56 | 2.0 -> 3.5 | 3 |
| 4 | Insert a legume/cover-crop break between rice and chili; retain chili residues; build a simple N budget. | M | M | Crop rotation & companion planting | 1.5 -> 3.0 | 4 |
| 5 | Add a late-dry-season heat watch (>35 C) with 30% shade-net option at fruit-set. | M | L | GDD & phenology | 4.0 -> 4.5 | 5 |

(Ranked impact DESC, effort ASC - do-first ordering.)

## 7. Seasonal Calendar Timeline

| Stage | Week/date | Action | Linked recommendation |
|-------|-----------|--------|-----------------------|
| Pre-sowing | early Oct | Soil test re-run; lime application; variety selection (resistant). | 1, 2 |
| Pre-sowing | late Oct | Nursery + irrigation Kc-schedule set-up; install flow meter. | 3 |
| Sowing | 15 Nov | Transplant 0.9 x 0.4 m; basal NPK split 30%. | 2 |
| In-season | 30 DAT | Side-dress N-K (40%); start IPM scouting. | 1, 2 |
| In-season | 60 DAT | Side-dress K (30%); raise drip to Kc peak; heat watch on. | 2, 3, 5 |
| Post-harvest | Mar | Sow legume/cover break; retain residues; N budget. | 4 |

## 8. Sources & Evidence Grade
1. FAO-56 crop evapotranspiration / Kc stages - tier-1.
2. FAO Integrated Pest Management threshold rubric - tier-1.
3. FAO soil nutrient management / pH-amendment guidance - tier-1.
4. USDA Plant Hardiness Zone + FAO Agro-Ecological Zone - tier-2.
5. GDD & phenology agronomy references - tier-2.
6. CGIAR crop rotation / diversification - tier-2.
