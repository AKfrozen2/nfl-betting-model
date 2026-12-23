"""Reply-to-issue line checker. Standard library only (runs in seconds).

Reply to the Saturday props issue with one line per prop, e.g.
    Chase rec yds 84.5
    Burrow pass yds 264.5 over
    Gibbs rush+rec 99.5 higher
The bot answers with the model's Over/Under % and logs the line to data/prop_lines/ for Tuesday grading.
"""
import difflib, gzip, json, math, os, re, sys
from datetime import datetime, timezone

import compact
import external_proj
from pricing import (MARKET_WEIGHT, profit_from_text, BIG_EV, CLEAR_EV, kelly_stake, market_blend, american_profit, append_csv_rows, big_ev_note, break_even, confidence_mark, ev_mark,
                     expected_value, price_distribution)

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
NHL_ALIASES = [
    ("shots on goal", "sog"), ("shots on goals", "sog"), ("sog", "sog"), ("shots", "sog"),
    ("anytime goalscorer", "goals"), ("anytime goal scorer", "goals"), ("anytime goal", "goals"), ("goalscorer", "goals"),
    ("goal scorer", "goals"), ("goals", "goals"),
    ("goalie saves", "saves"), ("saves", "saves"),
    ("points", "points"), ("pts", "points"), ("assists", "assists"), ("asts", "assists"), ("ast", "assists"),
]
NHL_LABEL = dict(sog="SOG", goals="Goals", saves="Saves", points="PTS", assists="AST")
NHL_TEAMS = {  # NHL API abbreviations, as in the NHL projections
 "ANA": "anaheim ducks", "BOS": "boston bruins", "BUF": "buffalo sabres", "CGY": "calgary flames", "CAR": "carolina hurricanes canes",
 "CHI": "chicago blackhawks hawks", "COL": "colorado avalanche avs", "CBJ": "columbus blue jackets cbj jackets", "DAL": "dallas stars",
 "DET": "detroit red wings wings", "EDM": "edmonton oilers", "FLA": "florida panthers", "LAK": "la kings lak", "MIN": "minnesota wild",
 "MTL": "montreal canadiens habs mon", "NSH": "nashville predators preds nas", "NJD": "new jersey devils njd nj devils",
 "NYI": "ny islanders nyi isles", "NYR": "ny rangers nyr", "OTT": "ottawa senators sens", "PHI": "philadelphia flyers philly",
 "PIT": "pittsburgh penguins pens", "SJS": "san jose sharks sjs sj", "SEA": "seattle kraken", "STL": "st louis blues stl",
 "TBL": "tampa bay lightning tbl tb bolts", "TOR": "toronto maple leafs leafs", "UTA": "utah mammoth uta utah", "VAN": "vancouver canucks",
 "VGK": "vegas golden knights vgk knights", "WSH": "washington capitals caps wsh was", "WPG": "winnipeg jets wpg",
}
DAILY = SPORT in ("nba", "nhl")      # one slate per date; tracking-only sports
ANYTIME_STAT = "goals" if SPORT == "nhl" else "tds"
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
    for ab, names in {"nba": NBA_TEAMS, "nhl": NHL_TEAMS}.get(SPORT, TEAMS).items():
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
elif SPORT == "nhl":
    STAT_ALIASES, LABEL = NHL_ALIASES, NHL_LABEL

OVER = {"over", "o", "higher", "more", "high", "yes", "y"}
UNDER = {"under", "u", "lower", "less", "low", "no", "n"}


def _deaccent(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def norm(s): return re.sub(r"[^a-z0-9 +&.]", "", _deaccent(s).lower().replace("’", "'").replace("'", "")).strip(" .")


def stat_heading(line):
    """A line that is only a stat name (e.g. 'Pass yds' or 'Receiving yards:') sets the stat for the lines below it."""
    t = " " + re.sub(r"[:\-]+$", "", norm(line)).strip() + " "
    t = re.sub(r"\s*\+\s*", "+", t)              # "Pts + Rebs + Asts" -> "pts+rebs+asts"
    for phrase, key in STAT_ALIASES:                 # exact stat name first ("3pm" contains a digit but is a heading)
        if t.strip() in (phrase, norm(phrase)): return key   # norm drops "-" ("3-pointers" -> "3pointers")
    return None


ODDS_RE = re.compile(r"(?<![\w.])([+-]\d{3,4})(?!\.?\d)|(?<![\w.])(\d+(?:\.\d+)?)\s*x\b|\bx\s*(\d+(?:\.\d+)?)")
MAX_SPREAD = 40            # a signed number this big is odds or a total, not a point spread
ANYTIME_TD_LINE = 0.5      # a TD prop with no number is "anytime TD"
SKIP_MARKER = "<!-- no-bot -->"
DISCORD_MD = "/tmp/discord.md"
BOT_ARROW = "→"            # lines containing it are the bot's own replies pasted back
NBA_GAME_NOTE = f"  \n  _{SPORT.upper()} game lines: ✅ edges are paper trades (logged and graded)._"
NBA_PROPS_NOTE = (f"_📋 {SPORT.upper()} props are paper trades: the model alone hasn't beaten Underdog's prices, so % and EV are **market-adjusted**: "
                  "a mix of the model and Underdog's no-vig price, weighted per stat by which has forecast better lately. "
                  "Logged and graded both ways until an edge shows._")


def _profit(m):
    """ODDS_RE match -> (profit per $1, odds text as shown)."""
    if m.group(1):
        return american_profit(int(m.group(1))), m.group(1)
    x = float(m.group(2) or m.group(3))
    return x - 1, f"{x:g}x"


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
    profit, txt = _profit(m)
    return line[:m.start()] + " " + line[m.end():], txt, profit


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
        hit = next((ph for ph in (phrase, norm(phrase)) if f" {ph} " in rest), None)
        if hit:
            stat = key; rest = rest.replace(f" {hit} ", " ", 1); break
    return dict(player_text=rest.strip(), stat=stat, line=value, pick=pick, odds=odds_txt, profit=profit,
                over_px=over_px, under_px=under_px)


def parse_game(line, ctx):
    two = take_two_odds(line)
    other_px = two[2] if two else None                     # second price = the other side (dog / under)
    if two:
        # put the first price back so _parse_game reads it as this side's odds
        first_txt = two[1][0]
        line = (two[0] + f" {first_txt}") if first_txt.endswith("x") or first_txt[0] in "+-" else two[0]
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
        if m and abs(float(m.group(1))) < MAX_SPREAD:
            return dict(kind="spread", team=tm[0], line=float(m.group(1)), odds=odds_txt, profit=profit)
    return None


def price_game(g, G):
    """Find the game and return (p_bet_wins, p_bet_loses, game, expected margin or total), or None if no such game."""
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
        if g["kind"] == "ml":                                        # no ties in the result: split simulated ties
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
    # whole words only: "t johnson" must not match "emmet(t johnson)", "r sanders" not "shedeu(r sanders)"
    contains = [pid for pid, n in names.items() if re.search(r"(?:^|\s)" + re.escape(t) + r"(?:\s|$)", n)]
    if contains: return contains
    # last name matches only count if the first name agrees too ("Mike Evans" must not become "Mitchell Evans")
    SUFFIX = {"jr", "sr", "ii", "iii", "iv"}                     # "M. Brown Jr.": the last name is Brown, not Jr.
    core = lambda ws: [w for w in ws if w not in SUFFIX] or ws
    words = core(words)
    last = [pid for pid, n in names.items() if core(n.split())[-1] == words[-1]
            and (n.split()[0] == words[0] or n.split()[0].startswith(words[0]) or words[0].startswith(n.split()[0])
                 or difflib.SequenceMatcher(None, n.split()[0], words[0]).ratio() >= 0.8)]
    if last: return last
    if len(words) > 1: return []
    close = difflib.get_close_matches(t, list(names.values()), n=3, cutoff=0.75)
    return [pid for pid, n in names.items() if n in close]


# ---------- pricing text (shared by game lines and props)

def stake_for(ev, p_win, p_lose, profit):
    """Suggested stake (share of bankroll) for NFL props with a believable edge; 0 otherwise. NBA props are tracking only."""
    if SPORT != "nfl" or not (CLEAR_EV < ev <= BIG_EV):
        return 0.0
    return kelly_stake(p_win, p_lose, profit)


def stake_text(st):
    return f" · **stake {st:.1%} of bankroll**" if st > 0 else ""


def best_of_two(side_a, side_b, stake=False):
    """Both sides priced: show the better one. Each side is (label, odds_text, p_win, p_lose, profit); ties go to side_a.
    -> (text, suggested stake)."""
    ev_a, ev_b = (expected_value(p_win, p_lose, profit) for _, _, p_win, p_lose, profit in (side_a, side_b))
    (label, odds_txt, p_win, p_lose, profit), ev, other_ev = (side_a, ev_a, ev_b) if ev_a >= ev_b else (side_b, ev_b, ev_a)
    st = stake_for(ev, p_win, p_lose, profit) if stake else 0.0
    text = (f"  \n  ↳ {ev_mark(ev)} best side: **{label} at {odds_txt}** (needs {break_even(profit):.0%}, model {p_win:.0%}) "
            f"→ EV {ev:+.0%} per $1 · other side EV {other_ev:+.0%}{big_ev_note(ev)}{stake_text(st)}")
    return (text, st) if stake else text


def one_price_text(odds_txt, profit, p_win, p_lose, side_txt="", stake=False):
    """One price given: EV for the side it applies to. stake=True -> (text, suggested stake)."""
    ev = expected_value(p_win, p_lose, profit)
    st = stake_for(ev, p_win, p_lose, profit) if stake else 0.0
    text = (f"  \n  ↳ {ev_mark(ev)} at {odds_txt}{side_txt}: needs {break_even(profit):.0%}, model {p_win:.0%} "
            f"→ EV {ev:+.0%} per $1{big_ev_note(ev)}{stake_text(st)}")
    return (text, st) if stake else text


# ---------- game lines

def describe_game(g, w, l_, game, exp, other):
    conf = max(w, l_)
    if g["kind"] == "spread":
        return f"**{g['team']} {g['line']:+g}** vs {other} → **{'COVER' if w > l_ else 'NO COVER'} {conf:.0%}** (model: {g['team']} by {exp:+.1f})"
    if g["kind"] == "ml":
        return f"**{g['team']} to win** vs {other} → **{'YES' if w > l_ else 'NO'} {conf:.0%}** (model: {g['team']} by {exp:+.1f})"
    side = g.get("pick") or "over"
    lean = "OVER" if (w > l_) == (side == "over") else "UNDER"
    return f"**{game['away']} @ {game['home']} total {g['line']:g}** → **{lean} {conf:.0%}** (model total {exp:.1f})"


def game_side_labels(g, other):
    if g["kind"] == "total":
        return ("under", "over") if g.get("pick") == "under" else ("over", "under")
    if g["kind"] == "spread":
        return f"{g['team']} {g['line']:+g}", f"{other} {-g['line']:+g}"
    return g["team"], other


def game_price_text(g, w, l_, other):
    if g.get("profit") and g.get("profit2") is not None:
        label_a, label_b = game_side_labels(g, other)
        return best_of_two((label_a, g["odds"], w, l_, g["profit"]), (label_b, g["odds2"], l_, w, g["profit2"]))
    if g.get("profit"):
        return one_price_text(g["odds"], g["profit"], w, l_)
    return ""


NFL_GAME_MARKET = 0.75     # share of Underdog's price in NFL game lines. 198 graded lines with both prices, through Week 15: the more
                           # market in the mix the smaller the error, on moneylines, spreads and totals alike.
ML_PRICES = {}             # team -> moneyline profit in this batch, so both sides' prices can be de-vigged together


def blend_game(g, w, l_, other):
    """NFL only: (win, lose) mixed with Underdog's no-vig price, and the note for the reply. Others: unchanged."""
    a = profit_from_text(g["odds"]) if g.get("odds") else None
    if SPORT != "nfl" or not a:
        return w, l_, ""
    b = profit_from_text(g["odds2"]) if g.get("odds2") else ML_PRICES.get(other) if g["kind"] == "ml" else None
    bw, bl, mkt = market_blend(w, l_, a, b, w=NFL_GAME_MARKET)
    return bw, bl, (f"  \n  ↳ model {w / max(w + l_, 1e-9):.0%} · Underdog {mkt:.0%} → {bw / max(bw + bl, 1e-9):.0%} "
                    f"({NFL_GAME_MARKET:.0%} market)")


def check_game_line(line, g, G, comment_id):
    """-> (reply line, log row or None)."""
    priced = price_game(g, G)
    if not priced:
        return f"❓ `{line}`: no game found for {g['team']} this week", None
    w, l_, game, exp = priced
    other = game["away"] if g["team"] == game["home"] else game["home"]
    w_raw, l_raw = w, l_
    w, l_, note = blend_game(g, w, l_, other)
    mark = confidence_mark(max(w, l_))
    txt = describe_game(g, w, l_, game, exp, other) + note + game_price_text(g, w, l_, other)
    if DAILY:                # team model not validated against the market yet
        mark = "📋"; txt += NBA_GAME_NOTE
    row = dict(logged_at=now_utc(), season=G["season"], week=G["week"], kind=g["kind"], team=g["team"], home=game["home"],
               away=game["away"], line=g.get("line", ""), pick=g.get("pick") or "", p_win=round(w, 4), p_lose=round(l_, 4),
               odds=g.get("odds") or "", odds_other=g.get("odds2") or "", comment_id=comment_id)
    if SPORT == "nfl":
        row.update(p_win_raw=round(w_raw, 4), p_lose_raw=round(l_raw, 4))      # the model's own, before the price
    try:                                       # paper-only alternative models (shadow.py); never shown in the reply
        from shadow import shadow_json
        row["shadow"] = shadow_json("game", row)
    except Exception:
        row["shadow"] = ""
    return f"{mark} {txt}", row


# ---------- player props

def read_prop(line, heading):
    """Parse a prop line, taking the stat from the heading above it if the line has none. None if unreadable."""
    p = parse(line)
    if not p["stat"] and heading:
        p["stat"] = heading
    if p["stat"] == ANYTIME_STAT and p["line"] is None:
        p["line"] = ANYTIME_TD_LINE
    return p if p["stat"] and p["line"] is not None else None


def prop_headline(o, u, med, is_atd):
    conf = max(o, u)
    if is_atd:
        return f"**{'YES' if o > u else 'NO'} {conf:.0%}** (scores {o:.0%})"
    return f"**{'OVER' if o > u else 'UNDER'} {conf:.0%}** (over {o:.0%} / under {u:.0%}, median {med:g})"


def prop_price_text(p, o, u, is_atd):
    """-> (text, odds as logged, suggested stake). Stakes only for NFL props (market-adjusted chances)."""
    yes, no = ("yes", "no") if is_atd else ("over", "under")
    stake = True
    if p.get("over_px"):
        (ot, op), (ut, up) = p["over_px"], p["under_px"]
        text, st = best_of_two((yes, ot, o, u, op), (no, ut, u, o, up), stake=True)
        return text, f"o{ot}/u{ut}", (st if stake else 0.0)
    if p["profit"]:
        side = p["pick"] or "over"                      # odds apply to the side you'd play (default: over / yes)
        p_win, p_lose = (o, u) if side == "over" else (u, o)
        text, st = one_price_text(p["odds"], p["profit"], p_win, p_lose, f" on {yes if side == 'over' else no}", stake=True)
        return text, p["odds"], (st if stake else 0.0)
    return "", p["odds"], 0.0


def outside_text(cons, pid, stat, is_atd):
    """-> (reply text, consensus value or '') from other sites' projections (NFL only for now)."""
    hit = cons.get((pid, stat))
    if not hit:
        return "", ""
    avg, by_source = hit
    if is_atd:                                   # sources give expected TDs; P(1+) for a Poisson count
        p_score = 1 - math.exp(-avg)
        return f"\n  ↳ others: scores {p_score:.0%} ({', '.join(f'{k} {v:.2f} TDs' for k, v in by_source.items())})", round(p_score, 3)
    parts = ", ".join(f"{k} {v:.1f}" for k, v in by_source.items())
    return f"\n  ↳ others: avg **{avg:.1f}** ({parts})", round(avg, 1)


def nba_market_share(stat):
    """Learned market share for this stat. NBA and NFL each have their own file; NFL falls back to its all-stat share.
    NHL: a flat 50/50 until it has enough graded lines to learn its own; saves 75% (its confident saves calls missed)."""
    if SPORT == "nhl":
        return 0.75 if stat == "saves" else MARKET_WEIGHT
    try:
        sys.path.insert(0, "nba")
        from market_weights import share_for, NFL_WEIGHTS_FILE
        return share_for(stat, path=NFL_WEIGHTS_FILE) if SPORT == "nfl" else share_for(stat)
    except Exception:
        return MARKET_WEIGHT


def check_prop_line(line, p, D, comment_id, cons=None):
    """-> (reply line, log row or None)."""
    players = D["players"]
    hits = find_player(p["player_text"], players)
    if len(hits) != 1:
        names = ", ".join(players[h]["name"] for h in hits[:4])
        return f"❓ `{line}`: " + (f"which one? {names}" if hits else "not in this week's projections (inactive, on a bye, or check spelling)"), None
    pid = hits[0]; pl = players[pid]
    dist = pl["stats"].get(p["stat"])
    if not dist:
        return f"❓ `{line}`: no {LABEL[p['stat']]} projection for {pl['name']}", None
    o, u, med = price_distribution(dist, p["line"])
    is_atd = p["stat"] == ANYTIME_STAT and p["line"] == ANYTIME_TD_LINE
    shown_pick = {"over": "yes", "under": "no"}.get(p["pick"], p["pick"]) if is_atd else p["pick"]
    mine = f" · your pick: {shown_pick}" if p["pick"] else ""
    label = ("Anytime goal" if SPORT == "nhl" else "Anytime TD") if is_atd else f"{LABEL[p['stat']]} {p['line']:g}"
    if pl.get("p_start") is not None:          # NHL goalie: saves are priced as if he starts (a no-start voids the prop)
        label += f" (if he starts · model start chance {pl['p_start']:.0%})"
    adj = ""
    o_raw, u_raw = o, u
    if p.get("over_px") or p["profit"]:                          # lean on the market (learned per stat)
        w = nba_market_share(p["stat"])                # nba/market_weights.py (NFL: data/nfl_market_weights.json)
        if p.get("over_px"):
            o, u, mkt = market_blend(o, u, p["over_px"][1], p["under_px"][1], w=w)
        elif (p["pick"] or "over") == "over":
            o, u, mkt = market_blend(o, u, p["profit"], w=w)
        else:                                          # one price, for the under
            u, o, mkt_u = market_blend(u, o, p["profit"], w=w); mkt = 1 - mkt_u
        adj = (f"  \n  ↳ model over {o_raw / max(o_raw + u_raw, 1e-9):.0%} · Underdog {mkt:.0%} → adjusted over "
               f"{o / max(o + u, 1e-9):.0%} ({w:.0%} market)")
    price_txt, odds_logged, stake = prop_price_text(p, o, u, is_atd)
    others, cons_val = outside_text(cons or {}, pid, p["stat"], is_atd)
    reply = f"{confidence_mark(max(o, u))} **{pl['name']}** ({pl['team']}) {label} → {prop_headline(o, u, med, is_atd)}{mine}{adj}{price_txt}{others}"
    row = dict(logged_at=now_utc(), season=D["season"], week=D["week"], player_id=pid, player=pl["name"], team=pl["team"],
               stat=p["stat"], line=p["line"], pick=p["pick"] or "", p_over=round(o_raw, 4), p_under=round(u_raw, 4), median=med,
               comment_id=comment_id, odds=odds_logged or "", consensus=cons_val)
    row.update(p_over_adj=round(o, 4) if adj else "", p_under_adj=round(u, 4) if adj else "",   # model's own stay in p_over/p_under
               stake=round(stake, 4) if stake else "")
    if p["stat"] in pl.get("dvp", {}):      # paper-only: defense vs. position. Logged before the price is mixed in (and
        # graded against the model's own chance): at 60-93% market the two would look the same
        o2, u2, _ = price_distribution(pl["dvp"][p["stat"]], p["line"])
        row["shadow"] = json.dumps({f"{SPORT}_dvp": [round(o2, 4), round(u2, 4)]}, separators=(",", ":"))
    if SPORT == "nfl":                         # paper-only alternative models (shadow.py); never shown in the reply
        try:
            from shadow import shadow_json
            both = {**json.loads(row.get("shadow") or "{}"), **json.loads(shadow_json("nfl_prop", row) or "{}")}
            row["shadow"] = json.dumps(both, separators=(",", ":")) if both else ""
        except Exception:
            row.setdefault("shadow", "")
    return reply, row


# ---------- input / output

def now_utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_dists():
    """-> (player distributions, game distributions or None)."""
    cur = json.load(open({"nba": "data/nba/current.json", "nhl": "data/nhl/current.json"}.get(SPORT, "data/props/current.json")))
    with gzip.open(cur["dist"], "rt") as f: D = json.load(f)
    if DAILY:
        D.setdefault("week", D.get("date"))
        G = {"games": D["games"], "season": D["season"], "week": D["date"]} if D.get("games") else None
    elif os.path.exists("data/games/current.json"):
        gc = json.load(open("data/games/current.json"))
        with gzip.open(gc["dist"], "rt") as f: G = json.load(f)
    else:
        G = None
    return D, G


def unreadable_help(bad):
    example = {"nba": "`Tatum pts 26.5`", "nhl": "`McDavid sog 3.5`"}.get(SPORT, "`Chase rec yds 84.5`")
    stats = {"nba": "pts, reb, ast, 3pm, pra, pr, pa, ra, stl, blk, stocks, to",
             "nhl": "sog, goals (no number = anytime goal), pts, ast, saves"}.get(
             SPORT, "pass yds, pass tds, completions, pass att, ints, rec yds, receptions, targets, rush yds, carries, rush+rec, tds")
    return ("\n⚠️ Couldn't read: " + "; ".join(f"`{b}`" for b in bad) +
            f"\nFormat: `player stat line [over/under]`, e.g. {example}, or put a stat on its own line "
            f"with `player line` rows under it · odds optional (`+150`, `-130`, `2.5x`) · stats: {stats}")


def game_log_path(G):
    return f"data/{SPORT}_game_lines/{G['week']}.csv" if DAILY else f"data/game_lines/{G['season']}_wk{G['week']:02d}.csv"


def prop_log_path(D):
    return f"data/{SPORT}_lines/{D['date']}.csv" if DAILY else f"data/prop_lines/{D['season']}_wk{D['week']:02d}.csv"


def _flag_star_out(D, rows):
    """Shadow model input: mark NBA prop rows whose team has a projected star with no line today (shadow.py)."""
    try:
        import pandas as pd
        from shadow import nba_star_out, shadow_json
        pf = f"data/nba/{D['date']}_projections.csv"
        path = prop_log_path(D)
        before = list(pd.read_csv(path).player) if os.path.exists(path) else []
        out = nba_star_out(pd.read_csv(pf), before + [r["player"] for r in rows]) if os.path.exists(pf) else {}
        for r in rows:
            r["star_out"] = 1 if r["team"] in out else ""
            both = {**json.loads(r.get("shadow") or "{}"), **(json.loads(shadow_json("nba_prop", r) or "{}") if r["star_out"] else {})}
            r["shadow"] = json.dumps(both, separators=(",", ":")) if both else ""
    except Exception as e:
        print(f"shadow flag skipped: {e}", file=sys.stderr)


NHL_LEAGUE_SV = 0.8915          # 2026-27 league save rate (saves / shots against), refreshed when goalie data loads


def _nhl_goalie_shadow(game_rows, prop_rows, D, G):
    """Paper-only: add the 'nhl_goalie' shadow to NHL game rows (see shadow.nhl_goalie_shadow)."""
    try:
        import shadow
        import pandas as pd
        proj = pd.read_csv(f"data/nhl/{D['date']}_projections.csv")
        gk = proj[proj.pos == "G"]
        goalies = {t: list(zip(s.player_id.astype(str), s.p_start, s.sv_rate)) for t, s in gk.groupby("team")}
        listed = {str(r["player_id"]) for r in prop_rows if r.get("stat") == "saves"}
        path = prop_log_path(D)
        if os.path.exists(path):
            old = pd.read_csv(path, dtype={"player_id": str})
            listed |= set(old.loc[old.stat == "saves", "player_id"])
        lg = NHL_LEAGUE_SV
        gpath = "data/nhl/goalies_20262027.csv.gz"
        if os.path.exists(gpath):
            gg = pd.read_csv(gpath)
            if gg.shots_against.sum() > 0: lg = gg.saves.sum() / gg.shots_against.sum()
        mus = {(g["home"], g["away"]): (g["proj_home"], g["proj_away"]) for g in G["games"].values()}
        shadow.nhl_goalie_shadow(game_rows, goalies, listed, lg, mus)
    except Exception as e:
        print(f"nhl goalie shadow skipped: {e}", file=sys.stderr)


def main(body, comment_id="", author=""):
    if SKIP_MARKER in body: return ""
    D, G = load_dists()
    cons = external_proj.consensus("nfl", D["season"], D["week"]) if SPORT == "nfl" else {}
    out_lines, prop_rows, game_rows, bad = [], [], [], []
    heading, ctx = None, {}
    ML_PRICES.clear()
    if SPORT == "nfl" and G:
        pre = {}
        for l in body.splitlines():
            g = parse_game(l.strip(), pre) if l.strip() and BOT_ARROW not in l else None
            if g and g.get("kind") == "ml" and g.get("odds"):
                ML_PRICES[g["team"]] = profit_from_text(g["odds"])
    for line in [l.strip() for l in body.splitlines() if l.strip() and BOT_ARROW not in l]:
        h = stat_heading(line)
        if h:
            heading = h; continue
        g = parse_game(line, ctx) if G else None
        if g and g.get("context"): continue
        if g:
            reply, row = check_game_line(line, g, G, comment_id)
            rows = game_rows
        else:
            p = read_prop(line, heading)
            if not p:
                bad.append(line); continue
            reply, row = check_prop_line(line, p, D, comment_id, cons)
            rows = prop_rows
        out_lines.append(reply)
        if row: rows.append(row)
    if bad:
        out_lines.append(unreadable_help(bad))
    if prop_rows and SPORT == "nba":
        _flag_star_out(D, prop_rows)
    if game_rows and SPORT == "nba":
        try:
            import shadow
            shadow.nba_defense_shadow(game_rows, G["games"])
        except Exception as e:
            print(f"nba defense shadow skipped: {e}", file=sys.stderr)
    if game_rows and SPORT == "nhl":
        _nhl_goalie_shadow(game_rows, prop_rows, D, G)
        try:
            import shadow
            shadow.nhl_team_shadows(game_rows, G["games"])
        except Exception as e:
            print(f"nhl team shadows skipped: {e}", file=sys.stderr)
    if game_rows:
        append_csv_rows(game_log_path(G), game_rows)
        out_lines.append(f"_Logged {len(game_rows)} game line(s)._")
    if prop_rows:
        append_csv_rows(prop_log_path(D), prop_rows)
        when = f"{D['date']}" if DAILY else f"Week {D['week']}"
        out_lines.append(f"\n_Logged {len(prop_rows)} line(s) for {when} grading. 🟢 60%+ · 🟡 55–60% · ⚪ <55% · ⚠️ EV over +30%: usually missing news_")
        if DAILY:
            out_lines.append(NBA_PROPS_NOTE)
    if prop_rows or game_rows:          # short version for Discord; the full reply goes to GitHub
        open(DISCORD_MD, "w").write(compact.render(prop_rows, game_rows, D, G, SPORT))
    return "\n".join(out_lines) if out_lines else "Nothing to check. Format: `Chase rec yds 84.5`"


if __name__ == "__main__":
    reply = main(os.environ.get("COMMENT_BODY", ""), os.environ.get("COMMENT_ID", ""), os.environ.get("COMMENT_AUTHOR", ""))
    open("/tmp/reply.md", "w").write(reply); print(reply)
