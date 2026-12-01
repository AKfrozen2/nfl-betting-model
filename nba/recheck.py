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

MOVE = 0.08
LAB = dict(points="PTS", rebounds="REB", assists="AST", threes="3PM", pra="PRA", pr="P+R", pa="P+A", ra="R+A",
           steals="STL", blocks="BLK", stocks="STL+BLK", turnovers="TO")


def price(dist, line):
    v, c = dist; n = sum(c)
    return sum(ci for vi, ci in zip(v, c) if vi > line) / n, sum(ci for vi, ci in zip(v, c) if vi < line) / n


def odds(txt):
    """'o1.86x/u1.73x' -> (profit_over, profit_under) or (None, None)."""
    try:
        o, u = str(txt).split("/")
        return float(o[1:].rstrip("x")) - 1, float(u[1:].rstrip("x")) - 1
    except Exception:
        return None, None


def best(o, u, po, pu):
    """(side, ev) of the better side at the logged prices, or the model's lean if unpriced."""
    if po is None: return ("over" if o > u else "under"), None
    eo, eu = o * po - u, u * pu - o
    return ("over", eo) if eo >= eu else ("under", eu)


def main(before_path=None):
    day = pd.Timestamp.now(tz="America/Denver").date()
    lines_path = f"data/nba_lines/{day}.csv"
    if not os.path.exists(lines_path):
        print("no lines logged today; nothing to re-check"); return
    cur = json.load(open("data/nba/current.json"))
    if cur.get("date") != str(day):
        print("current.json isn't today's; skipping"); return
    D = json.load(gzip.open(cur["dist"], "rt"))
    P = D["players"]
    L = pd.read_csv(lines_path, dtype={"player_id": str})
    L = L.drop_duplicates(["player_id", "stat", "line"], keep="last")

    out_path = f"data/nba_lines_recheck/{day}.csv"
    prev = pd.read_csv(out_path, dtype={"player_id": str}) if os.path.exists(out_path) else None
    prev_p = {} if prev is None else {(r.player_id, r.stat, r.line): r.p_over_now for r in prev.itertuples()}

    rows, gone, moved = [], {}, []
    for r in L.itertuples():
        pl = P.get(r.player_id)
        key = (r.player_id, r.stat, r.line)
        if not pl or r.stat not in pl["stats"]:
            rows.append(dict(player_id=r.player_id, player=r.player, team=r.team, stat=r.stat, line=r.line,
                             p_over_logged=r.p_over, p_over_now=float("nan"), status="not projected"))
            if key not in prev_p or pd.notna(prev_p[key]):              # new since last re-check
                gone.setdefault((r.player, r.team), []).append(f"{LAB.get(r.stat, r.stat)} {r.line:g}")
            continue
        o, u = price(pl["stats"][r.stat], r.line)
        rows.append(dict(player_id=r.player_id, player=r.player, team=r.team, stat=r.stat, line=r.line,
                         p_over_logged=r.p_over, p_over_now=round(o, 4), status=""))
        ref = prev_p.get(key, r.p_over)
        ref = r.p_over if pd.isna(ref) else ref
        po, pu = odds(r.odds)
        s0, e0 = best(r.p_over, r.p_under, po, pu)
        s1, e1 = best(o, u, po, pu)
        flipped = ("over" if ref > 0.5 else "under") != ("over" if o > 0.5 else "under")
        if abs(o - ref) >= MOVE or (flipped and abs(o - ref) >= 0.03):
            l0, p0 = ("over", r.p_over) if r.p_over > r.p_under else ("under", r.p_under)
            l1, p1 = ("over", o) if o > u else ("under", u)
            ev = "" if e0 is None else f" · best EV {e0:+.0%} → **{e1:+.0%}** ({s1})"
            moved.append((abs(o - ref), f"- **{r.player}** ({r.team}) {LAB.get(r.stat, r.stat)} {r.line:g}: "
                                        f"{l0} {p0:.0%} → **{l1} {p1:.0%}**{ev}"))

    os.makedirs("data/nba_lines_recheck", exist_ok=True)
    pd.DataFrame(rows).assign(checked_at=datetime.now(timezone.utc).isoformat(timespec="seconds")).to_csv(out_path, index=False)

    # status changes since the morning run (players with logged lines or 15+ projected minutes)
    changes = []
    if before_path and os.path.exists(before_path):
        b = pd.read_csv(before_path, dtype={"pid": str}).set_index("pid")
        a = pd.read_csv(f"data/nba/{day}_projections.csv", dtype={"pid": str}).set_index("pid")
        for pid in b.index.union(a.index):
            sb = b.status.get(pid) if pid in b.index else "not projected"
            sa = a.status.get(pid) if pid in a.index else "OUT / not projected"
            sb = sb if isinstance(sb, str) and sb else "active"; sa = sa if isinstance(sa, str) and sa else "active"
            mins = (b.proj_min.get(pid) if pid in b.index else a.proj_min.get(pid)) or 0
            if sb != sa and mins >= 15:
                row = b.loc[pid] if pid in b.index else a.loc[pid]
                changes.append(f"- {row['name']} ({row.team}): {sb} → **{sa}**")

    print(f"re-priced {len(rows)} lines · {len(gone)} players gone · {len(moved)} moved · {len(changes)} status changes")
    if not (gone or moved):
        print("nothing changed enough to alert"); return
    now = pd.Timestamp.now(tz="America/Denver")
    md = [f"# 🔁 Pre-tip re-check · {now:%a %-I:%M%p} MT", "",
          "_Today's logged lines re-priced with the latest injury news. Grading still uses the price when you logged it._", ""]
    if changes: md += ["## Status changes"] + changes + [""]
    if gone:
        md += ["## No longer projected (likely out: don't play these)"]
        md += [f"- **{p}** ({t}): {', '.join(v)}" for (p, t), v in gone.items()] + [""]
    if moved:
        md += [f"## Lines that moved ({len(moved)})"] + [x for _, x in sorted(moved, reverse=True)[:25]]
        if len(moved) > 25: md.append(f"- …and {len(moved) - 25} more")
        md.append("")
    open("/tmp/nba_recheck.md", "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
