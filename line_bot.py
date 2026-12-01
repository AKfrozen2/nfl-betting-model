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
SPORT = os.environ.get("SPORT", "nfl").lower()
NBA_ALIASES = [
    ("points rebounds assists", "pra"), ("pts+rebs+asts", "pra"), ("pts+reb+ast", "pra"), ("p+r+a", "pra"), ("pra", "pra"),
    ("points+rebounds", "pr"), ("pts+rebs", "pr"), ("pts+reb", "pr"), ("p+r", "pr"), ("pr", "pr"),
    ("points+assists", "pa"), ("pts+asts", "pa"), ("pts+ast", "pa"), ("p+a", "pa"), ("pa", "pa"),
    ("rebounds+assists", "ra"), ("rebs+asts", "ra"), ("reb+ast", "ra"), ("r+a", "ra"), ("ra", "ra"),
    ("blks+stls", "stocks"), ("stls+blks", "stocks"), ("stl+blk", "stocks"), ("blk+stl", "stocks"), ("stocks", "stocks"),
    ("3-pointers made", "threes"), ("3 pointers made", "threes"), ("3-pointers", "threes"), ("3pt made", "threes"),
    ("3ptm", "threes"), ("3pm", "threes"), ("threes", "threes"), ("3s", "threes"),
    ("points", "points"), ("pts", "points"), ("rebounds", "rebounds"), ("rebs", "rebounds"), ("reb", "rebounds"),
    ("assists", "assists"), ("asts", "assists"), ("ast", "assists"), ("steals", "steals"), ("stl", "steals"),
    ("blocks", "blocks"), ("blk", "blocks"), ("turnovers", "turnovers"), ("tos", "turnovers"), ("to", "turnovers"),
]
NBA_LABEL = dict(points="PTS", rebounds="REB", assists="AST", threes="3PM", pra="PRA", pr="P+R", pa="P+A", ra="R+A",
                 steals="STL", blocks="BLK", stocks="STL+BLK", turnovers="TO")
LABEL = dict(pass_yds="Pass yds", pass_tds="Pass TDs", pass_att="Pass att", completions="Completions", ints="INTs",
             rec_yds="Rec yds", receptions="Receptions", rush_yds="Rush yds", carries="Carries", targets="Targets",
             rush_rec_yds="Rush+Rec yds", tds="Total TDs")
TEAMS = {  # abbr: names people type
 "ARI": "arizona cardinals cards", "ATL": "atlanta falcons", "BAL": "baltimore ravens", "BUF": "buffalo bills",
 "CAR": "carolina panthers", "CHI": "chicago bears", "CIN": "cincinnati bengals cincy", "CLE": "cleveland browns",
 "DAL": "dallas cowboys", "DEN": "denver broncos", "DET": "detroit lions", "GB": "green bay packers gb pack",
 "HOU": "houston texans", "IND": "indianapolis colts indy", "JAX": "jacksonville jaguars jags jax", "KC": "kansas city chiefs kc",
 "LV": "las vegas raiders lv", "LAC": "los angeles chargers lac bolts", "LA": "los angeles rams lar", "MIA": "miami dolphins fins",
 "MIN": "minnesota vikings vikes", "NE": "new england patriots pats ne", "NO": "new orleans saints", "NYG": "new york giants nyg",
 "NYJ": "new york jets nyj", "PHI": "philadelphia eagles philly", "PIT": "pittsburgh steelers", "SF": "san francisco 49ers niners sf",
 "SEA": "seattle seahawks hawks", "TB": "tampa bay buccaneers bucs bucs tb", "TEN": "tennessee titans", "WAS": "washington commanders commies",
}
NBA_TEAMS = {  # ESPN abbreviations, as in the NBA projections
 "ATL": "atlanta hawks", "BOS": "boston celtics", "BKN": "brooklyn nets bkn", "CHA": "charlotte hornets cha", "CHI": "chicago bulls",
 "CLE": "cleveland cavaliers cavs", "DAL": "dallas mavericks mavs", "DEN": "denver nuggets", "DET": "detroit pistons",
 "GS": "golden state warriors gsw gs dubs", "HOU": "houston rockets", "IND": "indiana pacers", "LAC": "la clippers lac clips",
 "LAL": "la lakers lal lakers", "MEM": "memphis grizzlies grizz", "MIA": "miami heat", "MIL": "milwaukee bucks",
 "MIN": "minnesota timberwolves wolves twolves", "NO": "new orleans pelicans pels nop", "NY": "new york knicks nyk knicks",
 "OKC": "oklahoma city thunder okc", "ORL": "orlando magic", "PHI": "philadelphia 76ers sixers philly", "PHX": "phoenix suns phx",
 "POR": "portland trail blazers blazers", "SAC": "sacramento kings", "SA": "san antonio spurs sas", "TOR": "toronto raptors raps",
 "UTAH": "utah jazz uta", "WSH": "washington wizards wsh was wiz",
}
AMBIG = {"los", "angeles", "la", "trail", "golden", "state", "oklahoma", "antonio", "new", "york", "bay", "city", "las", "vegas", "san", "green", "kansas", "tampa", "england", "orleans"}


def team_lookup():
    m = {}
    for ab, names in (NBA_TEAMS if SPORT == "nba" else TEAMS).items():
        m[ab.lower()] = ab
        for w in names.split():
            if w not in AMBIG: m[w] = ab
    return m
TEAM_WORDS = team_lookup()


def teams_in(text):
    found = []
    for w in norm(text).replace(".", " ").split():
        ab = TEAM_WORDS.get(w)
        if ab and ab not in found: found.append(ab)
    return found


if SPORT == "nba":
    STAT_ALIASES, LABEL = NBA_ALIASES, NBA_LABEL

OVER = {"over", "o", "higher", "more", "high", "yes", "y"}
UNDER = {"under", "u", "lower", "less", "low", "no", "n"}


def norm(s): return re.sub(r"[^a-z0-9 +&.]", "", s.lower().replace("’", "'").replace("'", "")).strip(" .")


def stat_heading(line):
    """A line that is only a stat name (e.g. 'Pass yds' or 'Receiving yards:') sets the stat for the lines below it."""
    t = " " + re.sub(r"[:\-]+$", "", norm(line)).strip() + " "
    for phrase, key in STAT_ALIASES:                 # exact stat name first ("3pm" contains a digit but is a heading)
        if t.strip() == phrase: return key
    return None


ODDS_RE = re.compile(r"(?<![\w.])([+-]\d{3,4})(?!\.?\d)|(?<![\w.])(\d+(?:\.\d+)?)\s*x\b|\bx\s*(\d+(?:\.\d+)?)")


def _profit(m):
    if m.group(1):
        o = int(m.group(1)); return (o / 100 if o > 0 else 100 / abs(o)), m.group(1)
    x = float(m.group(2) or m.group(3)); return x - 1, f"{x:g}x"


def take_two_odds(line):
    """'O 44.5 1.83x / U 1.76x' style: two prices on one line -> (line_without_odds, (over_txt, over_profit), (under_txt, under_profit))."""
    ms = list(ODDS_RE.finditer(line.lower()))
    if len(ms) != 2: return None
    (p1, t1), (p2, t2) = _profit(ms[0]), _profit(ms[1])
    rest = line[:ms[0].start()] + " " + line[ms[0].end():ms[1].start()] + " " + line[ms[1].end():]
    return rest, (t1, p1), (t2, p2)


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
    two = take_two_odds(line)
    if two:
        line, over_px, under_px = two; odds_txt, profit = None, None
    else:
        over_px = under_px = None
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
    return dict(player_text=rest.strip(), stat=stat, line=value, pick=pick, odds=odds_txt, profit=profit,
                over_px=over_px, under_px=under_px)


def parse_game(line, ctx):
    two = take_two_odds(line)
    other_px = two[2] if two else None                     # second price = the other side (dog / under)
    if two: line = two[0] + f" {two[1][0]}" if two[1][0].endswith("x") or two[1][0][0] in "+-" else two[0]
    g = _parse_game(line, ctx)
    if g and other_px and not g.get("context"):
        g["odds2"], g["profit2"] = other_px
    return g


def _parse_game(line, ctx):
    """Game lines. Returns dict or None. ctx carries the matchup from a 'X favored over Y' line.
    Understands: 'Lions -4.5', 'DET +3', 'Lions favored over Bucs' then 'Spread 4.5', 'Lions ML', 'Lions to win',
    'Total 45.5 over', 'Lions Bucs over 45.5'."""
    line, odds_txt, profit = take_odds(line)
    low = norm(line).replace("–", "-")
    rawl = line.lower()
    tm = teams_in(low)
    words = set(low.split())
    low_nt = " ".join(w for w in low.split() if w.strip(".") not in TEAM_WORDS)   # numbers outside team names ("49ers")
    pick = "over" if words & {"over", "o", "higher"} else ("under" if words & {"under", "u", "lower"} else None)
    if ("favored" in words or " over " in f" {low} ") and len(tm) == 2 and not re.search(r"\d", low_nt):
        ctx.clear(); ctx.update(fav=tm[0], dog=tm[1]); return {"context": True}
    m_spread = re.search(r"(?:^|\s)spread\s*([+-]?\d+(?:\.\d+)?)", low_nt)
    if m_spread and not tm and ctx.get("fav"):
        return dict(kind="spread", team=ctx["fav"], line=-abs(float(m_spread.group(1))), opp=ctx["dog"], odds=odds_txt, profit=profit)
    m_tot = re.search(r"(?:total|o/u|ou)\s*(\d+(?:\.\d+)?)", low_nt) or (re.search(r"(\d{2}(?:\.\d+)?)", low_nt) if len(tm) == 2 and pick else None)
    if m_tot and (len(tm) == 2 or ctx.get("fav")):
        a, b = (tm if len(tm) == 2 else (ctx["fav"], ctx["dog"]))
        return dict(kind="total", team=a, opp=b, line=float(m_tot.group(1)), pick=pick, odds=odds_txt, profit=profit)
    if len(tm) == 1:
        if words & {"ml", "moneyline", "win", "wins", "outright"}:
            return dict(kind="ml", team=tm[0], odds=odds_txt, profit=profit)
        m = re.search(r"([+-]\d+(?:\.\d+)?)", rawl.replace("–", "-")) if not odds_txt else re.search(r"([+-]\d{1,2}(?:\.\d+)?)(?!\d)", rawl)
        if m and abs(float(m.group(1))) < 40:
            return dict(kind="spread", team=tm[0], line=float(m.group(1)), odds=odds_txt, profit=profit)
    return None


def price_game(g, G):
    """Find the game and return (win_prob_for_bet, lose_prob, description)."""
    game = next((x for x in G["games"].values() if g["team"] in (x["home"], x["away"])
                 and (not g.get("opp") or g["opp"] in (x["home"], x["away"]))), None)
    if not game: return None
    home = g["team"] == game["home"]
    mv, mc = game["margin"]; n = sum(mc)
    if g["kind"] in ("spread", "ml"):
        line = g.get("line", 0.0)
        sm = [(v if home else -v) for v in mv]                       # that team's margin
        win = sum(c for v, c in zip(sm, mc) if v + line > 0) / n
        lose = sum(c for v, c in zip(sm, mc) if v + line < 0) / n
        if g["kind"] == "ml":
            win = win + (1 - win - lose) / 2; lose = 1 - win
        exp = sum(v * c for v, c in zip(sm, mc)) / n
        return win, lose, game, exp
    tv, tc = game["total"]; n = sum(tc)
    over = sum(c for v, c in zip(tv, tc) if v > g["line"]) / n
    under = sum(c for v, c in zip(tv, tc) if v < g["line"]) / n
    exp = sum(v * c for v, c in zip(tv, tc)) / n
    return (over, under, game, exp) if g.get("pick") != "under" else (under, over, game, exp)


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


BIG_EV = 0.30   # Weeks 11-12: model edges above +30% won only 46% (-12% ROI) - usually news/role changes the model hasn't caught


def ev_mark(ev):
    return "⚠️" if ev > BIG_EV else ("✅" if ev > 0.05 else ("➖" if ev > -0.05 else "❌"))


def big_note(ev):
    return " · _too big to trust: check news / role change_" if ev > BIG_EV else ""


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
    cur = json.load(open("data/nba/current.json" if SPORT == "nba" else "data/props/current.json"))
    with gzip.open(cur["dist"], "rt") as f: D = json.load(f)
    if SPORT == "nba": D.setdefault("week", D.get("date"))
    players = D["players"]
    out_lines, rows, bad = [], [], []
    heading = None
    ctx, game_rows = {}, []
    G = None
    if SPORT == "nba" and D.get("games"):
        G = {"games": D["games"], "season": D["season"], "week": D["date"]}
    if SPORT != "nba" and os.path.exists("data/games/current.json"):
        gc = json.load(open("data/games/current.json"))
        with gzip.open(gc["dist"], "rt") as f: G = json.load(f)
    if "<!-- no-bot -->" in body: return ""
    for line in [l.strip() for l in body.splitlines() if l.strip() and "→" not in l]:   # skip bot output pasted back
        h = stat_heading(line)
        if h:
            heading = h; continue
        g = parse_game(line, ctx) if G else None
        if g and g.get("context"): continue
        if g:
            pr = price_game(g, G)
            if not pr:
                out_lines.append(f"❓ `{line}`: no game found for {g['team']} this week"); continue
            w, l_, game, exp = pr
            pct = round(max(w, l_) * 100); mark = "🟢" if pct >= 60 else ("🟡" if pct >= 55 else "⚪")
            other = game["away"] if g["team"] == game["home"] else game["home"]
            if g["kind"] == "spread":
                txt = f"**{g['team']} {g['line']:+g}** vs {other} → **{'COVER' if w > l_ else 'NO COVER'} {max(w, l_):.0%}** (model: {g['team']} by {exp:+.1f})"
            elif g["kind"] == "ml":
                txt = f"**{g['team']} to win** vs {other} → **{'YES' if w > l_ else 'NO'} {max(w, l_):.0%}** (model: {g['team']} by {exp:+.1f})"
            else:
                side = (g.get("pick") or "over")
                txt = (f"**{game['away']} @ {game['home']} total {g['line']:g}** → **{('OVER' if (w > l_) == (side == 'over') else 'UNDER')} "
                       f"{max(w, l_):.0%}** (model total {exp:.1f})")
            if g.get("profit") and g.get("profit2") is not None:     # both sides priced: show the better one
                ev1, ev2 = w * g["profit"] - l_, l_ * g["profit2"] - w
                if g["kind"] == "total":
                    s1, s2 = ("under", "over") if g.get("pick") == "under" else ("over", "under")
                else:
                    s1, s2 = (f"{g['team']} {g['line']:+g}" if g["kind"] == "spread" else g["team"]), \
                             (f"{other} {-g['line']:+g}" if g["kind"] == "spread" else other)
                best = (s1, g["odds"], ev1, w, g["profit"]) if ev1 >= ev2 else (s2, g["odds2"], ev2, l_, g["profit2"])
                txt += (f"  \n  ↳ {ev_mark(best[2])} best side: **{best[0]} at {best[1]}** (needs {1 / (1 + best[4]):.0%}, model {best[3]:.0%}) "
                        f"→ EV {best[2]:+.0%} per $1 · other side EV {(ev2 if best[2] == ev1 else ev1):+.0%}{big_note(best[2])}")
            elif g.get("profit"):
                ev = w * g["profit"] - l_; imp = 1 / (1 + g["profit"])
                txt += f"  \n  ↳ {ev_mark(ev)} at {g['odds']}: needs {imp:.0%}, model {w:.0%} → EV {ev:+.0%} per $1{big_note(ev)}"
            if SPORT == "nba":       # team model not validated against the market yet
                mark = "📋"; txt += "  \n  _NBA game lines are tracking only for now: logged and graded, not a betting signal._"
            out_lines.append(f"{mark} {txt}")
            game_rows.append(dict(logged_at=datetime.now(timezone.utc).isoformat(timespec="seconds"), season=G["season"], week=G["week"],
                                  kind=g["kind"], team=g["team"], home=game["home"], away=game["away"], line=g.get("line", ""),
                                  pick=g.get("pick") or "", p_win=round(w, 4), p_lose=round(l_, 4), odds=g.get("odds") or "",
                                  odds_other=g.get("odds2") or "", comment_id=comment_id))
            continue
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
        if p.get("over_px"):                                   # both sides priced: show the better one
            (ot, op), (ut, up) = p["over_px"], p["under_px"]
            ev_o, ev_u = o * op - u, u * up - o
            yes, no = ("yes", "no") if is_atd else ("over", "under")
            best = (yes, ot, ev_o, o, op) if ev_o >= ev_u else (no, ut, ev_u, u, up)
            price_txt = (f"  \n  ↳ {ev_mark(best[2])} best side: **{best[0]} at {best[1]}** (needs {1 / (1 + best[4]):.0%}, model {best[3]:.0%}) "
                         f"→ EV {best[2]:+.0%} per $1 · other side EV {(ev_u if best[0] in ('over', 'yes') else ev_o):+.0%}{big_note(best[2])}")
            p["odds"] = f"o{ot}/u{ut}"
        elif p["profit"]:
            side = p["pick"] or "over"                      # odds apply to the side you'd play (default: over / yes)
            pw, pl_ = (o, u) if side == "over" else (u, o)
            ev = pw * p["profit"] - pl_
            implied = 1 / (1 + p["profit"])
            price_txt = (f"  \n  ↳ {ev_mark(ev)} at {p['odds']} on {({'over': 'yes', 'under': 'no'}[side]) if is_atd else side}: "
                         f"needs {implied:.0%}, model {pw:.0%} → EV {ev:+.0%} per $1{big_note(ev)}")
        out_lines.append(f"{mark} **{pl['name']}** ({pl['team']}) {label} → {head}{mine}{price_txt}")
        rows.append(dict(logged_at=datetime.now(timezone.utc).isoformat(timespec="seconds"), season=D["season"], week=D["week"],
                         player_id=pid, player=pl["name"], team=pl["team"], stat=p["stat"], line=p["line"], pick=p["pick"] or "",
                         p_over=round(o, 4), p_under=round(u, 4), median=med, comment_id=comment_id, odds=p["odds"] or ""))
    if bad:
        out_lines.append("\n⚠️ Couldn't read: " + "; ".join(f"`{b}`" for b in bad) +
                         "\nFormat: `player stat line [over/under]`, e.g. " + ("`Tatum pts 26.5`" if SPORT == "nba" else "`Chase rec yds 84.5`") + ", or put a stat on its own line "
                         "with `player line` rows under it · odds optional (`+150`, `-130`, `2.5x`) · stats: " +
                         ("pts, reb, ast, 3pm, pra, pr, pa, ra, stl, blk, stocks, to" if SPORT == "nba" else
                          "pass yds, pass tds, completions, pass att, ints, rec yds, receptions, targets, rush yds, carries, rush+rec, tds"))
    if game_rows:
        os.makedirs("data/game_lines", exist_ok=True); os.makedirs("data/nba_game_lines", exist_ok=True)
        gp = (f"data/nba_game_lines/{G['week']}.csv" if SPORT == "nba" else f"data/game_lines/{G['season']}_wk{G['week']:02d}.csv")
        old = list(csv.DictReader(open(gp))) if os.path.exists(gp) else []
        fields = list(dict.fromkeys([*(old[0].keys() if old else []), *game_rows[0].keys()]))
        with open(gp, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, restval=""); w.writeheader(); w.writerows(old + game_rows)
        out_lines.append(f"_Logged {len(game_rows)} game line(s)._")
    if rows:
        os.makedirs("data/prop_lines", exist_ok=True); os.makedirs("data/nba_lines", exist_ok=True)
        path = (f"data/nba_lines/{D['date']}.csv" if SPORT == "nba" else f"data/prop_lines/{D['season']}_wk{D['week']:02d}.csv")
        old = list(csv.DictReader(open(path))) if os.path.exists(path) else []
        fields = list(dict.fromkeys([*(old[0].keys() if old else []), *rows[0].keys()]))
        with open(path, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, restval="")
            w.writeheader(); w.writerows(old + rows)
        when = f"{D['date']}" if SPORT == "nba" else f"Week {D['week']}"
        out_lines.append(f"\n_Logged {len(rows)} line(s) for {when} grading. 🟢 60%+ · 🟡 55–60% · ⚪ <55% · ⚠️ EV over +30%: usually missing news_")
        if SPORT == "nba":
            out_lines.append("_NBA: the model hasn't beaten Underdog's lines yet (−11% on its first 107 +EV picks). Treat these as projections, not bets._")
    return "\n".join(out_lines) if out_lines else "Nothing to check. Format: `Chase rec yds 84.5`"


if __name__ == "__main__":
    reply = main(os.environ.get("COMMENT_BODY", ""), os.environ.get("COMMENT_ID", ""), os.environ.get("COMMENT_AUTHOR", ""))
    open("/tmp/reply.md", "w").write(reply); print(reply)
