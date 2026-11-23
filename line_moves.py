"""Line movement page -> reports/line_moves.md (updated after every snapshot; no notification).

For the current week: how each game's spread and total moved since the Tuesday picks, and where your
bets and logged spreads stand against the latest (or closing) line."""
import glob, os
import numpy as np, pandas as pd

half = lambda x: round(x * 2) / 2


def main():
    pf = sorted(glob.glob("data/picks/*.csv"))
    if not pf: return
    picks = pd.read_csv(pf[-1])
    season, week = int(picks.season.iloc[0]), int(picks.week.iloc[0])
    for c in ("snap_ts", "commence_time"): picks[c] = pd.to_datetime(picks[c], utc=True)
    snaps = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("data/snapshots/*.csv"))], ignore_index=True)
    for c in ("snap_ts", "commence_time"): snaps[c] = pd.to_datetime(snaps[c], utc=True)
    snaps = snaps[snaps.event_id.isin(picks.event_id) & (snaps.snap_ts < snaps.commence_time)]
    latest = snaps[snaps.snap_ts == snaps.groupby("event_id").snap_ts.transform("max")]
    cur = latest.groupby(["event_id", "mkt", "side"]).agg(point=("point", "median"), price=("price", "median"),
                                                          ts=("snap_ts", "first")).reset_index()
    now = pd.Timestamp.now(tz="UTC")
    mt = lambda t: t.tz_convert("America/Denver").strftime("%a %-I:%M%p").replace(":00", "")

    def cur_val(eid, mkt, side, col="point"):
        r = cur[(cur.event_id == eid) & (cur.mkt == mkt) & (cur.side == side)]
        return r[col].iloc[0] if len(r) else np.nan

    md = [f"# Line moves: Week {week}",
          f"_Updated {mt(now)} MT · picks lines from {mt(picks.snap_ts.iloc[0])} → latest snapshot (closing line once a game kicks off)_", ""]

    # --- your bets
    live = picks[picks.live]
    md.append("## Your bets vs. the market")
    if live.empty: md.append("_No bets this week._")
    for r in live.itertuples():
        cp, cpr = cur_val(r.event_id, r.mkt, r.side), cur_val(r.event_id, r.mkt, r.side, "price")
        if r.mkt == "totals":
            gained = (r.point - cp) if r.side == "under" else (cp - r.point)
            bet = f"{r.side.title()} {r.point:g} ({r.price:+.0f})"; now_s = f"{cp:g} ({cpr:+.0f})"
        else:
            gained = r.point - cp
            team = r.home_team if r.side == "home" else r.away_team
            bet = f"{team} {r.point:+g} ({r.price:+.0f})"; now_s = f"{cp:+g} ({cpr:+.0f})"
        if np.isnan(cp): status = "no newer line yet"
        elif gained > 0: status = f"✅ beating the market by {gained:g} pts"
        elif gained < 0: status = f"❌ market moved {abs(gained):g} pts against"
        else: status = "✅ same number, better price" if r.price > cpr else ("➖ same line" if r.price == cpr else "❌ same number, worse price")
        kicked = " · closed" if r.commence_time <= now else ""
        md.append(f"**{r.away_team} @ {r.home_team}: {bet}** → now {now_s}{kicked}  \n{status}\n")

    # --- logged game lines
    gl = sorted(glob.glob(f"data/game_lines/{season}_wk{week:02d}.csv"))
    if gl:
        g = pd.read_csv(gl[0])
        g = g[g.kind == "spread"].drop_duplicates(["team", "home", "away", "line"], keep="last")
        if len(g):
            md.append("## Your logged spreads vs. the market")
            ev = picks.drop_duplicates("event_id").set_index(["home_team", "away_team"]).event_id
            for r in g.itertuples():
                eid = ev.get((r.home, r.away))
                hs = cur_val(eid, "spreads", "home") if eid else np.nan
                if np.isnan(hs): continue
                team_now = hs if r.team == r.home else -hs
                d = r.line - team_now
                mark = "✅" if d > 0 else ("❌" if d < 0 else "➖")
                note = " (not a real market line?)" if abs(d) >= 4 else ""
                md.append(f"{mark} {r.team} {r.line:+g} → now {r.team} {team_now:+g}{note}  ")
            md.append("")

    # --- every game, biggest moves first
    rows = []
    for eid, ev in picks.groupby("event_id"):
        e = ev.iloc[0]
        s0 = ev[(ev.mkt == "spreads") & (ev.side == "home")].cons_point
        t0 = ev[(ev.mkt == "totals") & (ev.side == "over")].cons_point
        if s0.empty or t0.empty: continue
        s1, t1 = cur_val(eid, "spreads", "home"), cur_val(eid, "totals", "over")
        if np.isnan(s1): s1 = s0.iloc[0]
        if np.isnan(t1): t1 = t0.iloc[0]
        rows.append(dict(game=f"{e.away_team} @ {e.home_team}", home=e.home_team, kick=e.commence_time,
                         s0=half(s0.iloc[0]), s1=half(s1), t0=half(t0.iloc[0]), t1=half(t1)))
    df = pd.DataFrame(rows)
    df["move"] = np.maximum((df.s1 - df.s0).abs(), (df.t1 - df.t0).abs())
    md.append("## Every game (biggest moves first)")
    md.append("_Home spread · total. ⚡ = moved 1.5+ points, often injury or QB news_\n")
    for r in df.sort_values(["move", "kick"], ascending=[False, True]).itertuples():
        flag = "⚡ " if r.move >= 1.5 else ""
        sp = f"{r.home} {r.s0:+g}" + (f" → {r.s1:+g}" if r.s1 != r.s0 else "")
        to = f"O/U {r.t0:g}" + (f" → {r.t1:g}" if r.t1 != r.t0 else "")
        done = " · closed" if r.kick <= now else ""
        md.append(f"{flag}**{r.game}** {mt(r.kick)}{done} · {sp} · {to}  ")
    os.makedirs("reports", exist_ok=True)
    open("reports/line_moves.md", "w").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
