# Research plan

## Working title
An Explainable, Data-Driven Flood Risk Assessment Framework for Kerala

## Research question
Can rainfall accumulation and river observations support short-horizon flood-event risk estimates at a defensible river-basin or station-catchment scale?

## Data currently available
- Kerala SW daily rainfall, 2021 to 29 March 2025
- CWC Kerala river water level, area, velocity and discharge observations, 2021–2025
- Exploratory district-day integration across 13 matched districts

## Critical gap
No verified flood-event labels are included in the two uploaded CSVs. A supervised flood-event classifier must wait for dated flood incidents or georeferenced inundation labels.

## Next steps
1. Obtain authoritative dated flood event/inundation records.
2. Define spatial unit (preferably station catchment or river basin) and forecast horizon.
3. Link gauges to the relevant catchments, not merely the same district.
4. Engineer antecedent rainfall and lagged hydrological features.
5. Establish baseline and Random Forest/gradient boosting models.
6. Evaluate with chronological and spatial holdouts; report recall, precision, F1, PR-AUC, calibration and false-alarm burden.
7. Explain model outputs using permutation importance or SHAP.

Never use future observations as predictors; avoid leakage and do not call a rainfall threshold a verified flood label.
