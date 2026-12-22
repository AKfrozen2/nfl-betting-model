"""nfelo's published pre-game NFL spreads for this season -> data/nfelo.csv, for the `nfl_nfelo` shadow (shadow.py).
Uses its number from before the market is mixed in, so it's a real second opinion. Source: github.com/greerreNFL/nfelo (output_data; its
licence allows republishing the numbers). usage: python tools/fetch_nfelo.py [local copy of historic_projected_spreads.csv]"""
import sys

import pandas as pd

URL = "https://raw.githubusercontent.com/greerreNFL/nfelo/HEAD/output_data/historic_projected_spreads.csv"
FIX = {"OAK": "LV", "LAR": "LA"}

if __name__ == "__main__":
    d = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else URL)
    d = d[(d.season == d.season.max()) & d.home_line_pre_regression.notna()].drop_duplicates("game_id", keep="last")
    out = pd.DataFrame(dict(season=d.season, week=d.week, away=d.away_team.replace(FIX), home=d.home_team.replace(FIX),
                            home_by=-d.home_line_pre_regression))          # points nfelo has the home team winning by
    out.to_csv("data/nfelo.csv", index=False)
    print(len(out), "games, through week", out.week.max())
