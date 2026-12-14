"""Match point observations (bottle samples) to monthly-mean model output.

Each observation is paired with the model in the same calendar month, at the
nearest ocean grid cell, with the model profile linearly interpolated to the
observation depth.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import xarray as xr
from scipy.spatial import cKDTree


def _ocean_cell_tree(lat: np.ndarray, lon: np.ndarray, mask: np.ndarray):
    """KD-tree over ocean cells, using 3-D unit vectors so distances respect the sphere."""
    la, lo = np.deg2rad(lat[mask]), np.deg2rad(lon[mask])
    xyz = np.column_stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)])
    jj, ii = np.nonzero(mask)
    return cKDTree(xyz), jj, ii


def _to_xyz(lat, lon):
    la, lo = np.deg2rad(lat), np.deg2rad(lon)
    return np.column_stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)])


def match_observations(
    obs: pd.DataFrame,
    model: xr.Dataset,
    variables: list[str],
    max_distance_km: float = 10.0,
) -> pd.DataFrame:
    """Return one row per observation with matched model values.

    Parameters
    ----------
    obs : DataFrame with columns ``time``, ``lat``, ``lon``, ``depth`` and one
        column per variable in ``variables``.
    model : Dataset with dims ``(time, depth, y, x)``, 2-D coords ``lat``/``lon``
        on ``(y, x)``, and data variables named as in ``variables``.
        Land/ice cells must be NaN.
    variables : tracer names present in both ``obs`` and ``model``.
    max_distance_km : drop observations farther than this from any ocean cell.
    """
    obs = obs.copy()
    obs["time"] = pd.to_datetime(obs["time"])
    model_months = pd.to_datetime(model["time"].values).to_period("M")

    first = model[variables[0]].isel(time=0, depth=0).values
    tree, jj, ii = _ocean_cell_tree(model["lat"].values, model["lon"].values, np.isfinite(first))
    dist, k = tree.query(_to_xyz(obs["lat"].values, obs["lon"].values))
    obs["dist_km"] = dist * 6371.0
    obs["j"], obs["i"] = jj[k], ii[k]

    month_index = {m: t for t, m in enumerate(model_months)}
    obs["t"] = obs["time"].dt.to_period("M").map(month_index)
    obs = obs[obs["t"].notna() & (obs["dist_km"] <= max_distance_km)].copy()
    obs["t"] = obs["t"].astype(int)

    z = model["depth"].values
    for v in variables:
        arr = model[v].values  # (time, depth, y, x)
        out = np.full(len(obs), np.nan)
        for n, (t, j, i, d) in enumerate(obs[["t", "j", "i", "depth"]].itertuples(index=False)):
            prof = arr[t, :, j, i]
            ok = np.isfinite(prof)
            if ok.sum() >= 2 and z[ok][0] <= d <= z[ok][-1]:
                out[n] = np.interp(d, z[ok], prof[ok])
        obs[f"model_{v}"] = out
    return obs.reset_index(drop=True)
