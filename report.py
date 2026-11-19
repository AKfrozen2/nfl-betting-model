"""Closing-line value (CLV) + results report.  python report.py  ->  reports/clv_report.md, data/graded.csv

CLV = how good your Tuesday price was compared with the closing line.
  * points_clv : points gained vs. the close (Under 48.5 when it closes 47 = +1.5)
  * clv_ev     : expected value of your bet if the CLOSING line is the truth (devigged consensus,
                 shifted to your number using how often NFL results land on each number historically)
Beating the close over 100+ bets is the most reliable sign of a real edge; results alone take thousands.
"""
import glob, os
import numpy as np, pandas as pd
import nflreadpy as nfl
from nflmodel import american_to_profit, TEAM_FIX

def implied(o): o = np.asarray(o, float); return np.where(o > 0, 100 / (o + 100), -o / (-o + 100))
OTHER = {"home": "away", "away": "home", "over": "under", "under": "over"}


def load():
    picks = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("data/picks/*.csv"))], ignore_index=True)
    snaps = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("data/snapshots/*.csv"))], ignore_index=True)
    for d in (picks, snaps):
        for c in ("snap_ts", "commence_time"): d[c] = pd.to_datetime(d[c], utc=True)
    # if "early" ran more than once in a week, the latest run's picks are the ones that count
    picks = picks[picks.snap_ts == picks.groupby(["season", "week"]).snap_ts.transform("max")]
    return picks, snaps


def closing_lines(snaps):
    """Consensus (median across books) from the last snapshot before each game's kickoff."""
    s = snaps[snaps.snap_ts < snaps.commence_time]
    last = s.groupby("event_id").snap_ts.transform("max")
    s = s[s.snap_ts == last]
    return (s.groupby(["event_id", "mkt", "side"])
             .agg(close_ts=("snap_ts", "first"), close_point=("point", "median"), close_price=("price", "median"))
             .reset_index())


def history(seasons):
    h = nfl.load_schedules(seasons).to_pandas()
    for c in ("home_team", "away_team"): h[c] = h[c].replace(TEAM_FIX)
    done = h[h.result.notna() & h.spread_line.notna() & h.total_line.notna()]
    return h, (done.result - done.spread_line).values, (done.total - done.total_line).values


def clv_row(r, dm, dt):
    profit = float(american_to_profit(r.price))
    q = implied(r.close_price) / (implied(r.close_price) + implied(r.close_price_other))   # devigged close prob
    if r.mkt == "h2h":
        return np.nan, q * profit - (1 - q)
    if r.mkt == "spreads":
        home_close = r.close_point if r.side == "home" else -r.close_point
        X = (-home_close + dm) * (1 if r.side == "home" else -1)      # that side's margin, centered on the close
        wl = lambda p: ((X + p > 0).mean(), (X + p < 0).mean())
        pts = r.point - r.close_point
    else:
        T = r.close_point + dt
        wl = (lambda p: ((T > p).mean(), (T < p).mean())) if r.side == "over" else (lambda p: ((T < p).mean(), (T > p).mean()))
        pts = (r.close_point - r.point) if r.side == "over" else (r.point - r.close_point)
    wc, lc = wl(r.close_point); wb, lb = wl(r.point)
    adj = q - wc / (wc + lc)
    pw = wb + adj * (wb + lb); pl = (wb + lb) - pw
    return pts, pw * profit - pl


def grade(r):
    if pd.isna(r.result): return np.nan
    if r.mkt == "h2h":
        x = r.result if r.side == "home" else -r.result
    elif r.mkt == "spreads":
        x = (r.result if r.side == "home" else -r.result) + r.point
    else:
        x = (r.total - r.point) * (1 if r.side == "over" else -1)
    return float(american_to_profit(r.price)) if x > 0 else (-1.0 if x < 0 else 0.0)


def summarize(d):
    g = d[d.units.notna()]
    return pd.Series({"bets": len(d), "avg_points_clv": d.points_clv.mean(), "beat_close_%": (d.clv_ev > 0).mean(),
                      "avg_clv_ev": d.clv_ev.mean(), "graded": len(g), "units": g.units.sum(),
                      "roi": g.units.sum() / len(g) if len(g) else np.nan})


def main():
    if not glob.glob("data/picks/*.csv"):
        print("No picks logged yet; nothing to report."); return
    picks, snaps = load()
    close = closing_lines(snaps)
    close = close.merge(close.rename(columns={"side": "other", "close_price": "close_price_other"})[["event_id", "mkt", "other", "close_price_other"]],
                        on=["event_id", "mkt"])
    close = close[close.other == close.side.map(OTHER)].drop(columns="other")
    d = picks.merge(close, on=["event_id", "mkt", "side"], how="left")
    d = d[d.close_ts > d.snap_ts]                                  # need a close taken after the pick
    if d.empty:
        msg = "# CLV & results report\n\n_No graded picks yet: closing lines are captured about an hour before each kickoff._\n"
        os.makedirs("reports", exist_ok=True); open("reports/clv_report.md", "w").write(msg)
        print("No picks with a closing line yet."); return
    sched, dm, dt = history(list(range(2019, int(d.season.max()) + 1)))
    d = d.merge(sched[["game_id", "result", "total"]], on="game_id", how="left")
    d[["points_clv", "clv_ev"]] = d.apply(lambda r: pd.Series(clv_row(r, dm, dt)), axis=1)
    d["units"] = d.apply(grade, axis=1)
    d.to_csv("data/graded.csv", index=False)

    mk = lambda x: x.groupby("mkt").apply(summarize).round(3)
    fmt = lambda t: t.to_markdown(floatfmt=".3f") if len(t) else "_none yet_"
    live, shadow = d[d.live], d[d.shadow]
    weekly = live.groupby(["season", "week"]).apply(summarize).round(3) if len(live) else pd.DataFrame()
    md = ["# CLV & results report", f"_Updated {pd.Timestamp.now(tz='UTC'):%Y-%m-%d %H:%M} UTC · {d.game_id.nunique()} games with a closing snapshot._", "",
          "**How to read:** `avg_clv_ev` > 0 means your Tuesday prices beat the closing line on average. Over 100+ bets, "
          "that is the strongest evidence of a real edge. `units`/`roi` need thousands of bets to mean much.", "",
          "## Live picks (what v1.1 actually bets)", fmt(mk(live)), "",
          "## Shadow picks (EV ≥ 3%, all markets: is the model finding early value anywhere?)", fmt(mk(shadow)), "",
          "## Baseline: every side logged (should average ≈ −vig; a sanity check on the CLV math)", fmt(mk(d)), "",
          "## Live picks by week", fmt(weekly)]
    os.makedirs("reports", exist_ok=True)
    open("reports/clv_report.md", "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
