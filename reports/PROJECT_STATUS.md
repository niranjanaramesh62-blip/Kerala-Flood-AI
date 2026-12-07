# Project status — GitHub v1.0

## Completed
- Imported and cleaned supplied rainfall and CWC data.
- Built exploratory district-day integration.
- Incorporated official October 2021 and August 2019 Government of Kerala flood/landslide declarations as event-context evidence.
- Transcribed the KSDMA October 2021 IMD district rainfall table and reported landslide incident table.
- Added 2019 order metadata; retained its 1,038-village scanned annexure PDF as a source document.
- Created exploratory joins, audit reports, and a Streamlit exploration dashboard.

## Not completed
- Full machine-readable transcription and geocoding of the 1,038 villages in the 2019 order.
- A validated flood-only event label set.
- Village-to-catchment / gauge matching.
- Sufficient independent flood events and verified non-event examples.
- Leakage-safe model training and external/spatial validation.
- Operational forecasting or alerting.

## Release statement
This GitHub v1.0 release is a reproducible data-integration and exploratory research prototype. Machine-learning prediction is a planned research phase, not a completed result. The 2019 and 2021 orders combine flood and landslide impact categories and must not be treated as flood-only labels.
