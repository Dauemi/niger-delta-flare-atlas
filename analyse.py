"""Reproduce the Niger Delta Flare Atlas headline numbers.
Usage: python analyse.py data/nigeria_flare_sites_2012_2025.csv
Source: World Bank GFMR per-site flare volume estimates (VIIRS Nightfire).
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/nigeria_flare_sites_2012_2025.csv"
df = pd.read_csv(path)
print(f"Site-year records: {len(df):,} | distinct flare locations: {df['id'].nunique()}")
for year in [2012, 2021, 2023, 2025]:
    y = df[df.Year == year]
    print(f"{year}: {y.BCM.sum():.3f} bcm | active sites: {(y.BCM > 0).sum()}")
    for loc, g in y.groupby("Location"):
        print(f"  {loc}: {g['id'].nunique()} sites, {g.BCM.sum():.3f} bcm")
# Gbarain: flares within ~5 km of Gbaran/Ubie (approx. 5.03N, 6.30E) are
# pre-extracted in gbarain_nearby_flares.csv with a dist_km column.
