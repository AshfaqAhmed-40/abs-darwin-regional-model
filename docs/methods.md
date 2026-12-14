# Methods

## 1. Model configuration

| Component | Setting |
|---|---|
| Ocean model | MITgcm (checkpoint 69k) |
| Biogeochemistry | Darwin package, 33 tracers (DIC, alkalinity, O₂, NO₃, PO₄, SiO₂, Fe, organic matter, phytoplankton, Chl) |
| Ice | Dynamic–thermodynamic sea ice; ice-shelf cavities with basal melt |
| Horizontal grid | 416 × 896, 2.2–3.8 km (finest near the coast) |
| Vertical grid | 70 levels, 10 m near the surface |
| Atmosphere | ERA5, hourly |
| Initial/boundary conditions | ECCO-Darwin; 4 open boundaries |
| Simulation | Jan 1992 – Aug 1996, monthly-mean output |
| HPC | Dartmouth *Discovery* cluster; MPI domain decomposition, tiling tuned for runtime |

![Grid resolution and vertical levels](../figures/fig1_domain.png)

## 2. Observational database

Nine public in-situ sources covering four tracer families (carbonate system & oxygen, macronutrients, iron, organic matter). Each source was downloaded, column-verified against its file header, mapped, and summarised. Gaps (e.g. no alkalinity inside the Amundsen Sea Polynya, no full trace-metal suite) are documented explicitly. Full catalogue: [`../data/README.md`](../data/README.md).

## 3. Model–observation matching

Each observation is paired with the model **in the same month** to avoid comparing different seasons:

1. **Filter** observations to the model domain and simulation period (GLODAPv3 cruises from 1992 and 1994 are the main overlap).
2. **Time match:** select the model monthly mean for the observation's calendar month and year.
3. **Space match:** take the nearest ocean grid cell to the observation's latitude/longitude (land and ice-shelf cells excluded).
4. **Depth match:** interpolate the model profile linearly to the observation depth.
5. **Score** each tracer with bias, RMSE and Pearson correlation *r*, overall and by depth.

Result: ~1,600 matched bottle samples; nutrients, carbon and oxygen reach **r = 0.92–0.98**.

A reference Python implementation of steps 2–5 is in [`../src/abs_validation`](../src/abs_validation).

## 4. Process diagnostics

- Summer (DJF) maps of temperature at 500 m and basal melt
- Along-trough sections (e.g. Dotson trough) of temperature and dissolved iron
- Monthly top-50 m time series of sea ice, mixed-layer depth, melt, iron, chlorophyll, DIC and nitrate in the Amundsen Sea and Pine Island polynyas
- Summer carbon drawdown (ΔDIC, summer minus Sep–Oct)
