# Observational Biogeochemistry Data Catalogue

> Raw data files are **not** included in this repository. Download each source from the citation/DOI listed in its entry, and cite it according to its own terms.


In-situ (non-satellite, non-model) biogeochemical data assembled for
validating the MITgcm-ABS-Darwin69k v1 coupled physics-biogeochemistry
model of the Amundsen-Bellingshausen Seas (ABS). Every source below was
individually identified, downloaded, and column-verified against its
actual header (not just prose descriptions) — see each subfolder's own
`README.md` for full citation, access, and caveat detail.

**Coverage window:** most sources post-date 2010; the model's own 1992
initialization year is only reasonably covered by GLODAPv3 and the 1992
STERNA expedition context noted in Category 1.

## Directory structure

```
Observation/
├── 01_carbonate_system_oxygen/   DIC, ALK, pH, pCO2, O2
├── 02_macronutrients/            NO3, NO2, NH4, PO4, SiO2
├── 03_iron/                      dFe, pFe, dMn, and related trace metals
└── 04_organic_matter_particulates/  DOC, DON, DOP, POC
```

Each source subfolder contains:
- The raw data file(s) as downloaded
- `README.md` — citation, access method, verified column list, coverage, caveats
- `map.png` — station/sample locations over the ABS domain (where the
  source has usable lat/lon; a few do not — see caveats)
- `data_summary.txt` — auto-generated: row/column counts, spatial extent,
  temporal extent, depth range, and min/max/mean for every numeric variable

`map.png` and `data_summary.txt` are produced by the `plot_0N_*.m` MATLAB
scripts (one per category) — re-run the relevant script any time the
underlying data changes.

---

## 01_carbonate_system_oxygen/

| Folder | Tracers verified present | Rows | Coverage | Status |
|---|---|---|---|---|
| `ASPIRE_carbon_budget_Yager2016` | DIC only — **no ALK** despite the name | 86 | Central ASP, Dec 2010–Jan 2011 | ✅ Verified |
| `ASPIRE_underway_pCO2_DO_Mu2014` | pCO2 (`pCO2_w`), O2 (`DO`) | 6209 | ASP + ice edge, underway/surface only | ✅ Verified |
| `GLODAPv3` | DIC, ALK, pH (2 forms), O2, NO3, NO2, PO4, SiO2, DOC, DON, Chl a | 16,316 (ABS subset) | 78–60°S, 150–60°W, full depth | ✅ Verified — richest source in this category |
| `Palmer_LTER` | DIC (×2), ALK (×2), O2 (×4 forms) — **no pH** | 20,084 | WAP/Bellingshausen edge, 1991–2025 | ✅ Verified |
| `SOCCOM_GO-BGC` | O2, pH, NO3 (sensor) | 0 | — | ✅ Verified real null — zero BGC-Argo floats have ever profiled this specific ABS box |

## 02_macronutrients/

| Folder | Tracers verified present | Rows | Coverage | Status |
|---|---|---|---|---|
| `ASPIRE_nutrient_profiles` | Only combined **DIN** (NO3+NO2+NH4 summed) + PO4 + SiO2 — **not individually split** | 86 | Central ASP, Dec 2010–Jan 2011 | ✅ Verified |
| `CHINARE38_nutrient_study` | NO3, NO2, NH4, PO4, SiO2 — **all 5 individually** | 340 | ASP + adjacent open ocean, full water column | ✅ Verified — best full-split source alongside Palmer LTER |
| `Palmer_LTER` | NO3, NO2, NH4, PO4, SiO2 — all 5 individually | 20,084 | WAP/Bellingshausen edge, 1991–2025 | ✅ Verified |
| `SOCCOM_GO-BGC` | NO3 only (floats carry no other macronutrient sensor) | 0 | — | ✅ Verified real null |

## 03_iron/

| Folder | Tracers verified present | Rows | Coverage | Status |
|---|---|---|---|---|
| `Sherrell2015_traceMetals` | dFe only (72 of 168 rows populated; range 0.068–0.443 nmol/kg, matches paper) | 168 | ASP, Dec 2010–Jan 2011 | ⚠️ **Not the full dataset** — see caveat below |
| `Chinni2026_ARTEMIS_ASPIRE` | dFe, pFe (labile + total), δ56Fe, plus bonus Fmet/FGMW/δ18O | 72 (24 ASPIRE 2011 + 48 ARTEMIS 2022) | Dotson Ice Shelf inflow/outflow | ✅ Fully verified against source spreadsheet |
| `Gerringa2012_Alderkamp2012` | dFe confirmed in Table 3 only (`Fe diss`); Tables 2,4,5,6 have no Fe | 5 separate tables | Pine Island Bay/Polynya, Jan–Feb 2009 | ✅ Verified — **no lat/lon in any of the 5 tables** (categorical `Area` label only) |

**Caveat on `Sherrell2015_traceMetals`:** the original catalogue intended
this row to be the full Fe/Mn/Ni/Cu/Zn suite from Sherrell et al. 2015
(Elementa, doi:10.12952/journal.elementa.000071). The BCO-DMO dataset ID
first identified for this (615868) does not exist. What's archived here
instead (BCO-DMO 765081) is a model-input compilation that happens to
include a dFe column but not the other four metals. The full dataset's
correct BCO-DMO ID was not located despite genuine effort — see that
folder's README for next steps (manual BCO-DMO search).

**Also not resolved for this category** (no folder exists for these —
searched extensively, genuine dead ends):
- **Planquette et al. 2013** (particulate Fe) — no BCO-DMO/PANGAEA/BODC
  record found. 
- **van Manen et al. 2022** (Dotson dFe/dMn) — no PANGAEA record found;
  may be archived in a Korean Polar Data repository. 
- **GEOTRACES GP17-ANT** (dFe/dMn/Al, Resing & Sedwick, Nov 2023–Jan 2024) —
  confirmed proposed/collected but not yet found publicly released
  (likely still within GEOTRACES' post-cruise embargo); related
  ligand/humic-substance products from other PI teams on the same cruise
  *are* already public.
- **GEOTRACES GP17-OCE** (dFe/dMn, Sedwick & Sohst) — confirmed released
  January 2025 via NSF's repository, but the exact BCO-DMO dataset ID was
  not located via search. A direct BCO-DMO site search for "GP17-OCE
  dissolved iron manganese Sedwick" should find it manually.

## 04_organic_matter_particulates/

| Folder | Tracers verified present | Rows | Coverage | Status |
|---|---|---|---|---|
| `ASPIRE_carbon_budget_Yager2016` | DOC, POC — **no sediment-trap flux column** despite the paper reporting it | 86 | Central ASP, Dec 2010–Jan 2011 | ✅ Verified |
| `Palmer_LTER` | DOC, POC + one ambiguous column (`N`, almost certainly PON by position, not yet 100% confirmed) | 20,084 | WAP/Bellingshausen edge, 1991–2025 | ✅ Mostly verified |

---

## Consolidated known gaps (read before using this catalogue for validation)

1. **No verified ALK source in the ASP itself.** ASPIRE's file has none;
   GLODAPv3 has ALK but is open-ocean/deep-focused with sparse shelf
   coverage; Palmer LTER has ALK but only near the Bellingshausen edge,
   not the ASP.
2. **No individually-split NO3/NO2/NH4 in the ASP from ASPIRE** — use
   CHINARE for that instead.
3. **No NH4 in GLODAPv3** — not measured in that product at all.
4. **No full Fe/Mn/Ni/Cu/Zn suite anywhere in this catalogue** — the two
   candidate sources (Sherrell 2015, van Manen 2022) were either
   misidentified or unlocatable; only single-metal (dFe-only, or
   dFe+dMn in Chinni 2026) coverage is confirmed.
5. **No POC/PON/PIC in GLODAPv3** — it's a dissolved-phase-only product.
6. **Bellingshausen Sea is thin everywhere** — only Palmer LTER's western
   grid edge and the historical 1992 STERNA expedition (referenced in
   context, not separately catalogued here) touch it directly.

## Reproducing this catalogue

Each source's `README.md` documents its exact citation, DOI, and access
method (direct download, EDI portal, PANGAEA text export, etc.). 
