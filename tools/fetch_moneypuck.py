"""Fetch MoneyPuck's published team game-by-game file (moneypuck.com/data.htm) and keep only what the hockey test needs.
Free for non-commercial use; data from MoneyPuck.com (credit them wherever it's shown). The raw file is never committed here.
usage: python tools/fetch_moneypuck.py OUT.csv.gz [first season, e.g. 2022]"""
import sys

import pandas as pd

URL = "https://moneypuck.com/moneypuck/playerData/careers/gameByGame/all_teams.csv"
KEEP = ["season", "gameId", "gameDate", "team", "playerTeam", "opposingTeam", "home_or_away", "situation", "playoffGame", "iceTime", "xGoalsPercentage",
        "xGoalsFor", "xGoalsAgainst", "scoreVenueAdjustedxGoalsFor", "scoreVenueAdjustedxGoalsAgainst", "flurryScoreVenueAdjustedxGoalsFor",
        "flurryScoreVenueAdjustedxGoalsAgainst", "shotsOnGoalFor", "shotsOnGoalAgainst", "highDangerxGoalsFor", "highDangerxGoalsAgainst",
        "goalsFor", "goalsAgainst"]


def fetch(first=2022):
    d = pd.read_csv(URL, storage_options={"User-Agent": "nfl-betting-model (personal, non-commercial)"}, usecols=lambda c: c in KEEP)
    return d[d.season >= first]


if __name__ == "__main__":
    d = fetch(int(sys.argv[2] if len(sys.argv) > 2 else 2022))
    print(len(d), "rows", d.gameDate.min(), "->", d.gameDate.max(), d.situation.unique().tolist())
    d.to_csv(sys.argv[1], index=False)
