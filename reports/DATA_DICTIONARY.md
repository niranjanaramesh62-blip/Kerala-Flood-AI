# Data dictionary

## rainfall_clean.csv
`date`, `timestamp`, `station`, `district`, `River`, `Basin`, `latitude`, `longitude`, `rainfall_mm`.

## cwc_discharge_clean.csv
`date`, `timestamp`, `station`, `district`, `River`, `Basin`, `latitude`, `longitude`, `water_level_m`, `discharge_m3_s`, `Velocity (m/sec)`, `Area (m2)`.

## district_daily_rainfall_discharge_exploratory.csv
One row per matched calendar date and normalized district. Contains rainfall station-day counts, rainfall mean/max, number of rainfall stations, CWC record counts, mean/max discharge, mean water level and CWC station counts. This is an exploratory aggregate, not a catchment-matched model table.
