# Model–observation validation: methods and source audit

This document describes how the ABS-Darwin v1 simulation is compared with in-situ observations. The implementation is [`matlab/validation/ABS_Darwin_model_obs_validation.m`](../matlab/validation/ABS_Darwin_model_obs_validation.m).

---

## 1. What is compared

| | Definition |
|---|---|
| **Model value** | At each matched water column, the mean of all accepted monthly averaging windows whose midpoint falls in January–March of 1992–1996, interpolated to the observation depth |
| **Observation** | Every valid observation sampled in January–March, from any year (configurable with `CFG.OBS_YEARS`) |
| **Bias** | Model − observation, in model units |

Ship-based sampling in the ABS is concentrated in austral summer and spread across several decades. Comparing a model summer climatology with summer observations avoids the false precision of matching individual dates, and keeps the comparison seasonally consistent. Sparse cruise sampling is **not** treated as a seasonal validation.

## 2. Model output handling

- Diagnostics are MITgcm MDS files (big-endian), grouped as `state_3d_set1` (T, S, velocities), `tracers_3d_a` (TRAC01–30) and `tracers_3d_b` (TRAC31).
- Each `.meta` file is parsed for its dimensions, precision, `fldList`, `nrecords` and `timeInterval`. **Averaging windows are taken from `timeInterval`, never from the file name.**
- Windows shorter than `CFG.MIN_WINDOW_DAYS` (20 days by default) are excluded and listed. The first output window of the run, for example, is only 13.5 hours long.
- Only the water columns needed for matched stations are read, using a strided read of one column per field per window. Full 3-D fields are never loaded.
- The tracer order is read from `data.ptracers`; the verified default order is used if parsing fails. `ChlTot` is the sum of Chl01–Chl05. `Phyto` is the sum of the phytoplankton carbon tracers set in `CFG.PHYTO_TRACERS`.

## 3. Spatial and vertical matching

1. **Station → column.** Each station goes to the nearest *open-ocean* wet column (surface cell wet) within `CFG.MAX_DIST_KM` (10 km by default). Ice-shelf cavity columns are never candidates.
2. **Land and ice crossing check.** Points sampled along the station-to-column path must not pass from wet to dry. This rejects matches across a peninsula or an ice-shelf front.
3. **Depth.** Values are interpolated linearly between effective wet-cell centres, accounting for partial cells:
   - above the top-cell centre, the top-cell value is used (`CFG.SURFACE_POLICY`);
   - below the bottom-cell centre but above the seafloor, the bottom-cell value is used (`CFG.BOTTOM_POLICY`);
   - below the model seafloor, the observation is excluded, with no extrapolation.

## 4. Quality control and units

- **GLODAPv3:** WOCE flags 2 and 6 are accepted, and the secondary-QC flag must equal 1 where a `<var>qc` column exists. Missing values are −9999.
- **Units** are taken, in priority order, from a user override, the documented source unit, the header text, the EML metadata, and finally the source's standard unit. Standard-unit cases are flagged in Figure 2.
- **Per-mass to per-volume conversion** (µmol kg⁻¹ → mmol m⁻³) uses the model's Boussinesq reference density (`rhoConst`, read from the model's `data` file). Mass units (µg L⁻¹ of C or N) are converted with atomic masses. Oxygen in mL L⁻¹ is converted with 44.6596.
- **Combined quantities are never mapped onto single tracers.** The ASPIRE DIN column (NO₃ + NO₂ + NH₄) is compared only with the derived model DIN, never with NO₃.

## 5. Exclusion ledger

Every mapping (variable × source) reports how many observations were removed at each step, in pipeline order: missing value, QC rejection, unconfirmed units, no valid time, outside summer months, outside observation years, no position or depth, outside the domain, no wet column within range, land or ice crossing, too few summer windows, below the model bottom, and so on. The ledger is printed by Section 3, so nothing is dropped silently.

## 6. Source audit summary

| Source | File | Variables used | Notes |
|---|---|---|---|
| GLODAPv3 | `GLODAPv3_ABS_subset.csv` | θ, S, DIC, ALK, O₂, NO₃, NO₂, PO₄, SiO₂, DOC, Chl *a* | Backbone source, 1992–2018, full water column; no NH₄ |
| ASPIRE (BCO-DMO 1001499) | `1001499_v1_aspire_upper_water_column_inventories.csv` | DIC, DIN, PO₄, SiO₂, POC, PON, DOC, DON, Chl *a* | Dec 2010 – Jan 2011, upper 100 m; no ALK; DIN is combined N |
| ASPIRE underway | `ASPIRE_underway_pCO2_DO_Mu2014/` | O₂ (5 m intake) | Surface only; pCO₂ is available for a future carbonate validation |
| Palmer LTER | `AntarcticaLTERcompiledData_Station_forEDI_Jan2026.csv` | nutrients, DIC, ALK, O₂, DOC, POC, PON, Chl *a* | 1991–2025; mostly east of the model domain; units from EML |
| ASPIRE dFe (BCO-DMO 765081) | `combined.csv` | dFe, Chl *a*, total DIN | Partial stand-in for Sherrell et al. (2015); nmol kg⁻¹ |
| Chinni et al. (2026) | `Geochemical_data.xlsx` | dFe (particulate Fe not mapped to POFe) | Dotson Ice Shelf, 2011 and 2022 |
| CHINARE-38 | `CHINARE38_ASP_nutrients.csv` | NO₃, NO₂, NH₄, PO₄, SiO₂ | Full depth, but **no sampling dates**, so excluded from the seasonal comparison |
| Gerringa / Alderkamp (2012) | PANGAEA tables | dFe, Chl *a* | No coordinates, so cannot be matched |
| SOCCOM / GO-BGC | `soccom_gobgc_ABS_nitrate.csv` | — | Zero float profiles inside the domain |
| GLODAPv2 mapped climatologies | gridded NetCDF | — | Gridded product, not observations; not used |

## 7. Figure guide

| Figure | Section | Content |
|---|---|---|
| 0 | `FIGURE 0` | Full observation inventory (all years and months), by category, on model bathymetry |
| 1 | `FIGURE 1` | JFM observations used, by source, with counts by year and depth |
| 2 | `FIGURE 2` | Observed vs. model scatter for six tracers, with N, bias, RMSE and r; selectable depth range |
| 3 | `FIGURE 3` | Station-averaged bias maps in a selectable depth band |
| 4 | `FIGURE 4` | Bias-vs-depth box plots on a logarithmic depth axis |
| 5 | `FIGURE 5` | Relative bias summary across all tracers |

Each figure section starts with `SAVE_FIG = false` (preview only) and `DPI = 1200`, and holds its own detailed plot configuration.

## 8. Known limitations

- Observations span 1992–2017, while the model climatology covers 1992–1996. Long-term change, particularly the anthropogenic DIC increase, is not removed by default (see `CFG.DIC_TREND_PER_YR`).
- Winter biogeochemistry cannot yet be validated: no moorings or floats with BGC sensors exist inside the domain.
- The v1 output contains no pCO₂, air–sea CO₂ flux or primary-production diagnostics. These are planned for the next run.
- DOP, DOFe, PIC, biogenic silica, phytoplankton carbon and per-group chlorophyll have no observational counterpart in the catalogue.
