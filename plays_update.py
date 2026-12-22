"""Did the news turn a line into a play? Runs after every later projection refresh, once per sport.

Re-prices every line logged for games that haven't started (props AND game lines) with the newest projections, using the
line bot's own math, and compares the plays with the last check. Writes /tmp/plays_update.md ONLY when something became
a play, earned a star, jumped over +30%, stopped being a play, or a play's player is out. Prices are the ones you logged: Underdog's may have moved, so a new
play has to be checked in the app before betting. State: data/plays_state/{day or season_wk}_{sport}.json.
New plays are saved to data/late_plays.csv, apart from the paper-trade record (which stays on the odds AND chance at logging).

usage: SPORT=nba|nhl|nfl python plays_update.py
"""
import json, os

import pandas as pd

import favorites
import line_bot as lb
import paper
from pricing import BIG_EV, append_csv_rows, market_blend, price_distribution

SPORT = lb.SPORT
STATE_DIR, LATE, OUT_MD = "data/plays_state", "data/late_plays.csv", "/tmp/plays_update.md"
MIN_EV_MOVE = 0.01             # 4.9% -> 5.1% isn't news
PROP_KEY, GAME_KEY = ("player_id", "stat", "line"), ("kind", "team", "home", "away", "line")


def clean(r):
    return {k: (None if isinstance(v, float) and v != v else v) for k, v in r.items()}


def logged(D, G):
    """[(kind, row)] for the slate: today's lines (NBA/NHL) or the week's (NFL); a re-logged line keeps its latest price."""
    if SPORT == "nfl":
        paths = f"data/prop_lines/{D['season']}_wk{D['week']:02d}.csv", f"data/game_lines/{D['season']}_wk{D['week']:02d}.csv"
    else:
        paths = f"data/{SPORT}_lines/{D['date']}.csv", f"data/{SPORT}_game_lines/{D['date']}.csv"
    return [(kind, clean(r)) for kind, path, keys in (("prop", paths[0], PROP_KEY), ("game", paths[1], GAME_KEY))
            for r in favorites._read(path, list(keys)).to_dict("records")]


def start_of(team, G):
    for g in (G or {}).get("games", {}).values():
        if team in (g["home"], g["away"]):
            t = pd.Timestamp(g.get("tip") or g.get("start") or g.get("kickoff"))
            return t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")
    return None


def reprice(kind, r, D, G):
    """The row with today's newest chances in place of the logged ones; None = player no longer projected."""
    if kind == "game":
        g = dict(kind=r["kind"], team=r["team"], opp=r["away"] if r["team"] == r["home"] else r["home"], line=float(r.get("line") or 0),
                 pick=r.get("pick"), odds=r.get("odds"), odds2=r.get("odds_other"))
        got = lb.price_game(g, G) if G else None
        if not got:
            return r
        w, l_, _ = lb.blend_game(g, got[0], got[1], g["opp"])
        return dict(r, p_win=w, p_lose=l_)
    dist = (D["players"].get(str(r["player_id"])) or {}).get("stats", {}).get(r["stat"])
    if not dist:
        return None
    o, u, _ = price_distribution(dist, float(r["line"]))
    a, b = paper._prices(r.get("odds"))
    out = dict(r, p_over=o, p_under=u, p_over_adj=None, p_under_adj=None)
    share = lb.nba_market_share(r["stat"])
    if a and (b or r.get("pick") != "under"):
        o, u, _ = market_blend(o, u, a, b, w=share)
    elif a:
        u, o, _ = market_blend(u, o, a, w=share)
    return dict(out, p_over_adj=o, p_under_adj=u) if a else out


def play(kind, r, shrink):
    """The play on this line (favorites.py's wording and correction), with a `warn` flag over +30%; None if no edge."""
    p = paper.pick_prop(r) if kind == "prop" else paper.pick_game(r)
    return dict(favorites.candidate(SPORT, kind, r, p, shrink), warn=p["ev"] > BIG_EV) if p else None


def tag(p):
    """'' no play · 'play' · 'star' (survives the overconfidence correction) · 'warn' (over +30%)"""
    return "" if not p else "warn" if p["warn"] else "star" if p["evc"] > favorites.MIN_EVC else "play"


def best_ev(kind, r):
    """EV of the better side even when it's no play (to size the move)."""
    old, paper.CLEAR_EV = paper.CLEAR_EV, -9
    try:
        p = paper.pick_prop(r) if kind == "prop" else paper.pick_game(r)
        return p["ev"] if p else None
    finally:
        paper.CLEAR_EV = old


def compare(rows, D, G, state, shrink, now):
    """-> (new plays, warned plays, dropped, out, new state)."""
    new, warn, dropped, out, st = [], [], [], [], dict(state)
    for kind, r in rows:
        start = start_of(r["team"], G)
        if start is None or start <= now:              # NFL refreshes and late NHL/NBA runs: that game is under way
            continue
        key = "|".join([kind] + [str(r.get(k)) for k in (PROP_KEY if kind == "prop" else GAME_KEY)])
        first = play(kind, r, shrink)
        was = state.get(key) or dict(label=first["label"] if first else "", tag=tag(first), ev=best_ev(kind, r), text=first["text"] if first else "", out=False)
        cur = reprice(kind, r, D, G)
        if cur is None:
            if was["label"] and not was.get("out"):
                out.append(was["text"])
            st[key] = dict(was, label="", tag="", out=True); continue
        p, ev = play(kind, cur, shrink), best_ev(kind, cur)
        lab = p["label"] if p else ""
        t, small = tag(p), was["ev"] is not None and ev is not None and abs(ev - was["ev"]) < MIN_EV_MOVE
        upgraded = t in ("star", "warn") and t != was.get("tag", "")
        here = dict(label=lab, tag=t, ev=ev, text=p["text"] if p else "", out=False)
        if small and (lab != was["label"] or upgraded):
            st[key] = dict(was, out=False); continue            # a hair over the line: wait for a real move
        if lab == was["label"] and not upgraded:
            st[key] = here; continue
        if p:
            (warn if p["warn"] else new).append(dict(p, was=was["ev"], start=start, star_only=lab == was["label"]))
        elif was["label"]:
            dropped.append(f"{was['text']} → now {ev:+.0%}")
        st[key] = here
    return sorted(new, key=lambda c: -c["evc"]), warn, dropped, out, st


def render(new, warn, dropped, out, now):
    icon = dict(nba="🏀 NBA", nhl="🏒 NHL", nfl="🏈 NFL")[SPORT]
    md = [f"# 🔔 {icon} play update · {now.tz_convert('America/Denver'):%-I:%M%p} MT"]
    was = lambda c: f" (was {c['was']:+.0%})" if c["was"] is not None else ""
    when = lambda c: f"{c['start'].tz_convert('America/Denver'):%-I:%M%p}".replace(":00", "")
    up, new = [c for c in new if c.get("star_only")], [c for c in new if not c.get("star_only")]
    if up:
        md += [f"## Upgraded to ⭐ ({len(up)})"] + [f"✅ ⭐ {c['text']}{was(c)} · starts {when(c)}" for c in up]
    if new:
        md += [f"## New plays ({len(new)})"] + [f"✅ {'⭐ ' if c['evc'] > favorites.MIN_EVC else ''}{c['text']}{was(c)} · starts {when(c)}" for c in new]
    if warn:
        md += ["## ⚠️ Over +30%: check the news first"] + [f"⚠️ {c['text']}{was(c)}" for c in warn]
    if dropped:
        md += [f"## No longer plays ({len(dropped)})"] + [f"❌ {t}" for t in dropped]
    if out:
        md += [f"## Player out ({len(out)})"] + [f"🚫 {t}" for t in out]
    if up or new or warn:
        md += ["", "_Priced at the multiplier you logged. Check it's still there before playing._"]
    return "\n".join(md) + "\n"


def main(now=None):
    D, G = lb.load_dists()
    now = now or pd.Timestamp.now(tz="UTC")
    if SPORT != "nfl" and str(D.get("date")) != str(now.tz_convert("America/Denver").date()):
        print("projections aren't today's; skipping"); return
    rows = logged(D, G)
    if not rows:
        print("no lines logged; nothing to check"); return
    lb.ML_PRICES.clear()
    lb.ML_PRICES.update({r["team"]: paper._prices(r.get("odds"))[0] for k, r in rows if k == "game" and r["kind"] == "ml"})
    slate = f"{D['season']}_wk{D['week']}" if SPORT == "nfl" else D["date"]
    path = f"{STATE_DIR}/{slate}_{SPORT}.json"
    state = json.load(open(path)) if os.path.exists(path) else {}
    new, warn, dropped, out, st = compare(rows, D, G, state, favorites.corrections()[0], now)
    os.makedirs(STATE_DIR, exist_ok=True)
    json.dump(st, open(path, "w"), separators=(",", ":"))
    print(f"{len(rows)} lines checked · {len(new)} new plays · {len(warn)} warned · {len(dropped)} dropped · {len(out)} out")
    late = [c for c in new if not c["star_only"]]
    if late:
        append_csv_rows(LATE, [dict(checked_at=now.isoformat(timespec="seconds"), slate=slate, sport=SPORT, label=c["label"], mult=c["mult"],
                                    p=round(c["p"], 4), ev=round(c["ev"], 4), star=int(c["evc"] > favorites.MIN_EVC)) for c in late])
    if new or warn or dropped or out:
        md = render(new, warn, dropped, out, now)
        open(OUT_MD, "w").write(md); print(md)


if __name__ == "__main__":
    main()
