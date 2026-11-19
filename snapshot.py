"""Usage:
    python snapshot.py early   # Tuesday: snapshot every book's lines + run the model + log picks
    python snapshot.py close   # before kickoffs: snapshot lines only (these become the closing lines)
"""
import os, sys
import numpy as np, pandas as pd
from odds import odds_snapshot, now_utc
from nflmodel import Model, current_season, american_to_profit, side_probs

MIN_EV = 0.03
LIVE_MARKETS = {"totals"}        # v1.1 bets totals only; other markets are logged as "shadow" picks
LOOKAHEAD_DAYS = 8               # model the games in the coming week
# Offshore books stay in the consensus/closing line but are never recommended as "best price".
EXCLUDE_BOOKS = {"bovada", "betonlineag", "mybookieag", "lowvig", "betus"}
os.makedirs("data/snapshots", exist_ok=True); os.makedirs("data/picks", exist_ok=True); os.makedirs("reports", exist_ok=True)


def save_snapshot(kind):
    snap = odds_snapshot(kind)
    if snap.empty:
        print("No odds returned."); return snap
    snap = snap[snap.commence_time > snap.snap_ts]          # only games not yet started
    path = f"data/snapshots/{snap.snap_ts.iloc[0]:%Y-%m-%dT%H%MZ}_{kind}.csv"
    snap.to_csv(path, index=False); print(f"saved {len(snap)} lines for {snap.event_id.nunique()} games -> {path}")
    return snap


def match_games(snap, sched):
    """Attach nflverse game_id/season/week to Odds API events (same teams, kickoff within 2 days)."""
    ev = snap.drop_duplicates("event_id")[["event_id","commence_time","home_team","away_team"]].copy()
    ev["date"] = ev.commence_time.dt.tz_convert("America/New_York").dt.tz_localize(None).dt.normalize()
    m = ev.merge(sched[["game_id","season","week","gameday","home_team","away_team"]], on=["home_team","away_team"])
    m = m[(m.gameday - m.date).abs() <= pd.Timedelta(days=2)]
    return m[["event_id","game_id","season","week"]]


def early():
    snap = save_snapshot("early")
    if snap.empty: return
    now = now_utc()
    snap = snap[snap.commence_time <= now + pd.Timedelta(days=LOOKAHEAD_DAYS)]
    model = Model(season=current_season(now.tz_localize(None))).load().fit()
    snap = snap.merge(match_games(snap, model.sched), on="event_id")
    rows, proj = [], []
    for (eid, gid), L in snap.groupby(["event_id","game_id"]):
        row = model.games[model.games.game_id == gid].copy()
        hs = L[(L.mkt == "spreads") & (L.side == "home")].point.median()
        ov = L[(L.mkt == "totals") & (L.side == "over")].point.median()
        if row.empty or np.isnan(hs) or np.isnan(ov): continue
        row["spread_line"], row["total_line"] = -hs, ov          # price against today's consensus, not nflverse's
        if row[model.mm.X + model.tm.X].isna().any(axis=None): continue
        M, T, pm, pt = model.draws(row)
        r0 = L.iloc[0]
        proj.append(dict(game=f"{r0.away_team} @ {r0.home_team}", kickoff=r0.commence_time, cons_spread_home=hs,
                         model_spread_home=round(-pm, 1), cons_total=ov, model_total=round(pt, 1),
                         p_home_win=round(side_probs(M, T, "h2h", "home", None)[0], 3)))
        for (mkt, side), S in L.groupby(["mkt","side"]):
            best = None
            if S.book.isin(EXCLUDE_BOOKS).all(): continue
            for b in S[~S.book.isin(EXCLUDE_BOOKS)].itertuples():
                pw, pl = side_probs(M, T, mkt, side, b.point)
                ev = float(pw * american_to_profit(b.price) - pl)
                if best is None or ev > best["ev"]:
                    best = dict(book=b.book, point=b.point, price=b.price, p_win=pw, p_lose=pl, ev=ev)
            rows.append(dict(snap_ts=r0.snap_ts, event_id=eid, game_id=gid, season=r0.season, week=r0.week,
                             commence_time=r0.commence_time, home_team=r0.home_team, away_team=r0.away_team,
                             mkt=mkt, side=side, **best,
                             cons_point=S.point.median(), cons_price=S.price.median(), n_books=len(S),
                             proj_margin=pm, proj_total=pt))
    picks = pd.DataFrame(rows)
    picks["shadow"] = picks.ev >= MIN_EV
    picks["live"] = picks.shadow & picks.mkt.isin(LIVE_MARKETS)
    season, week = int(picks.season.mode()[0]), int(picks.week.mode()[0])
    path = f"data/picks/{season}_wk{week:02d}_{picks.snap_ts.iloc[0]:%Y-%m-%dT%H%MZ}.csv"
    picks.to_csv(path, index=False); print("saved", path)
    write_week_md(picks, pd.DataFrame(proj), season, week)


def bet_label(r):
    if r.mkt == "totals": return f"{r.side.title()} {r.point:g}"
    team = r.home_team if r.side == "home" else r.away_team
    return f"{team} {r.point:+g}" if r.mkt == "spreads" else f"{team} ML"


def write_week_md(picks, proj, season, week):
    fmt = lambda d: d.to_markdown(index=False, floatfmt=".3f") if len(d) else "_none_"
    show = lambda d: d.assign(game=d.away_team + " @ " + d.home_team, bet=d.apply(bet_label, axis=1))[
        ["game","bet","book","price","p_win","ev"]].sort_values("ev", ascending=False)
    proj = proj.sort_values("kickoff").assign(kickoff=lambda d: d.kickoff.dt.tz_convert("America/Denver").dt.strftime("%a %m/%d %I:%M%p"))
    md = [f"# Week {week}, {season}: picks", f"_Lines snapshotted {picks.snap_ts.iloc[0]:%a %Y-%m-%d %H:%M} UTC. Best price across books. Min EV {MIN_EV:.0%}._",
          "", "## Live picks (totals)", fmt(show(picks[picks.live])),
          "", "## Shadow picks (other markets; tracked for CLV, not bet)", fmt(show(picks[picks.shadow & ~picks.live])),
          "", "## Projections vs. consensus (home spread, sportsbook convention)", fmt(proj)]
    open("reports/this_week.md", "w").write("\n".join(md)); print("wrote reports/this_week.md")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "close"
    early() if mode == "early" else save_snapshot("close")
