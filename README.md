# ABS-Darwin: A 3-km Ocean–Ice–Biogeochemistry Model of the Amundsen & Bellingshausen Seas

**Simulating how warm ocean water, melting ice shelves and sea ice control iron, plankton blooms and carbon uptake on the West Antarctic shelf — and validating the model against ~1,600 shipboard measurements.**

![Model domain: summer temperature at 500 m and ice-shelf basal melt](figures/fig1_domain.png)

<p align="center"><em>Summer (1992–96) temperature at 500 m and ice-shelf melt rate. Warm deep water follows seafloor troughs toward the ice shelves.</em></p>

---

## At a glance

| | |
|---|---|
| **Region** | Amundsen & Bellingshausen Seas, West Antarctica — the fastest-melting ice shelves on Earth |
| **Model** | MITgcm + Darwin biogeochemistry, with sea ice and ice-shelf cavities |
| **Grid** | 416 × 896 cells, 2.2–3.8 km horizontal resolution, 70 vertical levels |
| **Forcing** | ERA5 hourly atmosphere; ECCO-Darwin initial and boundary conditions (4 open boundaries) |
| **Period** | January 1992 – August 1996 (monthly output) |
| **Compute** | Run on Dartmouth's *Discovery* HPC cluster (MPI, domain decomposition) |
| **Validation data** | 9 in-situ sources, 4 tracer families, ~1,600 matched bottle samples |
| **Status** | Active research (Dartmouth / Nakayama Lab). Presented at AGU 2026. |

## Why this matters

The Amundsen Sea Polynya is one of the most productive patches of ocean in Antarctica, and the Amundsen–Bellingshausen region is the epicentre of Antarctic ice-shelf melt. Meltwater changes mixing, light and nutrient supply — and therefore how much CO₂ the ocean pulls from the atmosphere. Those carbon fluxes are still highly uncertain. This project builds a high-resolution regional model to answer three questions:

1. Can the model reproduce observed shelf water masses, nutrients and carbon?
2. How do sea ice, mixing and melt set surface iron, the bloom and carbon drawdown each season?
3. Where on the shelf is summer carbon drawdown strongest?

## What I built

- **Coupled the Darwin biogeochemistry package** (33 tracers: carbon, iron, oxygen, nutrients, phytoplankton, chlorophyll) into an existing high-resolution physical ocean–ice model.
- **Assembled and verified an observational database** from 9 public sources (ship cruises, long-term stations, autonomous floats) — every file column-checked against its header. See [`data/`](data/README.md).
- **Built a model–observation matching pipeline** that pairs each bottle sample with the model at the same month, location and depth, then scores skill per tracer. See [`docs/methods.md`](docs/methods.md) and the reference Python code in [`src/`](src/abs_validation).
- **Tuned the parallel setup** (MPI tiling and node allocation) to cut simulation runtime on the HPC cluster.

## Highlights

**The model reproduces the large-scale chemistry of the shelf.** Nutrients, carbon and oxygen correlate with observations at **r = 0.92–0.98** across ~1,600 matched samples.

![Model vs observations for nutrients, carbon and oxygen](figures/fig5_validation.png)

**Seasonal cycle:** surface iron is rebuilt each winter as mixing deepens, then drawn down by the summer bloom — iron tracks the mixed layer more than ice-shelf melt.

<details>
<summary>More figures</summary>

**Physical validation against 1990s cruises** (station map, temperature–salinity, on-shelf temperature profiles):

![Physical validation](figures/fig4_physics.png)

**Monthly time series** in the Amundsen Sea and Pine Island polynyas:

![Seasonal cycle](figures/fig7_seasonal.png)

**Full AGU 2026 poster:** [`figures/agu2026_poster.jpg`](figures/agu2026_poster.jpg)
</details>

**Known biases (and what's next):** the shelf runs ~0.8 °C warm with a shallow thermocline, and subsurface iron is too high. Next steps: extend the run to the present, isolate the meltwater-iron contribution, and validate sea ice and basal melt against satellite products.

## Repository layout

```
abs-darwin-regional-model/
├── README.md               ← you are here
├── docs/methods.md         ← model setup and validation method
├── data/README.md          ← observational data catalogue (sources, coverage, gaps)
├── src/abs_validation/     ← reference Python: obs–model matching + skill metrics
├── examples/               ← runnable demo on synthetic data
├── tests/                  ← unit tests (pytest)
├── matlab/                 ← MATLAB plotting scripts used for the figures
└── figures/                ← poster panels and full poster
```

## Quick start (reference pipeline)

```bash
conda env create -f environment.yml
conda activate abs-validation
python examples/demo_synthetic.py      # runs matching + metrics on synthetic data
pytest -q                              # runs the tests
```

Model output and raw observations are **not** stored here. Observations are public — download links are in [`data/README.md`](data/README.md).

## Tools

MITgcm (Fortran) · Darwin biogeochemistry · MPI on HPC · Python (xarray, NumPy, pandas, SciPy, Matplotlib) · MATLAB · NetCDF

## Team & citation

**Ashfaq Ahmed**, Yoshihiro Nakayama, Shuntaro Hyogo — Thayer School of Engineering, Dartmouth College.

> Ahmed, A., Nakayama, Y., & Hyogo, S. (2026). *Development of ECCO-Darwin regional downscaled simulation for the Amundsen and Bellingshausen Seas, Antarctica.* AGU Fall Meeting 2026.

See [`CITATION.cff`](CITATION.cff). Observational datasets must be cited per their own terms (listed in [`data/README.md`](data/README.md)).

## Contact

[Website](https://www.ahmedashfaq.com) · [LinkedIn](https://www.linkedin.com/in/ashfaqahmed40/) · [Google Scholar](https://scholar.google.com/citations?user=iiSUYgsAAAAJ&hl=en)

## License

Code: [MIT](LICENSE). Figures: © the authors, shared under CC BY 4.0.
