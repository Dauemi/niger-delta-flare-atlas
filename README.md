# Niger Delta Flare Atlas 🔥

**How much gas is Nigeria actually burning — and could the communities living next to it use it instead?**

An animated GIS atlas of every Nigerian gas flare location, built on the World Bank Global Gas Flaring Reduction Partnership (GFMR) per-site satellite estimates derived from NOAA VIIRS Nightfire, 2012–2025.

## Headline findings (reproducible — run `analyse.py`)
| Year | Nigeria flared | Active sites |
|---|---|---|
| 2012 | 9.275 bcm | 237 |
| 2023 | 5.100 bcm | 332 |
| 2025 | 6.601 bcm | 259 |

- **476 flare locations** in total: 373 onshore (4.035 bcm in 2025), 103 offshore (2.566 bcm in 2025); 6,664 site-year records.
- Progress is reversing: flaring fell to 5.1 bcm in 2023, then rose back to 6.6 bcm in 2025.
- **Gbarain, Bayelsa:** two flares within ~5 km of the Gbaran/Ubie gas plant flared 0.046 bcm in 2025 (0.039 + 0.007 bcm), but only ~0.007 bcm in 2021. At 40% engine efficiency that is ~21 MW in 2025 versus ~3 MW in the worst year — sizing must use the worst year, not the best. Nearby Obunagha needs ~0.23 MW peak. The gas and a power plant are already there; the last mile is what fails.
- **Obunagha microgrid screening (HOMER-ready, not yet HOMER-validated):** ~230 kW peak, ~1,050 MWh/yr; petrol-generator baseline ~$0.49/kWh vs flare-gas genset ~$0.06/kWh.

## Assumptions — read before quoting
Gas-to-power conversions assume **all flared gas is captured and used, 40% engine efficiency, and 1.2 MWh per home per year**. "Homes it could power" is a potential, not a delivery claim. Satellite flare volumes are estimates with uncertainty; they indicate scale and trend, not metered flow. HOMER figures are screening estimates pending validation in HOMER Pro.

## Data
World Bank GFMR, *Flare Volume Estimates by Individual Flare Location* (VIIRS Nightfire, NOAA / Payne Institute). Download the per-site file from the GFMR page and save the Nigeria extract as `data/nigeria_flare_sites_2012_2025.csv` (not redistributed here).

## Run it
```bash
python analyse.py data/nigeria_flare_sites_2012_2025.csv
```

## Author
Dauemi Roy Burutolu — ECE Paris (MSc Sustainable Energy Futures), University of Hull (MSc Renewable Energy & Low-Carbon Solutions), Niger Delta University (BEng Mechanical Engineering). Seeking a 6-month end-of-studies internship from April 2027 in energy forecasting, data analysis or methane MRV in Europe.
