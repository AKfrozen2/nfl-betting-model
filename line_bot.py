"""Reply-to-issue line checker. Standard library only (runs in seconds).

Reply to the Saturday props issue with one line per prop, e.g.
    Chase rec yds 84.5
    Burrow pass yds 264.5 over
    Gibbs rush+rec 99.5 higher
The bot answers with the model's Over/Under % and logs the line to data/prop_lines/ for Tuesday grading.
"""
import csv, difflib, gzip, json, os, re, sys
from datetime import datetime, timezone

STAT_ALIASES = [  # longest phrases first
    ("rush+rec", "rush_rec_yds"), ("rush + rec", "rush_rec_yds"), ("rush and rec", "rush_rec_yds"), ("rush rec", "rush_rec_yds"),
    ("rush+rec yds", "rush_rec_yds"), ("rush & rec", "rush_rec_yds"),
    ("passing yards", "pass_yds"), ("pass yards", "pass_yds"), ("passing yds", "pass_yds"), ("pass yds", "pass_yds"),
    ("passing touchdowns", "pass_tds"), ("pass touchdowns", "pass_tds"), ("passtouchdowns", "pass_tds"), ("passing touchdown", "pass_tds"),
    ("pass touchdown", "pass_tds"), ("passing tds", "pass_tds"), ("pass tds", "pass_tds"), ("passing td", "pass_tds"), ("pass td", "pass_tds"),
    ("rushing touchdowns", "tds"), ("receiving touchdowns", "tds"), ("anytime touchdown", "tds"), ("anytime td", "tds"),
    ("touchdowns", "tds"), ("touchdown", "tds"), ("td", "tds"),
    ("rushing and receiving yards", "rush_rec_yds"), ("rush and rec yards", "rush_rec_yds"), ("rush + rec yds", "rush_rec_yds"),
    ("pass attempts", "pass_att"), ("pass att", "pass_att"), ("attempts", "pass_att"),
    ("completions", "completions"), ("comp", "completions"),
    ("interceptions", "ints"), ("ints", "ints"), ("int", "ints"),
    ("receiving yards", "rec_yds"), ("rec yards", "rec_yds"), ("receiving yds", "rec_yds"), ("rec yds", "rec_yds"),
    ("receptions", "receptions"), ("catches", "receptions"), ("rec", "receptions"),
    ("rushing yards", "rush_yds"), ("rush yards", "rush_yds"), ("rushing yds", "rush_yds"), ("rush yds", "rush_yds"),
    ("rush attempts", "carries"), ("rushing attempts", "carries"), ("carries", "carries"),
    ("targets", "targets"),
    ("total tds", "tds"), ("tds", "tds"),
]
LABEL = dict(pass_yds="Pass yds", pass_tds="Pass TDs", pass_att="Pass att", completions="Completions", ints="INTs",
             rec_yds="Rec yds", receptions="Receptions", rush_yds="Rush yds", carries="Carries", targets="Targets",
             rush_rec_yds="Rush+Rec yds", tds="Total TDs")
OVER = {"over", "o", "higher", "more", "high", "yes", "y"}
UNDER = {"under", "u", "lower", "less", "low", "no", "n"}


def norm(s): return re.sub(r"[^a-z0-9 +&.]", "", s.lower().replace("’", "'").replace("'", "")).strip(" .")


def stat_heading(line):
    """A line that is only a stat name (e.g. 'Pass yds' or 'Receiving yards:') sets the stat for the lines below it."""
    t = " " + re.sub(r"[:\-]+$", "", norm(line)).strip() + " "
    if re.search(r"\d", t): return None
    for phrase, key in STAT_ALIASES:
        if t.strip() == phrase: return key
    return None


ODDS_RE = re.compile(r"(?<![\w.])([+-]\d{3,4})(?!\.?\d)|(?<![\w.])(\d+(?:\.\d+)?)\s*x\b|\bx\s*(\d+(?:\.\d+)?)")


def take_odds(line):
    """Pull odds out of a line: American (+150 / -130) or a payout multiplier (2.5x). Returns (line_without_odds, odds_text, profit_per_1)."""
    m = ODDS_RE.search(line.lower())
    if not m: return line, None, None
    if m.group(1):
        o = int(m.group(1)); prof = o / 100 if o > 0 else 100 / abs(o); txt = m.group(1)
    else:
        x = float(m.group(2) or m.group(3)); prof = x - 1; txt = f"{x:g}x"
    return line[:m.start()] + " " + line[m.end():], txt, prof


def parse(line):
    line, odds_txt, profit = take_odds(line)
    raw = re.sub(r"([a-z])(\d)", r"\1 \2", norm(line))          # "yards39.5" -> "yards 39.5"
    m = re.search(r"(?:^|\s)([ou])?(\d+(?:\.\d+)?)\s*$", raw) or re.search(r"(?:^|\s)([ou])?(\d+(?:\.\d+)?)(?=\s|$)", raw)
    if m:
        value = float(m.group(2)); pick = {"o": "over", "u": "under"}.get(m.group(1))
        rest = (raw[:m.start()] + " " + raw[m.end():]).strip()
    else:
        value, pick, rest = None, None, raw          # no number: OK for TD lines (default 0.5)
    words = rest.split()
    for w in list(words):
        if w in OVER: pick = "over"; words.remove(w)
        elif w in UNDER: pick = "under"; words.remove(w)
    rest = " " + " ".join(words) + " "
    stat = None
    for phrase, key in STAT_ALIASES:
        if f" {phrase} " in rest:
            stat = key; rest = rest.replace(f" {phrase} ", " ", 1); break
    return dict(player_text=rest.strip(), stat=stat, line=value, pick=pick, odds=odds_txt, profit=profit)


def find_player(text, players):
    if not text: return []
    nm = lambda x: re.sub(r"\s+", " ", norm(x).replace(".", "")).strip()     # "D.J. Moore" == "DJ Moore"
    t = nm(text)
    names = {pid: nm(p["name"]) for pid, p in players.items()}
    exact = [pid for pid, n in names.items() if n == t]
    if exact: return exact
    words = t.split()
    if len(words) == 1:   # a single name means a last name first ("Chase" -> Ja'Marr Chase, not Chase Brown)
        last = [pid for pid, n in names.items() if n.split()[-1] == t]
        if last: return last
    contains = [pid for pid, n in names.items() if t in n]
    if contains: return contains
    # last name matches only count if the first name agrees too ("Mike Evans" must not become "Mitchell Evans")
    last = [pid for pid, n in names.items() if n.split()[-1] == words[-1]
            and (n.split()[0] == words[0] or n.split()[0].startswith(words[0]) or words[0].startswith(n.split()[0])
                 or difflib.SequenceMatcher(None, n.split()[0], words[0]).ratio() >= 0.8)]
    if last: return last
    if len(words) > 1: return []
    close = difflib.get_close_matches(t, list(names.values()), n=3, cutoff=0.75)
    return [pid for pid, n in names.items() if n in close]


def price(dist, line):
    v, c = dist; n = sum(c)
    over = sum(ci for vi, ci in zip(v, c) if vi > line) / n
    under = sum(ci for vi, ci in zip(v, c) if vi < line) / n
    acc, med = 0, v[-1]
    for vi, ci in zip(v, c):
        acc += ci
        if acc >= n / 2: med = vi; break
    return over, under, med


def main(body, comment_id="", author=""):
    cur = json.load(open("data/props/current.json"))
    with gzip.open(cur["dist"], "rt") as f: D = json.load(f)
    players = D["players"]
    out_lines, rows, bad = [], [], []
    heading = None
    if "<!-- no-bot -->" in body: return ""
    for line in [l.strip() for l in body.splitlines() if l.strip() and "→" not in l]:   # skip bot output pasted back
        h = stat_heading(line)
        if h:
            heading = h; continue
        p = parse(line)
        if p and not p["stat"] and heading:
            p["stat"] = heading                      # use the stat heading above this line
        if p and p["stat"] == "tds" and p["line"] is None:
            p["line"] = 0.5                          # anytime TD
        if not p or not p["stat"] or p["line"] is None:
            bad.append(line); continue
        hits = find_player(p["player_text"], players)
        if len(hits) != 1:
            names = ", ".join(players[h]["name"] for h in hits[:4])
            out_lines.append(f"❓ `{line}`: " + (f"which one? {names}" if hits else "not in this week's projections (inactive, on a bye, or check spelling)"))
            continue
        pid = hits[0]; pl = players[pid]
        dist = pl["stats"].get(p["stat"])
        if not dist:
            out_lines.append(f"❓ `{line}`: no {LABEL[p['stat']]} projection for {pl['name']}"); continue
        o, u, med = price(dist, p["line"])
        lean = "OVER" if o > u else "UNDER"
        conf = max(o, u); pct = round(conf * 100)
        mark = "🟢" if pct >= 60 else ("🟡" if pct >= 55 else "⚪")
        is_atd = p["stat"] == "tds" and p["line"] == 0.5
        shown_pick = {"over": "yes", "under": "no"}.get(p["pick"], p["pick"]) if is_atd else p["pick"]
        mine = f" · your pick: {shown_pick}" if p["pick"] else ""
        label = "Anytime TD" if is_atd else f"{LABEL[p['stat']]} {p['line']:g}"
        if p["stat"] == "tds" and p["line"] == 0.5:
            head = f"**{'YES' if o > u else 'NO'} {conf:.0%}** (scores {o:.0%})"
        else:
            head = f"**{lean} {conf:.0%}** (over {o:.0%} / under {u:.0%}, median {med:g})"
        price_txt = ""
        if p["profit"]:
            side = p["pick"] or "over"                      # odds apply to the side you'd play (default: over / yes)
            pw, pl_ = (o, u) if side == "over" else (u, o)
            ev = pw * p["profit"] - pl_
            implied = 1 / (1 + p["profit"])
            evmark = "✅" if ev > 0.05 else ("➖" if ev > -0.05 else "❌")
            price_txt = (f"  \n  ↳ {evmark} at {p['odds']} on {({'over': 'yes', 'under': 'no'}[side]) if is_atd else side}: "
                         f"needs {implied:.0%}, model {pw:.0%} → EV {ev:+.0%} per $1")
        out_lines.append(f"{mark} **{pl['name']}** ({pl['team']}) {label} → {head}{mine}{price_txt}")
        rows.append(dict(logged_at=datetime.now(timezone.utc).isoformat(timespec="seconds"), season=D["season"], week=D["week"],
                         player_id=pid, player=pl["name"], team=pl["team"], stat=p["stat"], line=p["line"], pick=p["pick"] or "",
                         p_over=round(o, 4), p_under=round(u, 4), median=med, comment_id=comment_id, odds=p["odds"] or ""))
    if bad:
        out_lines.append("\n⚠️ Couldn't read: " + "; ".join(f"`{b}`" for b in bad) +
                         "\nFormat: `player stat line [over/under]`, e.g. `Chase rec yds 84.5`, or put a stat on its own line "
                         "with `player line` rows under it · odds optional (`+150`, `-130`, `2.5x`) · stats: pass yds, pass tds, completions, "
                         "pass att, ints, rec yds, receptions, targets, rush yds, carries, rush+rec, tds")
    if rows:
        os.makedirs("data/prop_lines", exist_ok=True)
        path = f"data/prop_lines/{D['season']}_wk{D['week']:02d}.csv"
        old = list(csv.DictReader(open(path))) if os.path.exists(path) else []
        fields = list(dict.fromkeys([*(old[0].keys() if old else []), *rows[0].keys()]))
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, restval="")
            w.writeheader(); w.writerows(old + rows)
        out_lines.append(f"\n_Logged {len(rows)} line(s) for Week {D['week']} grading. 🟢 60%+ · 🟡 55–60% · ⚪ <55%_")
    return "\n".join(out_lines) if out_lines else "Nothing to check. Format: `Chase rec yds 84.5`"


if __name__ == "__main__":
    reply = main(os.environ.get("COMMENT_BODY", ""), os.environ.get("COMMENT_ID", ""), os.environ.get("COMMENT_AUTHOR", ""))
    open("/tmp/reply.md", "w").write(reply); print(reply)
