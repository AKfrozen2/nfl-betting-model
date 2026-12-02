"""The Out-player blend in nba/daily.py, with a stand-in model so it runs without data."""
import os
import sys

import numpy as np
import pandas as pd
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "nba")]
import daily


class FakeModel:
    """Each team splits 150 minutes evenly among the rows it's given; points = minutes / 2."""
    def project(self, f):
        f = f.copy()
        f["proj_min"] = 150 / f.groupby(["game_id", "team"]).pid.transform("size")
        f["mu_points"] = f.proj_min / 2
        return f


def pool(out_pids=()):
    f = pd.DataFrame({"game_id": 1, "team": ["A"] * 5 + ["B"] * 5, "pid": range(10), "name": [f"p{i}" for i in range(10)]})
    f["out"] = f.pid.isin(out_pids)
    return f


def test_nobody_out_is_the_plain_projection(monkeypatch):
    monkeypatch.setattr(daily, "OUT_ABSORB", 1.25)
    r = daily.absorb_absences(FakeModel(), pool())
    assert np.allclose(r.proj_min, 30)


def test_alpha_one_matches_plain_projection(monkeypatch):
    monkeypatch.setattr(daily, "OUT_ABSORB", 1.0)
    r = daily.absorb_absences(FakeModel(), pool([0]))
    assert np.allclose(r[r.team == "A"].proj_min, 37.5)         # 150 / 4, no extra


def test_teammates_get_alpha_times_the_gain(monkeypatch):
    monkeypatch.setattr(daily, "OUT_ABSORB", 1.25)
    r = daily.absorb_absences(FakeModel(), pool([0]))
    a, b = r[r.team == "A"], r[r.team == "B"]
    assert 0 not in set(r.pid)                                    # the Out player isn't projected
    assert np.allclose(a.proj_min, 30 + 1.25 * 7.5)               # gain of 7.5 min, scaled
    assert np.allclose(a.mu_points, 15 + 1.25 * 3.75)
    assert np.allclose(b.proj_min, 30)                            # other team untouched
    assert r.proj_min.dtype == float


def test_minutes_capped(monkeypatch):
    monkeypatch.setattr(daily, "OUT_ABSORB", 3.0)
    r = daily.absorb_absences(FakeModel(), pool([0, 1, 2]))       # 2 left: 75 min each before the cap
    assert (r.proj_min <= daily.MAX_MIN).all()
