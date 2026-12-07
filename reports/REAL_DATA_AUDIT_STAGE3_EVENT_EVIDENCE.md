# Stage 3 — Official 2021 event evidence integrated

## Source
Government of Kerala, Disaster Management (A) Department, G.O.(P) No.1/2022/DMD, dated 03-02-2022.

## What the order states
The order describes severe calamities from 12-10-2021 to 25-10-2021, caused by excessive rainfall, flooding, landslide and consequent disasters. It declares 305 villages in 39 taluks across 11 districts as Flood/Landslide affected.

## How this is used
The project now stores the original PDF and a structured event-level metadata record at:
- `data/raw/kerala_go_flood_landslide_affected_villages_2021.pdf`
- `data/processed/official_event_metadata_2021.csv`

## Critical limitations
1. The official declaration combines flood and landslide impacts. It is not a flood-only label.
2. The declaration is for the period 12–25 October 2021; it does not give a separate event date for every village.
3. A village being declared affected does not establish the exact flood onset, depth, duration, or river basin.
4. Village-level modelling requires reliable village boundaries/coordinates and careful matching to rainfall and river stations.
5. The October 2021 declaration alone is one event window, not enough independent events to validate a statewide predictive model.
6. Do not treat all other village-days as confirmed negatives. They are unlabelled unless supported by additional records.

## Current research status
This is a documented event-evidence integration step. It does NOT yet create a validated supervised training target or prove predictive performance. The next step is to extract and geocode the 305 village entries and add independent event windows (for example, official 2018 and 2019 declarations and event reports) before constructing labels.

## Reproducibility
Original PDF is retained unchanged in `data/raw/`. Structured metadata is in `data/processed/official_event_metadata_2021.csv`.
