<div align="center">

# ABS-Darwin

### A 3-km Ocean–Ice–Biogeochemistry Model of the Amundsen & Bellingshausen Seas

*Regional MITgcm-Darwin configuration, observational data catalogue, and model–observation validation framework*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![MITgcm](https://img.shields.io/badge/MITgcm-Darwin-0b5394)
![MATLAB](https://img.shields.io/badge/MATLAB-R2021a%2B-e16737)
![Python](https://img.shields.io/badge/Python-3.x-3776ab)
![Status](https://img.shields.io/badge/status-v1%20validation-success)

<img src="figures/model_obs_validation/ABSv1_JFM_fig0_obs_inventory.png" width="100%" alt="All in-situ observations in the ABS-Darwin domain on model bathymetry">

<sub><b>Observation inventory.</b> Every in-situ biogeochemical observation in the catalogue inside the model domain, grouped by category, on the model bathymetry (grey: land, blue: ice shelves).</sub>

</div>

---

> [!NOTE]
> **Preliminary results.** The validation figures and statistics in this repository are preliminary. They come from the first multi-year ABS-Darwin simulation (v1, 1992–1996) and will change as the model develops.
>
> **Model credit.** The ABS-Darwin regional model, including its physical configuration, Darwin biogeochemical coupling and simulations, is developed in the **Nakayama Lab** at Dartmouth College, led by **Prof. Yoshihiro Nakayama**. This repository documents that model and the observational catalogue and validation work built on it.

## Contents

- [Overview](#overview)
- [Model configuration](#model-configuration)
- [Observational data catalogue](#observational-data-catalogue)
- [Validation framework](#validation-framework)
- [Results: summer (JFM) validation of ABS-Darwin v1](#results-summer-jfm-validation-of-abs-darwin-v1)
- [Repository structure](#repository-structure)
- [Getting started](#getting-started)
- [Roadmap](#roadmap)
- [Citation](#citation) · [Acknowledgements](#acknowledgements) · [License](#license)

---

## Overview

The Amundsen and Bellingshausen Seas (ABS) host some of the most productive coastal polynyas around Antarctica. They are also where warm Circumpolar Deep Water reaches the fastest-melting ice shelves on the continent. **ABS-Darwin** couples a high-resolution regional MITgcm ocean–sea-ice–ice-shelf configuration with the Darwin ecosystem model. Its purpose is to study how ocean circulation, glacial melt and iron supply shape phytoplankton blooms and carbon cycling in this region.

This repository contains:

1. **A curated observational catalogue.** In-situ carbonate-system, nutrient, iron and organic-matter data for the ABS, each source verified against its real file header.
2. **A validation pipeline.** Model output is matched to observations column by column and depth by depth, with full QC, unit and exclusion bookkeeping.
3. **Validation figures and statistics** for the first multi-year simulation (v1, 1992–1996).

---

## Model configuration

| Component | Setting |
|---|---|
| Ocean model | MITgcm with the Darwin biogeochemistry package |
| Domain | Amundsen & Bellingshausen Seas, including ice-shelf cavities |
| Grid | 416 × 896 horizontal (~3 km), 70 vertical levels, curvilinear |
| Biogeochemistry | 31 Darwin tracers: carbonate system, O₂, N, P, Si and Fe cycles, dissolved and particulate organic pools, 5 phytoplankton and 2 zooplankton functional types with per-type chlorophyll |
| Initial & boundary conditions | ECCO-Darwin |
| Simulation analysed here | v1, January 1992 – August 1996, monthly time-averaged diagnostics |
| Compute | NASA Advanced Supercomputing (NAS) |

---

## Observational data catalogue

The catalogue is organised into four categories that mirror the model's tracer groups. Each source folder holds the data, a README with citation and caveats, and an auto-generated `data_summary.txt`.

| Category | Main sources | Key variables | Years |
|---|---|---|---|
| Carbonate system & oxygen | GLODAPv3 (ABS subset), ASPIRE (BCO-DMO 1001499), ASPIRE underway, Palmer LTER | DIC, ALK, O₂, T, S | 1992–2025 |
| Macronutrients | GLODAPv3, Palmer LTER, ASPIRE, CHINARE-38 | NO₃, NO₂, NH₄, PO₄, SiO₂ | 1992–2025 |
| Iron | Chinni et al. (2026), ASPIRE dFe (BCO-DMO 765081), Gerringa/Alderkamp (2012) | dFe, particulate Fe | 2009–2022 |
| Organic matter & particulates | GLODAPv3, ASPIRE, Palmer LTER | DOC, DON, POC, PON, Chl *a* | 1992–2018 |

GLODAPv3 is the backbone: about 16,000 bottle samples across the full water column, from 1992 to 2018. Known gaps include no in-situ DOP, DOFe, PIC or biogenic-silica observations, no direct phytoplankton-carbon measurements, and no BGC-Argo floats inside the domain. See [`docs/model_obs_validation.md`](docs/model_obs_validation.md) for the full source-by-source audit.

---

## Validation framework

Validation is implemented in [`matlab/validation/ABS_Darwin_model_obs_validation.m`](matlab/validation/ABS_Darwin_model_obs_validation.m). This is a standalone, section-based script; every figure section can be run independently once configured.

```mermaid
flowchart LR
    A[Observation files<br/>CSV · XLSX · EML] --> B[Header-driven loading<br/>QC flags · units · density]
    C[MITgcm MDS output<br/>.meta / .data] --> D[Averaging-window parsing<br/>from timeInterval]
    B --> E[Station → nearest open-ocean<br/>wet column ≤ 10 km]
    D --> F[JFM 1992–1996<br/>summer-mean profiles]
    E --> G[Depth interpolation<br/>no below-bottom extrapolation]
    F --> G
    G --> H[Matched pairs +<br/>exclusion ledger]
    H --> I[Figures & skill<br/>statistics]
```

**Design principles**

- **Summer climatology comparison.** Ship observations in the ABS are almost all from austral summer and span several decades. The model is therefore sampled as its January–March mean over 1992–1996, and compared with January–March observations from all years.
- **Averaging windows read from metadata, not file names.** Each diagnostic file's `.meta` is parsed for its true `timeInterval`. Windows shorter than 20 days are excluded and reported; the first January 1992 window, for example, spans only 13.5 hours.
- **Physically defensible matching.** Each station is matched to the nearest open-ocean wet column within 10 km. Ice-shelf cavity columns are never candidates, and a path check rejects matches that cross land or ice shelf. Values are interpolated in depth between effective cell centres, with explicit handling of the surface and bottom cells.
- **Transparent units and QC.** GLODAP WOCE flags 2 and 6 are accepted, along with secondary-QC flag 1. Per-mass units are converted with the model's Boussinesq reference density. Where a source documents no unit, its standard unit is used and flagged in the figures.
- **Nothing silently dropped.** An exclusion ledger counts every observation removed, by reason: QC, date, domain, distance, depth, units and so on.
- **Read-only.** Model output and observation files are never modified. Only the water columns that are actually needed are read from the diagnostics.

---

## Results: summer (JFM) validation of ABS-Darwin v1

> **Status: preliminary.** These are first-pass validation results for the v1 simulation and will change as configuration improvements are made.

### Observations used

<p align="center"><img src="figures/model_obs_validation/ABSv1_JFM_fig1_coverage.png" width="100%" alt="JFM observation coverage"></p>

<sub><b>Figure 1.</b> January–March observations inside the model domain, coloured by source, on model bathymetry. Right: counts by sampling year and depth bin.</sub>

### Observed vs. modelled

<p align="center"><img src="figures/model_obs_validation/ABSv1_JFM_fig2_scatter_6tracers.png" width="100%" alt="Observed vs modelled JFM scatter for six tracers"></p>

<sub><b>Figure 2.</b> JFM observations against the model's JFM-mean value at the same location and depth, coloured by sample depth. Black line: 1:1.</sub>

| Tracer | N | Stations | Bias (model − obs) | RMSE | r |
|---|---:|---:|---:|---:|---:|
| DIC | 1,368 | 94 | +10.4 mmol m⁻³ | 19.8 | 0.95 |
| NO₃ | 2,230 | 94 | −0.26 mmol m⁻³ | 1.37 | 0.94 |
| PO₄ | 2,267 | 97 | +0.004 mmol m⁻³ | 0.079 | 0.94 |
| SiO₂ | 2,264 | 97 | −1.84 mmol m⁻³ | 6.53 | 0.99 |
| ALK | 591 | 29 | +12.6 meq m⁻³ | 22.7 | 0.89 |
| O₂ | 3,269 | 154 | −1.94 mmol m⁻³ | 17.6 | 0.98 |


### Bias with depth

<p align="center"><img src="figures/model_obs_validation/ABSv1_JFM_fig4_biasbox_6tracers.png" width="100%" alt="Bias vs depth box plots"></p>

<sub><b>Figure 4.</b> Model − observation bias by depth bin (logarithmic depth axis). Box: interquartile range. Red line: median. Diamond: mean. Whiskers: 1.5 × IQR. Numbers: pairs per bin.</sub>

### All tracers at a glance

<p align="center"><img src="figures/model_obs_validation/ABSv1_JFM_fig5_bias_summary.png" width="75%" alt="Bias summary across all tracers"></p>

<sub><b>Figure 5.</b> Mean JFM bias for every tracer, as a percentage of the mean observed value. Labels give the matched sample size and the absolute bias. Tracers without observations are model-only.</sub>

### Key findings (preliminary)

- **Interior water masses are well reproduced.** All six core tracers have r ≥ 0.89 against roughly 600–3,300 matched samples each.
- **Upper-ocean nutrients are too low in summer.** NO₃ and PO₄ are biased low in the upper 100 m, with NO₃ median biases of about −2 to −4 mmol m⁻³ at 10–50 m. This suggests stronger summer drawdown than observed.
- **Deep carbon is too high.** DIC and alkalinity biases grow below about 1,000 m, reaching roughly +35 to +40 at 4–5 km depth. This is likely inherited from the ECCO-Darwin initial and boundary conditions.
- **Surface oxygen misses bloom supersaturation.** The model does not reproduce the highest surface O₂ values seen in the ASPIRE underway record.
- **Organic pools and chlorophyll are sparsely constrained.** With 16–120 matched samples, DOC, POC, PON and chlorophyll are biased low, and these results should be read as indicative only.

Observations span 1992–2017, and no anthropogenic DIC trend has been removed. A correction is available through `CFG.DIC_TREND_PER_YR`.

---

## Repository structure

```text
abs-darwin-regional-model/
├── data/                     observational data catalogue (per-source data, README, data_summary)
├── docs/                     documentation
│   └── model_obs_validation.md   validation methods, source audit, figure guide
├── examples/                 usage examples
├── figures/
│   └── model_obs_validation/     validation figures shown above
├── matlab/
│   └── validation/
│       └── ABS_Darwin_model_obs_validation.m   section-based validation script
├── src/abs_validation/       Python validation package
├── tests/                    tests
├── environment.yml           conda environment
├── CHANGELOG.md
├── CITATION.cff
└── LICENSE
```

---

## Getting started

### MATLAB validation script

1. Open `matlab/validation/ABS_Darwin_model_obs_validation.m` in MATLAB R2021a or later. No toolboxes are needed. [cmocean](https://github.com/chadagreene/cmocean) is optional and used for colormaps.
2. Edit **Section 1** (configuration) with your paths and settings. The key ones are:
   ```matlab
   CFG.OBS_ROOT  = '/path/to/Observation';
   CFG.MODEL_OUT = '/path/to/model/output';     % diags/, grid files
   CFG.SUMMER_MONTHS = [1 2 3];                 % JFM
   CFG.MODEL_YEARS   = [1992 1996];
   ```
3. Run each section with **Run Section** (Ctrl/Cmd + Enter), not "Evaluate Selection":
   - **Section 2:** catalogue audit. Prints every README and data summary, the resolved columns and units, and the support status for every variable.
   - **Section 3:** setup and all calculations. Figure sections also build the state themselves if it's missing or the configuration changed.
   - **Figures 0–5:** each runs alone. Figures are previewed by default; set `SAVE_FIG = true` in a section to export at 1200 dpi.

### Python environment

```bash
conda env create -f environment.yml
```

---

## Roadmap

- [ ] Shelf-to-slope sections with observations overlaid, for Pine Island Bay, the Dotson trough and the Bellingshausen shelf
- [ ] Per-layer skill statistics (0–100 m, 100–500 m, > 500 m)
- [ ] Surface pCO₂ and air–sea CO₂ flux validation (SOCAT, ASPIRE underway), which requires carbonate-system diagnostics in the next run
- [ ] Satellite chlorophyll comparison using a multi-sensor climatology
- [ ] Regression-based DIC/ALK correction of the initial and boundary conditions
- [ ] Sensitivity experiments: no biology, iron supply, sediment and meltwater iron sources

---

## Citation

If you use this repository, please cite it using the metadata in [`CITATION.cff`](CITATION.cff), or the **"Cite this repository"** button on GitHub. Please also cite the original data providers listed in each source folder's README.

## Acknowledgements

The ABS-Darwin model is developed in the Nakayama Lab, Thayer School of Engineering, Dartmouth College, under the leadership of **Prof. Yoshihiro Nakayama**, who leads the group's regional ocean–ice–biogeochemistry model development and supervises this work. The observational catalogue and validation pipeline in this repository are built on that model. Simulations were run on NASA Advanced Supercomputing (NAS) resources. We thank the GLODAP, BCO-DMO, Palmer LTER, ASPIRE, CHINARE and PANGAEA data providers, whose openly shared observations make this validation possible.

## License

Released under the [MIT License](LICENSE).

---

<div align="center">
<sub>Maintained by <a href="https://ahmedashfaq.com/">Ashfaq Ahmed</a> · Nakayama Lab, Dartmouth College · <a href="https://orcid.org/0009-0003-0561-0916">ORCID</a></sub>
</div>
