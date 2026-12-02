"""Pre-tip re-check: after a later daily.py run (fresh ESPN injury list), re-price the lines already logged today.

Writes /tmp/nba_recheck.md ONLY when something moved enough to matter:
  - a logged player is no longer projected (ruled out / dropped from the rotation)
  - a line's probability moved 8+ points, or the model's side flipped
Saves every re-priced line to data/nba_lines_recheck/{date}.csv (the 'second column': grading stays on the logged price).
Repeat runs only alert on changes since the last re-check.

usage: python nba/recheck.py [/tmp/proj_before.csv]   (the projections file from before this run, for status changes)
"""
import gzip, json, os, sys
from datetime import datetime, timezone

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]          # nba/ modules + the repo-root pricing helpers
from nba_model import STAT_LABELS
from pricing import expected_value, price_distribution, two_sided_profits

MOVE_ALERT = 0.08          # smaller moves are within normal run-to-run noise for a re-projected player
FLIP_MIN_MOVE = 0.03       # a lean flipping 51% -> 49% isn't news; it has to move at least this much too
STATUS_MIN_MINUTES = 15    # status changes worth listing: players who'd matter to a teammate's line
MAX_LISTED = 25            # keep the Discord post readable
MT = "America/Denver"
RECHECK_DIR = "data/nba_lines_recheck"
OUT_MD = "/tmp/nba_recheck.md"
GONE = "not projected"


def load_todays_players(day):
    """Player distributions from this run, or None if today's run hasn't produced them."""
    cur = json.load(open("data/nba/current.json"))
    if cur.get("date") != str(day):
        return None
    with gzip.open(cur["dist"], "rt") as f:
        return json.load(f)["players"]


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
    profits = two_sided_profits(odds_txt)
    if not profits or None in profits:
        return None
    ev_over = expected_value(p_over, p_under, profits[0])
    ev_under = expected_value(p_under, p_over, profits[1])
    return ("over", ev_over) if ev_over >= ev_under else ("under", ev_under)


def is_big_move(ref, p_over):
    flipped = (ref > 0.5) != (p_over > 0.5)
    return abs(p_over - ref) >= MOVE_ALERT or (flipped and abs(p_over - ref) >= FLIP_MIN_MOVE)


def move_text(r, p_over, p_under):
    side0, p0 = lean(r.p_over, r.p_under)
    side1, p1 = lean(p_over, p_under)
    ev0, ev1 = best_ev(r.p_over, r.p_under, r.odds), best_ev(p_over, p_under, r.odds)
    ev = "" if ev0 is None else f" · best EV {ev0[1]:+.0%} → **{ev1[1]:+.0%}** ({ev1[0]})"
    return f"- **{r.player}** ({r.team}) {STAT_LABELS.get(r.stat, r.stat)} {r.line:g}: {side0} {p0:.0%} → **{side1} {p1:.0%}**{ev}"


def reprice(lines, players, prev_p):
    """-> (rows to save, {(player, team): [lines]} newly not projected, [(size of move, text)])."""
    rows, gone, moved = [], {}, []
    for r in lines.itertuples():
        key = (r.player_id, r.stat, r.line)
        base = dict(player_id=r.player_id, player=r.player, team=r.team, stat=r.stat, line=r.line, p_over_logged=r.p_over)
        pl = players.get(r.player_id)
        if not pl or r.stat not in pl["stats"]:
            rows.append(dict(base, p_over_now=float("nan"), status=GONE))
            if key not in prev_p or pd.notna(prev_p[key]):              # not already reported as gone
                gone.setdefault((r.player, r.team), []).append(f"{STAT_LABELS.get(r.stat, r.stat)} {r.line:g}")
            continue
        p_over, p_under, _ = price_distribution(pl["stats"][r.stat], r.line)
        rows.append(dict(base, p_over_now=round(p_over, 4), status=""))
        ref = prev_p.get(key, r.p_over)
        ref = r.p_over if pd.isna(ref) else ref                        # player came back: compare with the logged price
        if is_big_move(ref, p_over):
            moved.append((abs(p_over - ref), move_text(r, p_over, p_under)))
    return rows, gone, moved


def _status(df, pid, missing):
    s = df.status.get(pid) if pid in df.index else missing
    return s if isinstance(s, str) and s else "active"


def status_changes(before_path, day):
    """Injury-status changes since the morning run, for players who'd matter."""
    if not before_path or not os.path.exists(before_path):
        return []
    b = pd.read_csv(before_path, dtype={"pid": str}).set_index("pid")
    a = pd.read_csv(f"data/nba/{day}_projections.csv", dtype={"pid": str}).set_index("pid")
    out = []
    for pid in b.index.union(a.index):
        was, now = _status(b, pid, "not projected"), _status(a, pid, "OUT / not projected")
        row = b.loc[pid] if pid in b.index else a.loc[pid]
        if was != now and (row.proj_min or 0) >= STATUS_MIN_MINUTES:
            out.append(f"- {row['name']} ({row.team}): {was} → **{now}**")
    return out


def alert_markdown(changes, gone, moved):
    now = pd.Timestamp.now(tz=MT)
    md = [f"# 🔁 Pre-tip re-check · {now:%a %-I:%M%p} MT", "",
          "_Today's logged lines re-priced with the latest injury news. Grading still uses the price when you logged it._", ""]
    if changes:
        md += ["## Status changes"] + changes + [""]
    if gone:
        md += ["## No longer projected (likely out: don't play these)"]
        md += [f"- **{p}** ({t}): {', '.join(v)}" for (p, t), v in gone.items()] + [""]
    if moved:
        md += [f"## Lines that moved ({len(moved)})"] + [x for _, x in sorted(moved, reverse=True)[:MAX_LISTED]]
        if len(moved) > MAX_LISTED:
            md.append(f"- …and {len(moved) - MAX_LISTED} more")
        md.append("")
    return "\n".join(md)


def main(before_path=None):
    day = pd.Timestamp.now(tz=MT).date()
    lines_path = f"data/nba_lines/{day}.csv"
    if not os.path.exists(lines_path):
        print("no lines logged today; nothing to re-check"); return
    players = load_todays_players(day)
    if players is None:
        print("current.json isn't today's; skipping"); return
    lines = pd.read_csv(lines_path, dtype={"player_id": str}).drop_duplicates(["player_id", "stat", "line"], keep="last")
    out_path = f"{RECHECK_DIR}/{day}.csv"
    rows, gone, moved = reprice(lines, players, load_previous_recheck(out_path))

    os.makedirs(RECHECK_DIR, exist_ok=True)
    pd.DataFrame(rows).assign(checked_at=datetime.now(timezone.utc).isoformat(timespec="seconds")).to_csv(out_path, index=False)

    changes = status_changes(before_path, day)
    print(f"re-priced {len(rows)} lines · {len(gone)} players gone · {len(moved)} moved · {len(changes)} status changes")
    if not (gone or moved):
        print("nothing changed enough to alert"); return
    md = alert_markdown(changes, gone, moved)
    open(OUT_MD, "w").write(md)
    print(md)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
