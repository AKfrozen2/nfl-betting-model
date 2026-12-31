"""Settle every hand-logged slip (data/paper_parlays.csv: NBA + NFL) -> data/parlay_results.csv, one row per slip.

Runs in the morning NBA workflow (the one that installs both box-score libraries). A sport whose scores can't be
loaded keeps its earlier rows. tools/parlay_report.py turns the file into the Discord post and the GitHub report.
usage: python tools/parlay_results.py
"""
import csv, os, sys
sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "nba")]
import pandas as pd
import paper

OUT = "data/parlay_results.csv"
COLS = ["date", "sport", "id", "legs", "hit", "void", "mult", "p", "result", "units", "hits", "misses", "voids", "note"]
NFL_STATS = dict(passing_yards="pass_yds", passing_tds="pass_tds", completions="completions", attempts="pass_att",
                 receiving_yards="rec_yds", receptions="receptions", rushing_yards="rush_yds", carries="carries", targets="targets")


def nba_data(dates):
    import grade
    return grade.final_scores(dates), grade.box_scores(dates)


def nfl_data_(dates):
    import nflreadpy as nfl
    from nfl_data import load_schedules, add_zero_games
    seasons = sorted({int(d[:4]) - (int(d[5:7]) < 3) for d in dates})
    s = load_schedules(seasons).to_pandas()
    s = s[s.home_score.notna() & s.gameday.astype(str).isin(dates)]
    scores = s.rename(columns=dict(gameday="date", home_team="home", away_team="away"))[["date", "home", "away", "home_score", "away_score"]]
    ps = add_zero_games(nfl.load_player_stats(seasons).to_pandas()).rename(columns=NFL_STATS)
    ps["tds"] = ps[["rushing_tds", "receiving_tds"]].fillna(0).sum(axis=1)
    ps["rush_rec_yds"] = ps[["rush_yds", "rec_yds"]].fillna(0).sum(axis=1)
    day = {(r.season, r.week, t): str(r.gameday) for r in s.itertuples() for t in (r.home_team, r.away_team)}
    ps["date"] = [day.get((r.season, r.week, r.team)) for r in ps[["season", "week", "team"]].itertuples()]
    ps = ps[ps.date.notna()].rename(columns={"player_id": "pid"})
    return scores, ps[["pid", "date", *NFL_STATS.values(), "tds", "rush_rec_yds"]].fillna(0)


def main():
    today = str(pd.Timestamp.now(tz="America/Denver").date())
    slips = [p for p in csv.DictReader(open(paper.PARLAYS)) if p["date"] < today]
    old = {r["id"]: r for r in csv.DictReader(open(OUT))} if os.path.exists(OUT) else {}
    rows = dict(old)
    for sport, load in (("nba", nba_data), ("nfl", nfl_data_)):
        mine = [p for p in slips if p["sport"] == sport]
        if not mine:
            continue
        try:
            scores, box = load(sorted({p["date"] for p in mine}))
        except Exception as e:
            print(f"::warning::{sport} slips not settled: {e}"); continue
        for r in paper.settle_slips(mine, scores, box):
            rows[r["id"]] = r
    pd.DataFrame(list(rows.values()), columns=COLS).to_csv(OUT, index=False)
    print(f"{len(rows)} slips settled ({len(rows) - len(old)} new) · waiting: "
          + (", ".join(p["id"] for p in slips if p["id"] not in rows) or "none"))


if __name__ == "__main__":
    main()
