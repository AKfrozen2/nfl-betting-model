"""Shared pieces of the pre-game re-check (NBA: nba/recheck.py, NFL: nfl_recheck.py).

Logged lines are re-priced against the newest projections; only real changes are worth an alert:
a logged player who is no longer projected, or a line whose probability moved a lot or flipped sides.
Grading always stays on the price at logging time; the re-check is a second column, saved for later study.
"""
import os

import pandas as pd

from pricing import BIG_EV, CLEAR_EV, MARKET_WEIGHT, expected_value, market_blend, price_distribution, profit_from_text, two_sided_profits

MOVE_ALERT = 0.08          # smaller moves are within normal run-to-run noise for a re-projected player
FLIP_MIN_MOVE = 0.03       # a lean flipping 51% -> 49% isn't news; it has to move at least this much too
MAX_LISTED = 25            # keep the Discord post readable
MAX_OTHER = 12             # "moved but no edge either way": short section
GONE = "not projected"


def load_previous_recheck(path):
    """{(player_id, stat, line): p_over at the last re-check}, so repeat runs only alert on new movement."""
    if not os.path.exists(path):
        return {}
    prev = pd.read_csv(path, dtype={"player_id": str})
    return {(r.player_id, r.stat, r.line): r.p_over_now for r in prev.itertuples()}


def lean(p_over, p_under):
    return ("over", p_over) if p_over > p_under else ("under", p_under)


def best_ev(p_over, p_under, odds_txt):
    """(side, EV) of the better side at the logged prices; None when the line wasn't logged with both prices."""
    profits = two_sided_profits(odds_txt) if isinstance(odds_txt, str) else None
    if not profits or None in profits:
        return None
    ev_over = expected_value(p_over, p_under, profits[0])
    ev_under = expected_value(p_under, p_over, profits[1])
    return ("over", ev_over) if ev_over >= ev_under else ("under", ev_under)


def is_big_move(ref, p_over):
    flipped = (ref > 0.5) != (p_over > 0.5)
    return abs(p_over - ref) >= MOVE_ALERT or (flipped and abs(p_over - ref) >= FLIP_MIN_MOVE)


SHORT_SIDE = {"over": "O", "under": "U"}


def edge(p_over, p_under, odds_txt, pick="", w=MARKET_WEIGHT):
    """Same rule as the rundown / paper trades: market-adjusted chance of the better side at the logged price.
    -> dict(side, p, ev, mult, tag) with tag '⚠️' / '✅' / ''; None when the line has no usable price."""
    if not isinstance(odds_txt, str) or not odds_txt:
        return None
    both = two_sided_profits(odds_txt)
    if both and None not in both:
        o, u, _ = market_blend(p_over, p_under, both[0], both[1], w=w)
        cands = [("over", o, u, both[0]), ("under", u, o, both[1])]
    else:
        prof = profit_from_text(odds_txt)
        if prof is None:
            return None
        side = pick if pick in ("over", "under") else "over"
        if side == "over":
            o, u, _ = market_blend(p_over, p_under, prof, w=w); cands = [("over", o, u, prof)]
        else:
            u, o, _ = market_blend(p_under, p_over, prof, w=w); cands = [("under", u, o, prof)]
    side, pw, pl, prof = max(cands, key=lambda c: expected_value(c[1], c[2], c[3]))
    ev = expected_value(pw, pl, prof)
    return dict(side=side, p=pw / max(pw + pl, 1e-9), ev=ev, mult=prof + 1,
                tag="⚠️" if ev > BIG_EV else ("✅" if ev > CLEAR_EV else ""))


def change_text(r, e0, e1, label, bold=True):
    b = "**" if bold else ""
    flip = f" (was {e0['side']})" if e0["side"] != e1["side"] else ""
    return (f"- {b}{r.player}{b} ({r.team}) {label(r)} {b}{SHORT_SIDE[e1['side']]}{b} @{e1['mult']:g}x · "
            f"{e0['p']:.0%} → {e1['p']:.0%} · EV {e0['ev']:+.0%} → {b}{e1['ev']:+.0%}{b}{flip}")


def classify(e0, e1):
    """Where a re-priced line goes in the alert: in / out / held / warn / moved (or None: nothing to say)."""
    t0, t1 = e0["tag"], e1["tag"]
    if t1 == "⚠️":
        return "warn"
    if t1 == "✅":
        return "held" if t0 == "✅" and e0["side"] == e1["side"] else "in"
    return "out" if t0 else "moved"


def reprice(lines, players, prev_p, label, share_for=None):
    """lines: logged rows. players: {player_id: {"stats": {stat: [values, counts]}}}. label(row) -> 'PTS 24.5'.
    share_for(stat) -> learned market share (the same mix the bot showed).
    -> (rows to save, {(player, team): [labels]} newly not projected,
        {"in"|"out"|"held"|"warn"|"moved": [(sort key, text)]})."""
    rows, gone = [], {}
    ch = {k: [] for k in ("in", "out", "held", "warn", "moved")}
    for r in lines.itertuples():
        key = (r.player_id, r.stat, r.line)
        base = dict(player_id=r.player_id, player=r.player, team=r.team, stat=r.stat, line=r.line, p_over_logged=r.p_over)
        pl = players.get(r.player_id)
        if not pl or r.stat not in pl["stats"]:
            rows.append(dict(base, p_over_now=float("nan"), status=GONE))
            if key not in prev_p or pd.notna(prev_p[key]):              # not already reported as gone
                gone.setdefault((r.player, r.team), []).append(label(r))
            continue
        p_over, p_under, _ = price_distribution(pl["stats"][r.stat], r.line)
        rows.append(dict(base, p_over_now=round(p_over, 4), status=""))
        ref = prev_p.get(key, r.p_over)
        ref = r.p_over if pd.isna(ref) else ref                        # player came back: compare with the logged price
        push = max(0.0, 1 - r.p_over - r.p_under)
        w = share_for(r.stat) if share_for else MARKET_WEIGHT
        pick = getattr(r, "pick", "")
        pick = pick if isinstance(pick, str) else ""
        e0, e1 = edge(ref, max(0.0, 1 - ref - push), r.odds, pick, w), edge(p_over, p_under, r.odds, pick, w)
        if not e0 or not e1:
            continue
        kind = classify(e0, e1)
        if kind == "moved" and not is_big_move(ref, p_over):
            continue                                                    # moved a little, no edge either way: noise
        if kind == "warn" and e0["tag"] == "⚠️" and not is_big_move(ref, p_over):
            kind = "held"                                               # a standing ⚠️: listed with the held edges
        ch[kind].append((abs(e1["ev"] - e0["ev"]), change_text(r, e0, e1, label, bold=kind != "moved")))
    return rows, gone, ch


def has_news(gone, ch):
    """Held edges alone aren't news; anything that crossed the bar (or a player gone) is."""
    return bool(gone or ch["in"] or ch["out"] or ch["warn"] or ch["moved"])


def changes_section(ch):
    md = []
    srt = lambda xs: [t for _, t in sorted(xs, reverse=True)]
    if ch["in"]:
        md += [f"## ✅ New edge ({len(ch['in'])})"] + srt(ch["in"])[:MAX_LISTED] + [""]
    if ch["out"]:
        md += [f"## ❌ Dropped below the bar ({len(ch['out'])})"] + srt(ch["out"])[:MAX_LISTED] + [""]
    if ch["warn"]:
        md += [f"## ⚠️ EV over +30%, check the news first ({len(ch['warn'])})"] + srt(ch["warn"])[:MAX_LISTED] + [""]
    if ch["held"]:
        md += [f"## ✔️ Re-checked, still an edge ({len(ch['held'])})"] + srt(ch["held"])[:MAX_LISTED] + [""]
    if ch["moved"]:
        other = srt(ch["moved"])
        md += [f"## Moved, but no edge either way ({len(other)})"] + other[:MAX_OTHER]
        if len(other) > MAX_OTHER:
            md.append(f"- …and {len(other) - MAX_OTHER} more")
        md.append("")
    if not md:
        md = ["_No edges changed._", ""]
    return md


def gone_section(gone, heading):
    if not gone:
        return []
    return [heading] + [f"- **{p}** ({t}): {', '.join(v)}" for (p, t), v in gone.items()] + [""]
