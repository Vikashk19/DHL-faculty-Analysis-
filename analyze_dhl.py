"""Reproducible EDA script for DHL U.S. Facility Network Analysis."""
import pandas as pd

df = pd.read_csv("DHL_Facilities data.csv", low_memory=False)
print(f"Total facilities: {len(df):,} | States/DC: {df['STATE'].nunique()} | Cities: {df['CITY'].nunique():,}")
print("\nMatch Status:")
print(df["MATCH_STATUS"].value_counts())
print("\nLocation Types:")
print(df["LOCATION_TY"].value_counts())
print("\nTop 10 States:")
print(df["STATE"].value_counts().head(10))

no_sat = df["LAST_PICKUP"].astype(str).str.contains("no Sat", case=False, na=False)
has_sat = df["LAST_PICKUP"].astype(str).str.contains(r"\bSat\b", case=False, na=False) & ~no_sat
print(f"\nSaturday Pickup -> Yes: {has_sat.sum():,} | No: {no_sat.sum():,}")
cutoff = df["LAST_PICKUP"].astype(str).str.extract(r"(\d{1,2}:\d{2}\s*[AP]m)")[0].str.upper().str.strip()
print("\nTop Weekday Cutoff Times:")
print(cutoff.value_counts().head(8))
