"""End-of-slate rundown: every edge from the lines logged for one slate, in one short post.

Reads the CSVs the line bot already wrote, so it adds nothing new to the model. The edge rule
and stake are the line bot's own: best side's EV over +5% (pricing.CLEAR_EV), ⚠️ over +30%
(BIG_EV, usually missing news), market-adjusted % when it was logged, quarter-Kelly stake for
NFL props. Game lines are listed separately. Every listed edge (not ⚠️) is a 1-unit paper trade, graded by paper.py.

Usage:
  python3 tools/edge_rundown.py nfl 2026 14 [--since 2026-12-12] [--title "Week 14 Sunday"]
  python3 tools/edge_rundown.py nba 2026-12-10
--since keeps rows logged on/after that date (default: the day of the newest row).
Writes markdown to stdout; the Discord copy goes to /tmp/discord.md.
"""
import argparse
import csv
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pricing import BIG_EV, CLEAR_EV, expected_value, kelly_stake  # noqa: E402

STAT = {"tds": "TD", "pass_yds": "Pass yds", "pass_tds": "Pass TDs", "completions": "Completions",
        "rec_yds": "Rec yds", "receptions": "Rec", "rush_yds": "Rush yds", "points": "Pts",
        "rebounds": "Reb", "assists": "Ast", "threes": "3PM", "pra": "PRA", "steals": "Stl",
        "blocks": "Blk", "turnovers": "TO", "sog": "SOG", "goals": "Goals", "saves": "Saves"}


def prices(odds):
    """'o1.8x/u1.74x' -> {'over': 0.8, 'under': 0.74}; a lone '7.13x' is the over price."""
    out = {}
    for part in (odds or "").split("/"):
        m = re.fullmatch(r"([ou]?)(\d+(?:\.\d+)?)x", part.strip())
        if m:
            out["under" if m.group(1) == "u" else "over"] = float(m.group(2)) - 1
    return out


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def best_side(sides):
    """sides: [(label, p_win, p_lose, profit)] -> (ev, label, p_win, p_lose, profit) for the better side."""
    scored = [(expected_value(w, l_, pr), lab, w, l_, pr) for lab, w, l_, pr in sides if pr]
    return max(scored) if scored else None


def read(path, since):
    if not os.path.exists(path):
        return []
    with open(path) as f:
        rows = [r for r in csv.DictReader(f) if r.get("logged_at", "")[:10] >= since]
    return rows


def newest_day(*paths):
    days = [r["logged_at"][:10] for p in paths if os.path.exists(p) for r in csv.DictReader(open(p))]
    return max(days) if days else "0000"


def prop_edges(rows, sport):
    last = {}
    for r in rows:                                   # a re-logged line replaces the earlier one
        last[(r["player"], r["team"], r["stat"], r["line"])] = r
    out = []
    for r in last.values():
        po = num(r.get("p_over_adj")) if num(r.get("p_over_adj")) is not None else num(r["p_over"])
        pu = num(r.get("p_under_adj")) if num(r.get("p_under_adj")) is not None else num(r["p_under"])
        if po is None or pu is None:
            continue
        px = prices(r.get("odds"))
        anytime = r["stat"] in ("tds", "goals") and num(r["line"]) == 0.5
        lab_o, lab_u = ("yes", "no") if anytime else ("O", "U")
        b = best_side([(lab_o, po, pu, px.get("over")), (lab_u, pu, po, px.get("under"))])
        if not b or b[0] <= CLEAR_EV:
            continue
        ev, side, w, l_, pr = b
        what = ("Anytime goal" if r["stat"] == "goals" else "Anytime TD") if anytime else f"{STAT.get(r['stat'], r['stat'])} {num(r['line']):g}"
        stake = kelly_stake(w, l_, pr) if sport == "nfl" and ev <= BIG_EV else 0.0
        out.append(dict(ev=ev, stake=stake, text=f"**{r['player']}** ({r['team']}) {what} · **{side}** @{pr + 1:g}x · "
                                                   f"{w / (w + l_):.0%} · EV {ev:+.0%}"))
    return sorted(out, key=lambda e: -e["ev"])


def game_edges(rows):
    last = {}
    for r in rows:
        last[(r["kind"], r["team"], r["home"], r["away"], r["line"])] = r
    out = []
    for r in last.values():
        w, l_ = num(r["p_win"]), num(r["p_lose"])
        a, o = prices(r.get("odds")).get("over"), prices(r.get("odds_other")).get("over")
        other = r["away"] if r["team"] == r["home"] else r["home"]
        line = num(r["line"])
        if r["kind"] == "total":
            sides = [("Over", w, l_, a), ("Under", l_, w, o)]
            name = f"{r['away']}@{r['home']} {{}} {line:g}"
        elif r["kind"] == "spread":
            sides = [(f"{r['team']} {line:+g}", w, l_, a), (f"{other} {-line:+g}", l_, w, o)]
            name = "{}"
        else:
            sides = [(f"{r['team']} to win", w, l_, a)]
            name = "{}"
        b = best_side(sides)
        if b and b[0] > CLEAR_EV:
            ev, side, pw, pl, pr = b
            out.append(dict(ev=ev, text=f"{name.format(side)} @{pr + 1:g}x · {pw / (pw + pl):.0%} · EV {ev:+.0%}"))
    return sorted(out, key=lambda e: -e["ev"])


def render(title, props, games, sport, n_lines):
    lines = [f"## 📋 {title} — every edge", ""]
    if not props and not games:
        lines += ["No edges this slate: every logged line was within ±5% EV or worse at Underdog's price."]
        return "\n".join(lines)
    real = [p for p in props if p["ev"] <= BIG_EV]
    warn = [p for p in props if p["ev"] > BIG_EV]
    if real:
        lines.append(f"**Props ({len(real)})**" + ("" if sport == "nfl" else " — _paper trades, market-adjusted %_"))
        lines += [f"✅ {p['text']}" + (f" · **stake {p['stake']:.1%}**" if p["stake"] else "") for p in real]
        if sport == "nfl":
            lines += ["", f"_Total suggested stake: {sum(p['stake'] for p in real):.1%} of bankroll._"]
    if warn:
        lines += ["", "**⚠️ EV over +30% — usually missing news, check before betting**"]
        lines += [f"⚠️ {p['text']}" for p in warn]
    if games:
        lines += ["", "**Game lines — paper trades**"]
        lines += [f"✅ {g['text']}" for g in games]
    lines += ["", "_📒 Every ✅ above is a 1-unit paper trade" + (" (real money: NFL anytime TD only)" if sport == "nfl" else "") + "; graded in tomorrow's results._"]
    lines += [f"_From {n_lines} logged lines. % = model's chance (market-adjusted for props); EV = profit per $1._"]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sport", choices=["nfl", "nba", "nhl"])
    ap.add_argument("key", nargs="+", help="nfl: season week · nba: date")
    ap.add_argument("--since")
    ap.add_argument("--title")
    a = ap.parse_args()
    if a.sport == "nfl":
        season, week = a.key
        props_p, games_p = f"data/prop_lines/{season}_wk{week}.csv", f"data/game_lines/{season}_wk{week}.csv"
        title = a.title or f"NFL Week {week}"
    else:
        props_p, games_p = f"data/{a.sport}_lines/{a.key[0]}.csv", f"data/{a.sport}_game_lines/{a.key[0]}.csv"
        title = a.title or f"{a.sport.upper()} {a.key[0]}"
    since = a.since or newest_day(props_p, games_p)
    prows, grows = read(props_p, since), read(games_p, since)
    md = render(title, prop_edges(prows, a.sport), game_edges(grows), a.sport, len(prows) + len(grows))
    try:                                              # ⭐ favorites for the whole day (all sports); last run is final
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        import favorites
        day = a.key[0] if a.sport != "nfl" else None
        md += "\n\n" + favorites.build(day)
    except Exception as e:
        print(f"(favorites skipped: {e})", file=sys.stderr)
    with open("/tmp/discord.md", "w") as f:
        f.write(md + "\n")
    print(md)


if __name__ == "__main__":
    main()
