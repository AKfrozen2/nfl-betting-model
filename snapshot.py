"""Usage:
    python snapshot.py early   # Tuesday: snapshot every book's lines + run the model + log picks
    python snapshot.py close   # before kickoffs: snapshot lines only (these become the closing lines)
"""
import os, sys, json, gzip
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
    snap = snap[snap.week == snap.week.min()]               # current NFL week only (later weeks would use stale ratings)
    rows, proj, game_dist = [], [], {}
    try:
        import weather
        wx = weather.game_weather(model.sched[model.sched.game_id.isin(snap.game_id.unique())])
    except Exception as e:
        print("weather step failed (continuing without):", e); wx = {}
    for (eid, gid), L in snap.groupby(["event_id","game_id"]):
        row = model.games[model.games.game_id == gid].copy()
        hs = L[(L.mkt == "spreads") & (L.side == "home")].point.median()
        ov = L[(L.mkt == "totals") & (L.side == "over")].point.median()
        if row.empty or np.isnan(hs) or np.isnan(ov): continue
        row["spread_line"], row["total_line"] = -hs, ov          # price against today's consensus, not nflverse's
        if row[model.mm.X + model.tm.X].isna().any(axis=None): continue
        M, T, pm, pt = model.draws(row)
        w = wx.get(gid) or {}
        if w.get("total_adj"):                                    # market under-reacts to 10-19 mph wind
            T, pt = T + w["total_adj"], pt + w["total_adj"]
        r0 = L.iloc[0]
        mv, mc = np.unique(M, return_counts=True); tv, tc = np.unique(T, return_counts=True)
        game_dist[gid] = dict(home=r0.home_team, away=r0.away_team, kickoff=str(r0.commence_time),
                              margin=[mv.astype(int).tolist(), mc.tolist()], total=[tv.astype(int).tolist(), tc.tolist()])
        proj.append(dict(game=f"{r0.away_team} @ {r0.home_team}", kickoff=r0.commence_time, cons_spread_home=hs,
                         model_spread_home=round(-pm, 1), cons_total=ov, model_total=round(pt, 1),
                         p_home_win=round(side_probs(M, T, "h2h", "home", None)[0], 3), weather=w.get("label", "")))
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
    os.makedirs("data/games", exist_ok=True)
    gpath = f"data/games/{season}_wk{week:02d}_dist.json.gz"     # simulated margins/totals for the line bot
    with gzip.open(gpath, "wt") as f: json.dump(dict(season=season, week=week, games=game_dist), f, separators=(",", ":"))
    json.dump(dict(season=season, week=week, dist=gpath), open("data/games/current.json", "w"))
    write_week_md(picks, pd.DataFrame(proj), season, week)


def bet_label(r):
    if r.mkt == "totals": return f"{r.side.title()} {r.point:g}"
    team = r.home_team if r.side == "home" else r.away_team
    return f"{team} {r.point:+g}" if r.mkt == "spreads" else f"{team} ML"


BOOK_NAMES = {"draftkings":"DraftKings","fanduel":"FanDuel","betmgm":"BetMGM","williamhill_us":"Caesars",
              "betrivers":"BetRivers","espnbet":"ESPN BET","fanatics":"Fanatics","hardrockbet":"Hard Rock",
              "ballybet":"Bally Bet","betparx":"BetParx","fliff":"Fliff"}
book_name = lambda b: BOOK_NAMES.get(b, str(b).replace("_", " ").title())
mt = lambda t: t.tz_convert("America/Denver").strftime("%a %-I:%M%p").replace(":00", "")


def odds_str(o): return f"{o:+.0f}"


def lean(model, market, hi, lo, unit=""):
    """Plain-English model lean vs. the market number."""
    d = model - market
    if abs(d) < 1: return "agrees"
    return f"{hi if d > 0 else lo} by {abs(d):.1f}{unit}"


def write_week_md(picks, proj, season, week):
    """Phone-friendly: short lines instead of wide tables."""
    picks = picks.assign(game=picks.away_team + " @ " + picks.home_team, bet=picks.apply(bet_label, axis=1))
    half = lambda x: round(x * 2) / 2

    def bet_lines(d, limit=None):
        d = d.sort_values("ev", ascending=False).head(limit)
        if d.empty: return ["_None this week._"]
        return [f"**{r.game}: {r.bet}** ({odds_str(r.price)}, {book_name(r.book)})  \n"
                f"{mt(r.commence_time)} · model {r.p_win:.0%} to win · edge +{r.ev:.0%}\n" for r in d.itertuples()]

    n_live = int(picks.live.sum())
    md = [f"# NFL Week {week} picks",
          f"_Lines as of {mt(picks.snap_ts.iloc[0])} MT · best price at regulated books_", "",
          f"## Bets ({n_live})", *bet_lines(picks[picks.live]), "",
          "_Edge = expected profit per $1 if the model is right. Backtest says treat as small stakes / paper until CLV proves an edge._", "",
          "## Watching (tracked, not bet)", *bet_lines(picks[picks.shadow & ~picks.live], limit=6), "",
          "## Every game: projected winner",
          "_Winner & win % · projected score · market spread & total · where the model differs by 1+ pt_", ""]
    for r in proj.sort_values("kickoff").itertuples():
        away, home = r.game.split(" @ ")
        margin = -r.model_spread_home                      # home expected margin
        hs, as_ = (r.model_total + margin) / 2, (r.model_total - margin) / 2
        win, pw = (home, r.p_home_win) if r.p_home_win >= 0.5 else (away, 1 - r.p_home_win)
        sl = lean(-r.model_spread_home, -r.cons_spread_home, f"likes {home}", f"likes {away}", "")
        tl = lean(r.model_total, r.cons_total, "Over", "Under", "")
        notes = [x for x in (sl, tl) if x != "agrees"]
        md.append(f"**{r.game}** {mt(r.kickoff)}  \n"
                  f"**{win} {pw:.0%}** · {away} {as_:.0f}–{hs:.0f} {home} · {home} {half(r.cons_spread_home):+g} · O/U {half(r.cons_total):g}"
                  + (f" · _{', '.join(notes)}_" if notes else "")
                  + (f"  \n{r.weather}" if isinstance(getattr(r, "weather", ""), str) and r.weather else "") + "\n")
    open("reports/this_week.md", "w").write("\n".join(md)); print("wrote reports/this_week.md")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "close"
    early() if mode == "early" else save_snapshot("close")
