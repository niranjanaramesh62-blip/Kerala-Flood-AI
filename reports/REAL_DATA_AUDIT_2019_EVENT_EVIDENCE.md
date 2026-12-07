# 2019 official event evidence — data audit

## Source document
- Government of Kerala, Disaster Management (A) Department.
- Order: G.O.(P) No.1/2019/DMD.
- Dated: 23 August 2019, Thiruvananthapuram.
- Subject: list of villages, taluks and districts notified as flood / landslide affected.
- Page 1 states that 1,038 villages in 13 districts are declared Flood / Landslide affected in the context of severe calamities during August 2019 (South West Monsoon).
- Pages 3–22 contain the annexure table with serial-numbered village, taluk and district entries. The last visible serial number is 1,038.

## Correct interpretation
This is an official combined **Flood / Landslide affected** declaration. It does not classify each village as flood-only or landslide-only, and it does not supply exact daily onset dates for each village. The August 2019 period is an event context, not a verified daily occurrence label. Do not convert every village-day in August to a confirmed flood positive.

## Project integration
The source PDF is retained at:
`data/raw/kerala_go_flood_landslide_affected_villages_2019.pdf`

A source-level metadata row is stored at:
`data/processed/official_event_metadata_2019.csv`

The village annexure is retained in its original scanned PDF form. A machine-readable transcription and geocoding are future tasks; do not treat this metadata CSV as the 1,038-row village table.

## Research use
Use this document as historical event-context evidence and as a source for future village-level digitisation. Before supervised modelling, obtain independent evidence distinguishing flood from landslide impacts, more precise event dates, and reliable non-event examples. Match villages to coordinates, catchments and relevant gauges before joining to hydrological predictors.
