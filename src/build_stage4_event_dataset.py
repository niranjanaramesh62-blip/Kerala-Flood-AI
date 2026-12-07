"""Build October 2021 evidence datasets from official Kerala sources.

IMPORTANT: The government order is a combined flood/landslide declaration.
The incident table below contains reported LANDSLIDE incidents, not flood labels.
Neither table is a validated daily flood-prediction target.
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data' / 'processed'
OUT.mkdir(parents=True, exist_ok=True)

# Government of Kerala G.O.(P) No.1/2022/DMD: district declaration scope.
districts = ['Thiruvananthapuram','Wayanad','Palakkad','Alappuzha','Pathanamthitta',
             'Kozhikode','Kottayam','Kollam','Idukki','Malappuram','Thrissur']
daily=[]
for d in districts:
    for dt in pd.date_range('2021-10-12','2021-10-25'):
        daily.append({'date':dt.date().isoformat(),'district':d,'district_key':d.upper(),
          'declared_affected_in_go_2021':1,
          'official_event_category':'Flood / Landslide affected (combined declaration)',
          'event_start':'2021-10-12','event_end':'2021-10-25',
          'is_daily_flood_occurrence_label':0,
          'label_note':'1 denotes membership in the declared event window, NOT confirmed flood occurrence on this specific day.'})
pd.DataFrame(daily).to_csv(OUT/'go_2021_district_event_window.csv',index=False)

# IMD district-wise daily rainfall table transcribed from KSDMA October 2021 event report, Table 1.
dates=pd.date_range('2021-10-11','2021-10-26')
rows={
'Alappuzha':[34.7,43.7,12,28.8,3.2,24.6,44.8,4.2,2.6,3.2,34.2,0.2,10.4,6.7,0,16.1],
'Ernakulam':[8.6,51,27.9,22.8,3.7,11.4,97.4,44.3,23.5,0,35.1,2.5,25.9,4.5,1,10.2],
'Idukki':[8.8,75.5,13.1,19.2,16.7,4,147.2,40,17.6,3.3,41.4,29.7,8.7,31.7,9.3,25.2],
'Kannur':[10.8,104.6,81.6,3.8,0.3,0.2,94.1,26.2,6.1,0,11.2,0.1,0.3,0,20.2,3.1],
'Kasaragod':[6.2,88.7,87.5,1.7,2.7,12.5,37.4,19.4,3.1,0,18.9,3.2,0,0,0,24.9],
'Kollam':[31.8,80.9,4.9,37.7,5.1,51.8,89,27.9,1.1,1.9,17.2,5.2,11.9,32.7,0.2,10],
'Kottayam':[22.6,47.4,19.8,16.2,10.5,20.4,118.7,12.9,6.3,2.5,18.7,15.4,6.5,15.2,0,17.2],
'Kozhikode':[26,164.9,71.6,1.3,0.6,0,63.9,31.4,7.1,0,14.3,0.1,4.9,14.6,0.5,0],
'Malappuram':[6.8,129.3,32.5,5.1,5.6,0.3,43.8,20.4,1.7,1.7,27,5,8.1,4.1,9.5,4.4],
'Palakkad':[5.4,93.8,19.1,11,7.8,1.4,67.7,37.3,17.2,4.6,40.4,14.6,40.2,4.7,8.4,12.5],
'Pathanamthitta':[10.4,59.1,16.1,16.8,23.1,59.3,111.8,36.3,0.4,0.4,42,5.6,4.1,76.9,0,35.3],
'Thiruvananthapuram':[33,29.4,2.2,32,3.7,60.6,48,12.8,1.2,0,2.2,2.9,0.2,24,0,22.8],
'Thrissur':[7.4,66.3,37.3,10.8,15.3,0.8,64.1,79.9,11.1,1.3,41.7,5.4,37.1,7.8,2.4,4.2],
'Wayanad':[7.2,12,12.4,1.4,2.3,0.1,42.1,29.2,2.1,0,41.4,1,12.3,21.7,4.7,0.3],
}
imd=[]
for district, vals in rows.items():
    for dt,val in zip(dates,vals):
        imd.append({'date':dt.date().isoformat(),'district':district,'district_key':district.upper(),'imd_district_mean_rainfall_mm':val,
          'source':'KSDMA Event Report on Extreme Rainfall over Kerala, October 2021, Table 1 (IMD Thiruvananthapuram)'})
imd_df=pd.DataFrame(imd)
imd_df.to_csv(OUT/'imd_district_daily_rainfall_oct2021.csv',index=False)

# Reported landslide events, transcribed from KSDMA Event Report Table 2 (69 rows).
inc=[]
def add(n,dist,taluk,village,loc,date): inc.append({'incident_no':n,'district':dist,'taluk':taluk,'village':village,'incident_location':loc,'date':pd.to_datetime(date,dayfirst=True).date().isoformat(),'incident_type':'reported landslide','source_table':'KSDMA October 2021 Event Report, Table 2','source_note':'Transcribed official report entry; spelling follows report where practical.'})
add(1,'Palakkad','Mannarkadu','Attapadi road','Attapadi road','12-10-2021')
add(2,'Kollam','Pathanapuram','Piravanthoor','Karavoor','16-10-2021')
for n,loc in enumerate(['Kuzhimbully','Cholathadam','Kaipally','Adivaram','Eethumpally'],3): add(n,'Kottayam','Meenachil','Poonjar Thekkekara',loc,'16-10-2021')
for n,loc in enumerate(['Mangalagiri bhagam','Marmala Aruvi Bhagam'],8): add(n,'Kottayam','Meenachil','Teekoy',loc,'16-10-2021')
for n,loc in enumerate(['Anjukudiyar','Mankombu','Anjumala'],10): add(n,'Kottayam','Meenachil','Moonilavu',loc,'16-10-2021')
for n,loc in enumerate(['Kodunga','Plappally','Thalunkal','Kavaali','Valiyentha','Mlakkara','Mooppanmala','Mundappally','Elamkadu','Njarkadu','Chanthanplappally','Koonad'],13): add(n,'Kottayam','Kanjirappally','Kootickal',loc,'16-10-2021')
for n,loc in enumerate(['Cherumala','Azhamala','Vattakkavu'],25): add(n,'Kottayam','Kanjirappally','Edakkunnam',loc,'16-10-2021')
for n,loc in enumerate(['Karadimala','Parathanam','Vettukulamkuzhi'],28): add(n,'Kottayam','Kanjirappally','Mundakkayam',loc,'16-10-2021')
add(31,'Kottayam','Kanjirappally','Erumely North','Assambani','16-10-2021')
for n,loc in enumerate(['Mundakkayam Block','Kombukutty','Madukka','Chakirimedu','Pulinthanam Padi'],32): add(n,'Kottayam','Kanjirappally','Koruthodu',loc,'16-10-2021')
for n,loc in enumerate(['Cheruvallikulam','Aanachari','Nediyoram','Puzhap','Amalagiri','Thekkemala','Paloorkavu','Kombanpara','Madamba','Vagamala','Karainkkad'],37): add(n,'Idukki','Peerumadu','Peruvandhanam',loc,'16-10-2021')
for n,loc in enumerate(['Mackochi','Kanakapuram','Mukkulam','Vembil','Enthayar','Poovanchi','Kuttiplangad','Urumbikkara','Vadakkemala','Meloram','Mepuzha','Kochupalam'],48): add(n,'Idukki','Peerumadu','Kokkayar',loc,'16-10-2021')
add(60,'Palakkad','Ottapalam','Vellinezhi','','17-10-2021')
add(61,'Palakkad','Chittoor','','B/W Parambikulam & Thoonkadavu','18-10-2021')
add(62,'Palakkad','Alathur','Kizhakancheri','Odathodu-Padagithodu road','20-10-2021')
add(63,'Kottayam','Meenachil','Teekoy','Magalagiri 36 acre','20-10-2021')
add(64,'Malappuram','Peruthalmanna','Araku prambu','Mattarakal','20-10-2021')
add(65,'Idukki','Devikulam','Manakandam','Ancham mile','20-10-2021')
add(66,'Wayanad','Vythiri','Kalpetta','Chena Mala','20-10-2021')
add(67,'Pathanamthitta','Konni','Seethathode','Kottaman para','23-10-2021')
add(68,'Pathanamthitta','Ranni','Narani puram','Kurumban muzhi','23-10-2021')
add(69,'Pathanamthitta','Ranni','Narani puram','Kurumban muzhi','25-10-2021')
inc_df=pd.DataFrame(inc)
inc_df['district_key']=inc_df['district'].str.upper()
inc_df.to_csv(OUT/'ksdma_reported_landslide_incidents_oct2021.csv',index=False)

# Join incidents to available district-day hydrology data (keep unmatched rows).
base=pd.read_csv(OUT/'district_daily_rainfall_discharge_exploratory.csv')
base['date']=pd.to_datetime(base['date']).dt.strftime('%Y-%m-%d')
joined=inc_df.merge(base,on=['date','district_key'],how='left',indicator=True)
joined.to_csv(OUT/'landslide_incidents_with_district_hydrology_oct2021.csv',index=False)

# Join official daily district rainfall table with existing exploratory district data.
joined2=imd_df.merge(base,on=['date','district_key'],how='left',indicator=True)
joined2.to_csv(OUT/'imd_vs_project_rainfall_hydrology_oct2021.csv',index=False)

print('Wrote',len(daily),'district-window rows,',len(imd_df),'IMD district-day rows,',len(inc_df),'reported landslide incident rows.')
print('Incident rows with district-day project data:',int((joined['_merge']=='both').sum()),'/',len(joined))
print('IMD district-day rows with project data:',int((joined2['_merge']=='both').sum()),'/',len(joined2))
