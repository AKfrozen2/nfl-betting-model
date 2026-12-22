"""Team shot-quality form for the `nhl_xg` shadow: how good the chances are that each team has been creating and allowing at 5-on-5
(MoneyPuck's score- and venue-adjusted expected goals), recent games weighted more. One download a day, in the morning run;
only our own ratings are saved, never their data. Data: MoneyPuck.com, free for non-commercial use with credit.
usage: python nhl/xg_form.py   -> data/nhl/xg_form.json"""
import json, os, sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "data/nhl/xg_form.json"
HL, PRIOR = 20, 15          # games: half-life; games of league average mixed in
FIX = {"L.A": "LAK", "N.J": "NJD", "S.J": "SJS", "T.B": "TBL"}
COL = "scoreVenueAdjustedxGoals"


def team_xg(m):
    """m: MoneyPuck team rows (one per game + team + situation) -> {team: [log created, log allowed]} vs league average."""
    d = m[m.situation == "5on5"].copy(); d["team"] = d.team.replace(FIX)
    d = d.drop_duplicates(["gameId", "team"]).sort_values(["gameDate", "gameId", "team"]).reset_index(drop=True)
    lg = d.groupby("season")[f"{COL}For"].transform(lambda x: x.shift(2).expanding(60).mean()).fillna(d[f"{COL}For"].mean())
    d["f"], d["a"] = d[f"{COL}For"] / lg, d[f"{COL}Against"] / lg
    out = {}
    for team, g in d.groupby("team"):
        w = 0.5 ** (np.arange(len(g))[::-1] / HL)
        out[team] = [round(float(np.log(((g[c] * w).sum() + PRIOR) / (w.sum() + PRIOR))), 4) for c in ("f", "a")]
    return out


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from fetch_moneypuck import fetch
    today = str(pd.Timestamp.now(tz="America/Denver").date())
    if os.path.exists(OUT) and json.load(open(OUT)).get("made") == today:
        print("xg_form.json is already today's; no download"); sys.exit(0)
    m = fetch(2022)
    json.dump(dict(credit="Team ratings built from MoneyPuck.com data", made=today, through=str(m.gameDate.max()), teams=team_xg(m)), open(OUT, "w"), indent=0)
    print("saved", OUT, "through", m.gameDate.max())
