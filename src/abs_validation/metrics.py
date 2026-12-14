"""Skill metrics for model–observation comparison."""
from __future__ import annotations

import numpy as np
import pandas as pd


def skill(obs: np.ndarray, mod: np.ndarray) -> dict:
    """Bias (model − obs), RMSE, Pearson r and sample count, ignoring NaNs."""
    obs, mod = np.asarray(obs, float), np.asarray(mod, float)
    ok = np.isfinite(obs) & np.isfinite(mod)
    o, m = obs[ok], mod[ok]
    n = int(ok.sum())
    if n < 2:
        return {"bias": np.nan, "rmse": np.nan, "r": np.nan, "n": n}
    return {
        "bias": float(np.mean(m - o)),
        "rmse": float(np.sqrt(np.mean((m - o) ** 2))),
        "r": float(np.corrcoef(o, m)[0, 1]),
        "n": n,
    }


def skill_table(matched: pd.DataFrame, variables: list[str], depth_bins=None) -> pd.DataFrame:
    """Skill per variable, optionally split into depth bins (metres)."""
    rows = []
    groups = [("all", matched)]
    if depth_bins is not None:
        cut = pd.cut(matched["depth"], depth_bins)
        groups += [(str(k), g) for k, g in matched.groupby(cut, observed=True)]
    for label, g in groups:
        for v in variables:
            rows.append({"variable": v, "depth_bin": label, **skill(g[v], g[f"model_{v}"])})
    return pd.DataFrame(rows)
