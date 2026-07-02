# Smart Agriculture Planting Plan (season/soil/climate) - Intake Clarification

> Scenario 2 (ambiguous / incomplete input) - the skill cannot score safely
> because blocking context is missing; it asks <=5 targeted questions and stops.
> Golden reference. No fabricated data.

## Clarifying Questions (intake)

The request "Score my planting plan" cannot be evaluated against the named
frameworks (FAO Good Agricultural Practices (GAP), GDD & phenology, Soil
triangle & NPK management, IPM, USDA hardiness & agro-ecological zoning,
Water-use efficiency / FAO-56, Crop rotation) until the following blocking
fields are supplied. No values were guessed.

- Where exactly is the field? Please give the province/district or latitude/
  longitude so the Koppen class, USDA hardiness zone and FAO Agro-Ecological
  Zone can be resolved.
- Which vegetables, and is the target tomatoes or leafy greens? The GDD,
  photoperiod, water demand and pest profile differ sharply between them.
- What is the soil data (texture %, pH, EC, OM%, N/P/K)? Without it the Soil &
  nutrient dimension cannot be anchored.
- What is the water source and allocated volume, and is irrigation available?
  This drives the Water & irrigation dimension (FAO-56 Kc scheduling).
- What is the planned sowing date, irrigation method, and the last 2-3 seasons'
  crops (rotation history)?

## Frameworks that will apply once context is supplied
- USDA hardiness & agro-ecological zoning (zone resolution).
- GDD & phenology (sowing-window + stage timing).
- Soil triangle & nutrient (NPK) management (soil dimension).
- Water-use efficiency / irrigation scheduling - FAO-56 (water dimension).
- Integrated Pest Management (IPM) (pest dimension).
- Crop rotation & companion planting (rotation dimension).
- FAO Good Agricultural Practices (GAP) (overall rubric).

## Why the harness stopped
A scoped planting profile (stage 1) could not be completed because the AEZ,
candidate crop set, soil, water and rotation blockers are all missing. Per the
quality gate, the skill asks targeted questions rather than fabricating values.
Provide the answers above and the full scoring + roadmap run will proceed.
