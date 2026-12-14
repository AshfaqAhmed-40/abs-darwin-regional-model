"""Run the matching pipeline end-to-end on synthetic data (no downloads needed)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd
import xarray as xr
from abs_validation import match_observations, skill_table

rng = np.random.default_rng(0)
lat1d, lon1d = np.linspace(-75, -66, 60), np.linspace(-130, -70, 120)
lon2d, lat2d = np.meshgrid(lon1d, lat1d)
depth = np.array([5, 25, 50, 100, 200, 400, 600, 800, 1000.0])
time = pd.date_range("1992-01-01", periods=24, freq="MS") + pd.Timedelta(days=14)

# Synthetic nitrate: increases with depth, weak seasonal cycle
season = 3 * np.cos(2 * np.pi * (time.month.values - 1) / 12)
no3 = (20 + 12 * (1 - np.exp(-depth / 300)))[None, :, None, None] + season[:, None, None, None] \
      + 0.02 * (lat2d + 70)[None, None]
no3 = np.broadcast_to(no3, (len(time), len(depth), *lat2d.shape)).copy()
no3[:, :, :5, :] = np.nan  # pretend the southern rows are ice shelf/land

model = xr.Dataset(
    {"NO3": (("time", "depth", "y", "x"), no3)},
    coords={"time": time, "depth": depth, "lat": (("y", "x"), lat2d), "lon": (("y", "x"), lon2d)},
)

n = 400
obs = pd.DataFrame({
    "time": rng.choice(time, n) + pd.to_timedelta(rng.integers(-10, 10, n), "D"),
    "lat": rng.uniform(-73, -67, n),
    "lon": rng.uniform(-128, -72, n),
    "depth": rng.uniform(5, 1000, n),
})
# Make "observations" = model truth + 1 mmol/m3 measurement noise
truth = match_observations(obs.assign(NO3=0.0), model, ["NO3"]).dropna(subset=["model_NO3"])
obs = truth[["time", "lat", "lon", "depth"]].assign(
    NO3=truth["model_NO3"].values + rng.normal(0, 1.0, len(truth)))

matched = match_observations(obs, model, ["NO3"])
print(f"Matched {len(matched)} of {len(obs)} observations")
print(skill_table(matched, ["NO3"], depth_bins=[0, 100, 500, 1000]).round(3).to_string(index=False))
