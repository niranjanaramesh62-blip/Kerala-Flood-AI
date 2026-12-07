from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"

st.set_page_config(page_title="KERALA FLOOD-AI", page_icon="🌧️", layout="wide")
st.title("🌧️ KERALA FLOOD-AI")
st.caption("Research prototype | Kerala, India | Rainfall, river observations and disaster-event evidence")
st.warning("Research prototype only — not an operational warning system. The current event evidence does not constitute a validated flood-only daily target, so this release does not claim predictive accuracy.")

@st.cache_data
def load_csv(name):
    path = DATA / name
    return pd.read_csv(path) if path.exists() else pd.DataFrame()

rain = load_csv("rainfall_clean.csv")
hydro = load_csv("district_daily_rainfall_discharge_exploratory.csv")
incidents = load_csv("ksdma_reported_landslide_incidents_oct2021.csv")
imd = load_csv("imd_district_daily_rainfall_oct2021.csv")
event = load_csv("official_event_metadata_2021.csv")

c1,c2,c3,c4 = st.columns(4)
c1.metric("Rainfall observations", f"{len(rain):,}" if not rain.empty else "Unavailable")
c2.metric("Exploratory district-days", f"{len(hydro):,}" if not hydro.empty else "Unavailable")
c3.metric("Reported landslide entries", f"{len(incidents):,}" if not incidents.empty else "Unavailable")
c4.metric("IMD event rainfall rows", f"{len(imd):,}" if not imd.empty else "Unavailable")

st.subheader("Explore rainfall observations")
if not rain.empty:
    rain["date"] = pd.to_datetime(rain["date"], errors="coerce")
    districts = sorted(rain["district"].dropna().astype(str).unique())
    selected = st.selectbox("Select district", ["All Kerala"] + districts)
    view = rain if selected == "All Kerala" else rain[rain["district"].astype(str) == selected]
    daily = view.groupby("date", as_index=True)["rainfall_mm"].agg(["mean", "max"]).sort_index()
    st.line_chart(daily.rename(columns={"mean":"Mean station rainfall (mm)", "max":"Maximum station rainfall (mm)"}))
    st.caption("Daily values are aggregated from available station observations. They are not spatially uniform village-level rainfall estimates.")
else:
    st.info("Cleaned rainfall dataset not found. Run the preprocessing scripts or check data/processed.")

st.subheader("October 2021 disaster evidence")
left,right = st.columns(2)
with left:
    if not imd.empty:
        imd["date"] = pd.to_datetime(imd["date"], errors="coerce")
        district_opts = sorted(imd["district"].dropna().astype(str).unique())
        d = st.selectbox("IMD district rainfall", district_opts, key="imd_district")
        chart = imd[imd["district"].astype(str) == d].sort_values("date").set_index("date")
        st.bar_chart(chart["imd_district_mean_rainfall_mm"])
    else:
        st.info("IMD event rainfall table unavailable.")
with right:
    if not incidents.empty:
        counts = incidents.groupby("district").size().sort_values(ascending=False)
        st.bar_chart(counts.rename("Reported landslide entries"))
        st.caption("These are reported landslide entries, not flood incident labels.")
    else:
        st.info("Landslide incident table unavailable.")

st.subheader("District-day exploratory hydrology")
if not hydro.empty:
    district_list = sorted(hydro["district_key"].dropna().astype(str).unique())
    hd = st.selectbox("Hydrology district", district_list, key="hydro_district")
    hv = hydro[hydro["district_key"].astype(str) == hd].copy()
    hv["date"] = pd.to_datetime(hv["date"], errors="coerce")
    hv = hv.sort_values("date").set_index("date")
    cols = [x for x in ["rainfall_mean_mm", "discharge_mean_m3_s", "water_level_mean_m"] if x in hv.columns]
    st.dataframe(hv[cols].tail(30), use_container_width=True)
else:
    st.info("Exploratory hydrology dataset unavailable.")

with st.expander("Research limitations and responsible interpretation"):
    st.markdown("""
    - The 2021 Government Order declares **Flood / Landslide affected** villages and is not a flood-only daily label.
    - The KSDMA incident table contains reported **landslides**; do not relabel them as floods.
    - District-date joins do not establish that a river station represents a particular village or catchment.
    - Same-day or post-event measurements can cause temporal leakage in a forecast model.
    - This dashboard is for exploration and research demonstration, not public safety decisions.
    """)

st.subheader("Project documentation")
st.markdown("See `README.md`, `reports/` and `reports/DATA_DICTIONARY.md` for provenance, methods and limitations.")
st.caption("KERALA FLOOD-AI • Open research prototype • Data sources remain subject to their respective terms.")
