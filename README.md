# DHL U.S. Facility Network Analysis

Exploratory data analysis of DHL's U.S. network (**24,072 locations** across **51** states/DC) covering location mix, geographic concentration, geocoding match quality, and weekday/Saturday pickup coverage.

## Repository Files
- `DHL_Facilities data.csv` — Original dataset (24,072 rows × 18 columns).
- `DHL_analysis.ipynb` — Updated Jupyter Notebook (**fixes** CSV filename mismatch, `MATCH_STATUS` label `"OK"`, and `LAST_PICKUP` schedule-text parsing).
- `analyze_dhl.py` — Standalone Python summary script.
- `DHL_Findings_Summary.md` — Verified findings computed from the CSV.
- `dhl_top_states.svg` / `dhl_location_types.svg` — Summary visualisations.

## Visual Overview
![Top 10 U.S. States by DHL Facility Count](dhl_top_states.svg)
![DHL U.S. Network by Location Type](dhl_location_types.svg)

## Run Locally
```bash
pip install pandas numpy matplotlib seaborn
python analyze_dhl.py
```
