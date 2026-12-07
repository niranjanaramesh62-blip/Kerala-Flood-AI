# KERALA FLOOD-AI 🌧️

**An explainable, data-driven research prototype exploring rainfall, river observations and disaster-event evidence in Kerala, India.**

> **Status: Research prototype / exploratory analysis.** This repository does not yet contain a validated flood-prediction model and must not be used as an operational early-warning system.

## Project overview

KERALA FLOOD-AI brings together daily rainfall observations, river hydrology measurements and official disaster documentation to investigate whether these sources can support future flood-risk modelling in Kerala.

### What is included in this release

- Real Kerala daily rainfall observations and cleaned derivatives.
- CWC river velocity, water-level and discharge observations (2021–2025).
- Exploratory district-day rainfall/hydrology aggregation.
- Government of Kerala October 2021 and August 2019 flood/landslide affected-village orders (combined impact declarations).
- KSDMA October 2021 event-report extracts: IMD district-day rainfall and reported landslide incidents.
- Reproducible preprocessing scripts, data audits, data dictionary and a Streamlit exploration dashboard.

## Current data snapshot

| Component | Current contents |
|---|---|
| Rainfall | 53,162 station observations in the original uploaded dataset; 115 stations reported in the initial audit |
| CWC hydrology | 60,729 records in the 2021–2025 source file; 40 stations reported in the initial audit |
| Exploratory integration | 10,023 matched district-day observations in the Stage 2 exploratory join |
| October 2021 IMD table | 224 district-day rainfall rows transcribed from the KSDMA report |
| October 2021 incident table | 69 reported landslide entries transcribed from KSDMA Table 2 |
| August 2019 event evidence | Official order declares 1,038 villages in 13 districts Flood / Landslide affected; scanned village annexure retained as source PDF |

Counts describe the current project files and prior audit; rerun the scripts and inspect outputs if files are replaced or updated.

## Run locally

### 1. Requirements

- Python 3.10 or newer recommended
- Git (optional, for version control)

### 2. Create an environment and install packages

**Windows (PowerShell):**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Launch the dashboard

```bash
streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`). Open it in your browser.

### 4. Rebuild the exploratory data products

Run from the repository root:

```bash
python src/build_exploratory_join.py
python src/build_stage4_event_dataset.py
```

## Repository structure

```text
KERALA-FLOOD-AI/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── raw/                 # Original source files and source documents
│   └── processed/           # Cleaned and exploratory derived datasets
├── outputs/                 # Exploratory charts and audit outputs
├── reports/                 # Research plan, audits and data dictionary
└── src/                     # Reproducible preprocessing scripts
```

## Research integrity: what this project does NOT claim

1. The Government Order G.O.(P) No.1/2022/DMD dated 03-02-2022 declares villages as **Flood / Landslide affected** for 12–25 October 2021. It is a combined impact declaration, not a flood-only daily occurrence label.
2. The Government Order G.O.(P) No.1/2019/DMD dated 23-08-2019 declares 1,038 villages in 13 districts as **Flood / Landslide affected** in the context of August 2019 monsoon calamities. It does not provide village-specific daily occurrence dates or separate flood-only from landslide-only impacts.
3. KSDMA's October 2021 Table 2 lists **landslide incidents**. These 69 records must not be relabelled as flood incidents.
4. The district event-window table records declaration membership, not proof that a flood occurred on every date in each district.
5. The 2019 village annexure is preserved as a scanned source PDF; the 1,038 village entries have not yet been fully digitised and geocoded.
6. District-date joins are exploratory. They do not prove that an individual river gauge represents a specific village or catchment.
7. A small number of event declarations and incomplete negative examples cannot support a robust statewide supervised flood-prediction claim.
8. No model accuracy, operational alert capability or validated flood probability is claimed in this release.

## Planned next steps

- Digitise and geocode village-level affected-area evidence from additional historical events.
- Separate flood, landslide and other impact categories.
- Match locations to appropriate river basins, gauges and rainfall stations.
- Define a forecast horizon and construct leakage-safe lagged predictors.
- Assemble verified positive and negative examples across multiple years.
- Train baseline models (e.g., logistic regression and random forest), compare them with stronger models where justified, and evaluate with chronological and spatial holdouts.
- Report precision, recall, F1, PR-AUC, calibration and false-alarm burden rather than accuracy alone.

## Data sources and attribution

- Government of Kerala, G.O.(P) No.1/2022/DMD, 03 February 2022 (source PDF retained under `data/raw/`).
- Government of Kerala, G.O.(P) No.1/2019/DMD, 23 August 2019 (source PDF retained under `data/raw/`).
- Kerala State Disaster Management Authority, *Event Report on Extreme Rainfall over Kerala during October 2021*: https://sdma.kerala.gov.in/wp-content/uploads/2022/05/Event-report_October-2021.pdf
- National Water Data Portal: Kerala daily rainfall and CWC river hydrology datasets. Original source downloads are retained under `data/raw/` where supplied.

The source datasets and government documents may have their own terms of use and attribution requirements. Their presence here does not imply that all third-party data are relicensed under a single project licence. Check source terms before redistribution or commercial use.

## Citation / academic use

If you use this repository in academic work, cite the underlying government datasets and reports as well as this project. Document the exact dataset version and processing commit used in any analysis.

## Disclaimer

This is an educational and research prototype. It is not an official product of KSDMA, CWC, IMD, NRSC or the Government of Kerala. Do not use it for evacuation, emergency response or public safety decisions.
