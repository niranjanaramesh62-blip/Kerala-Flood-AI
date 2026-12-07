from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; RAW=ROOT/"data/raw"; OUT=ROOT/"data/processed"; OUT.mkdir(exist_ok=True)
r=pd.read_csv(next(RAW.glob("rainfall*.csv"))); c=pd.read_csv(next(RAW.glob("cwc*.csv")))
r["date"]=pd.to_datetime(r["Data Acquisition Time"],dayfirst=True,errors="coerce").dt.floor("D")
c["date"]=pd.to_datetime(c["Data Acquisition Time"],dayfirst=True,errors="coerce").dt.floor("D")
r["rainfall_mm"]=pd.to_numeric(r["Manual Daily Rainfall (mm)"],errors="coerce")
c["discharge_m3_s"]=pd.to_numeric(c["Total_discharge (m3/sec)"],errors="coerce")
c["water_level_m"]=pd.to_numeric(c["River Water Level (m)"],errors="coerce")
def norm(x):
 s=str(x).strip().upper()
 return {"TRICHUR":"THRISSUR","PALGHAT":"PALAKKAD"}.get(s,s)
r["district_key"]=r.District.map(norm); c["district_key"]=c.District.map(norm)
ra=r.groupby(["date","district_key"]).agg(rainfall_station_records=("rainfall_mm","count"),rainfall_mean_mm=("rainfall_mm","mean"),rainfall_max_mm=("rainfall_mm","max"),rainfall_stations=("Station","nunique")).reset_index()
ca=c.groupby(["date","district_key"]).agg(cwc_records=("discharge_m3_s","count"),discharge_mean_m3_s=("discharge_m3_s","mean"),discharge_max_m3_s=("discharge_m3_s","max"),water_level_mean_m=("water_level_m","mean"),cwc_stations=("Station","nunique")).reset_index()
m=ra.merge(ca,on=["date","district_key"],how="inner")
m.to_csv(OUT/"district_daily_rainfall_discharge_exploratory.csv",index=False)
print("Matched district-days:",len(m),"districts:",m.district_key.nunique())
