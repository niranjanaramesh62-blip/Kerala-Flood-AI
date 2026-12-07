# Stage 4 — October 2021 event evidence and hydrometeorological alignment

## New official source incorporated
Kerala State Disaster Management Authority (KSDMA), *Event Report on Extreme Rainfall over Kerala during October 2021 (12.10.2021–26.10.2021)*.
Official URL: https://sdma.kerala.gov.in/wp-content/uploads/2022/05/Event-report_October-2021.pdf

The report contains (a) Table 1: IMD district-wise daily rainfall for 11–26 October 2021, (b) Table 2: 69 reported landslide incident entries dated 12–25 October 2021, and (c) maps including an October 2021 flood-inundation map. The report describes both flooding and landslides during this event. It explicitly lists reported landslides and their date/location in Table 2.

## Files generated
- `data/processed/imd_district_daily_rainfall_oct2021.csv`: 224 rows (14 districts × 16 dates), transcribed from Table 1.
- `data/processed/ksdma_reported_landslide_incidents_oct2021.csv`: 69 incident entries transcribed from Table 2. These are landslide incidents, not flood events.
- `data/processed/go_2021_district_event_window.csv`: 154 rows (11 districts × 14 days) representing inclusion in the G.O.(P) No.1/2022/DMD declared affected districts and period.
- `data/processed/landslide_incidents_with_district_hydrology_oct2021.csv`: incident records joined by district and date to the existing exploratory district-day hydrology table; 66/69 rows matched.
- `data/processed/imd_vs_project_rainfall_hydrology_oct2021.csv`: IMD rainfall rows joined to the exploratory project table; 178/224 rows matched.
- `src/build_stage4_event_dataset.py`: reproducible build script.

## Interpretation and restrictions
1. The G.O. declaration is explicitly “Flood / Landslide affected” and covers 12–25 October 2021. It is a combined impact declaration, not a flood-only ground-truth label.
2. The 69 rows in KSDMA Table 2 are explicitly reported landslide incidents. Do not relabel them as floods.
3. The G.O. event-window table is a district-level declaration-membership table. Each row's `declared_affected_in_go_2021=1` means the district was named in the declared event period; it does NOT mean a flood happened on every row's date. `is_daily_flood_occurrence_label` is set to 0 to signal it is not a valid daily flood label; it must not be used as a target.
4. The IMD Table 1 rainfall is a useful independent cross-check/source feature, but it is a report table, not station-level raw data. Its values should not be treated as spatially uniform village rainfall.
5. The 66/69 and 178/224 joins are district-date joins to an exploratory aggregate. They do not prove that a particular river station drains or represents a particular village. Three landslide incidents have no matching district-day aggregate in the current project table.
6. This single October 2021 event cannot support robust statewide supervised flood prediction or a reliable estimate of generalisation. Additional independent events, flood-specific labels/inundation observations, spatial units and basin/station matching are still required.
7. For any future forecast task, predictor values must be available before the forecast time. Same-day or post-event rainfall/discharge can cause temporal leakage; use lagged inputs and chronological validation.

## Key reported event facts
- KSDMA report period: 12–26 October 2021 (the G.O. declaration period is 12–25 October 2021).
- KSDMA Table 1 includes district-wise rainfall for 14 Kerala districts across 11–26 October.
- The report describes very heavy rainfall on 16 October, including 347 mm at Mundakayam (Kottayam) and 304.5 mm at Peermade (Idukki), and reports landslides in Kottayam and Idukki.
- KSDMA Table 2 contains 69 reported landslide entries, with most dated 16 October 2021.

## Current research status
Stage 4 adds event-context evidence and incident-level landslide records, plus reproducible joins. It does not yet create a valid flood-only supervised target and does not train a final prediction model. Next: obtain flood-specific dated inundation/impact observations for multiple events (2018, 2019, 2021, 2023 etc.), retain separate flood and landslide classes, geocode validated village/incident locations, and match them to appropriate catchments/stations before modelling.
