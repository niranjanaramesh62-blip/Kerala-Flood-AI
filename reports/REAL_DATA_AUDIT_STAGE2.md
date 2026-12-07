# KERALA FLOOD-AI — Real Data Integration Audit (Stage 2)

## Status
The new CWC Kerala 2021–2025 river velocity/discharge file has been inspected. It resolves the previous temporal mismatch with the rainfall file and allows a **descriptive district-day integration**. It does **not** by itself provide verified flood-event labels, so supervised flood prediction is not yet scientifically justified.

## 1. Rainfall dataset
- Rows: 53,162
- Stations: 115
- Districts: 15
- Date range: 2021-01-01 08:00:00 to 2025-03-29 08:00:00
- Missing rainfall values: 0

## 2. CWC discharge dataset (new upload)
- Rows: 60,729
- Stations: 40
- Districts: 15
- Date range: 2021-01-01 08:00:00 to 2025-12-31 09:00:00
- Missing river water levels: 1038
- Missing total discharge values: 0

The CWC file includes water level, area, velocity and total discharge fields. Its date range overlaps the rainfall series from 2021-01-01 08:00:00 through 2025-03-29 08:00:00.

## 3. District-day integration
For a first exploratory join, rainfall station records and CWC station records were aggregated by calendar date and district. District-name aliases were normalized: `TRICHUR` to `THRISSUR`, and `PALGHAT` to `PALAKKAD`.

- Rainfall district-days: 10,964
- CWC district-days: 21,582
- Matched district-days: 10,023
- Matched districts: 13 — ERNAKULAM, IDUKKI, KANNUR, KASARAGOD, KOLLAM, KOTTAYAM, KOZHIKODE, MALAPPURAM, PALAKKAD, PATHANAMTHITTA, THIRUVANANTHAPURAM, THRISSUR, WAYANAD
- Rainfall-only districts: ALAPPUZHA
- CWC-only districts: None
- Matched date range: 2021-01-01 to 2025-03-29

**Important:** this is an ecological district-level daily aggregation, not a station-to-catchment hydrological match. Rain gauges and river gauges in the same district may represent different catchments. It is suitable for exploratory descriptive analysis, not yet a validated prediction dataset.

## 4. Why no flood model has been trained
Neither uploaded CSV provides a verified target indicating whether a flood event occurred in a specific district/catchment and time window. High rainfall or high discharge cannot simply be relabelled as a flood. Doing so would bake an arbitrary assumption into the labels and produce misleading performance scores.

## 5. Next research requirement
Add dated flood-event labels or georeferenced inundation observations from authoritative sources. The target should be defined at a spatial unit and forecast horizon that can be aligned to predictors. Then build a chronological, and preferably spatial, train/test evaluation.

## 6. Outputs
- Original uploaded files preserved in `data/raw/`
- Cleaned rainfall and CWC discharge tables in `data/processed/`
- Exploratory district-day integrated table
- District coverage CSV
- Audit JSON
- Rainfall/discharge visualizations
- Research plan and data dictionary

## 7. Data provenance
The files are user-provided downloads from the National Water Data Portal. Preserve the original files and record download dates and portal metadata in the final research submission.
