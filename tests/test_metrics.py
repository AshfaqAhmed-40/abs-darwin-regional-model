import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

import numpy as np
import pandas as pd
import xarray as xr
from abs_validation import match_observations, skill


def test_skill_perfect_and_bias():
    o = np.array([1.0, 2.0, 3.0, 4.0])
    s = skill(o, o + 0.5)
    assert np.isclose(s["bias"], 0.5) and np.isclose(s["rmse"], 0.5) and np.isclose(s["r"], 1.0)
    assert s["n"] == 4


def test_skill_ignores_nans():
    s = skill([1, np.nan, 3, 4], [1, 2, np.nan, 4])
    assert s["n"] == 2


def test_match_interpolates_depth_and_month():
    lat, lon = np.meshgrid(np.array([-70.0, -69.0]), np.array([-100.0, -99.0]), indexing="ij")
    depth = np.array([0.0, 100.0])
    time = pd.to_datetime(["1992-01-15", "1992-02-15"])
    vals = np.zeros((2, 2, 2, 2))
    vals[0, 1] = 10.0   # Jan: 0 at surface, 10 at 100 m
    vals[1, 1] = 20.0   # Feb: 0 at surface, 20 at 100 m
    model = xr.Dataset({"T": (("time", "depth", "y", "x"), vals)},
                       coords={"time": time, "depth": depth,
                               "lat": (("y", "x"), lat), "lon": (("y", "x"), lon)})
    obs = pd.DataFrame({"time": ["1992-02-03"], "lat": [-70.0], "lon": [-100.0], "depth": [50.0], "T": [9.0]})
    m = match_observations(obs, model, ["T"])
    assert np.isclose(m.loc[0, "model_T"], 10.0)  # Feb profile, halfway to 100 m
