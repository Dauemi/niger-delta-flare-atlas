# Nigeria Oil & Gas Atlas 🌊🛢️

**One real GIS map of Nigeria's entire oil & gas system — wellhead → flow station → pipeline → terminal → tanker → Europe.**

![Atlas map](media/map.png)

![Poster](media/poster.png)

## What's mapped
- **652 open-data extraction units** — 445 onshore / 176 offshore / 31 deepwater: 15 OSM wellheads, 102 offshore platforms, 59 facilities, 476 satellite-detected flare/extraction sites (World Bank GFMR, VIIRS Nightfire)
- **41 stations** — export terminals (Bonny, Forcados, Escravos, Qua Iboe, Brass…), deepwater FPSOs (Bonga, Erha, Agbami, Akpo, Egina), refineries (Port Harcourt, Warri, Kaduna, Dangote Lekki), NLNG Bonny, gas plants
- **Piping network** — gathering lines, manifolds, trunk lines (Trans-Niger, Nembe Creek, Trans-Forcados, ELPS, OB3, AKK, WAGP) animated like a railway, **1960–2026 timeline**
- **Nigeria → Europe** — Bonny LNG to Sines/Spain/Montoir/Zeebrugge; crude tankers (48% of 2024 crude exports to Europe, ~622 kb/d, EIA); Trans-Saharan & Nigeria–Morocco pipelines clearly marked proposed/pre-FID, not operating
- **Tankers** — NLNG/BGT fleet with IMO numbers, capacities; crude classes and terminal limits
- **Companies** — NNPC, Renaissance, Seplat, Oando, Shell/SNEPCo, ExxonMobil, Chevron, TotalEnergies, Eni, NLNG, Dangote; 2024–25 divestments
- **Transparency gap** — NEITI losses, 13% derivation, PIA host-community trusts; sourced, definitions never merged

## The gap
Nigeria has **5,044 well strings** (NUPRC, end-2024: 2,344 producing, 2,700 shut-in) but only **15 wellheads exist in open data**. The register is paid/confidential. No invented wells — coverage stated honestly.

## Flares (reproducible)
| Year | Flared | Active sites |
|---|---|---|
| 2012 | 9.275 bcm | 237 |
| 2023 | 5.100 bcm | 332 |
| 2025 | 6.601 bcm | 259 |

Gbarain, Bayelsa: two flares within 5 km of Gbaran/Ubie flared 0.046 bcm in 2025 (~21 MW at 40% efficiency) vs ~3 MW in 2021. Obunagha needs ~0.23 MW. Size on the worst year.

**Assumptions:** all flared gas captured, 40% engine efficiency, 1.2 MWh/home/year. "Homes it could power" is potential, not delivery. Corridors/ship positions schematic, not surveyed rights-of-way or live AIS. HOMER screening not yet HOMER-validated.

## Run
```bash
python analyse.py data/nigeria_flare_sites_2012_2025.csv
```

## Sources
World Bank GFMR (VIIRS Nightfire), NUPRC, NEITI, EIA, NOSDRA, Global Energy Monitor, OpenStreetMap. Raw 45 MB World Bank file not redistributed.

## Author
**Dauemi Roy Burutolu** — Energy data scientist / Energy FDE direction (utilities, oil & gas, BESS operators). ECE Paris MSc Sustainable Energy Futures · University of Hull MSc Renewable Energy & Low-Carbon Solutions · Niger Delta University BEng Mechanical. Seeking 6-month end-of-studies internship from **April 2027** in Europe: BESS, forecasting, methane MRV.
