"""Shadow models: alternative versions that run beside the live model on paper.

A shadow never changes what the line bot shows you. It logs its own chance for each line (column `shadow`, JSON
{name: [p_win, p_lose]}) and the graders compare it with the live model on the same lines, at your real prices.
Promote a shadow only after it beats live over a few hundred graded lines.

To add one: write a function row -> (p_win, p_lose) or None (None = this shadow has no opinion on that line), then
add it to SHADOWS with the date it started. It may only use what was known when the line was logged.
"""
import json
import math
import re

from pricing import market_blend

CLEAR_EV = 0.05


def _profit(odds):
    m = re.search(r"(\d+(?:\.\d+)?)x", str(odds or ""))
    return float(m.group(1)) - 1 if m else None


def game_market50(r):
    """Game lines: 50/50 log-odds mix of the model with Underdog's no-vig price. Two-sided prices only
    (spreads, totals); a lone moneyline price can't be de-vigged reliably, so no opinion there."""
    a, b = _profit(r.get("odds")), _profit(r.get("odds_other"))
    if a is None or b is None:
        return None
    pw, pl = (r.get("p_win_raw"), r.get("p_lose_raw"))      # NFL lines log a blended p_win plus the model's own
    if pw in (None, "") or pw != pw:
        pw, pl = r["p_win"], r["p_lose"]
    w, l_, _ = market_blend(float(pw), float(pl), a, b, w=0.5)
    return round(w, 4), round(l_, 4)


STAR_PTS, STAR_MIN = 15, 24      # "star": projected 15+ points in 24+ minutes


def nba_star_out(proj, logged_players):
    """{team: [names]} of projected stars with no Underdog line on a slate where their teammates have lines.
    No line for a star usually means he's out (or the projections have him on the wrong team), and the model,
    which still counts him, underrates his teammates. proj: that date's projections DataFrame."""
    logged = set(logged_players)
    teams = set(proj[proj.name.isin(logged)].team)
    s = proj[proj.team.isin(teams) & (proj.mu_points >= STAR_PTS) & (proj.proj_min >= STAR_MIN) & ~proj.name.isin(logged)]
    return s.groupby("team").name.apply(list).to_dict()


def _prop_prices(r):
    """-> (over profit, under profit); one-price lines give only the side they were offered for."""
    o = str(r.get("odds") or "")
    m = re.match(r"o(\d+(?:\.\d+)?)x/u(\d+(?:\.\d+)?)x", o)
    if m:
        return float(m.group(1)) - 1, float(m.group(2)) - 1
    p = _profit(o)
    return (None, p) if (r.get("pick") or "") == "under" else (p, None)


def prop_live(r):
    """The chance the line bot showed (market-adjusted when logged with a price), as (over, under)."""
    try:
        o, u = float(r["p_over_adj"]), float(r["p_under_adj"])
        if o == o and u == u:
            return o, u
    except (KeyError, TypeError, ValueError):
        pass
    return float(r["p_over"]), float(r["p_under"])


def prop_star_out_mkt90(r):
    """NBA props on a team with a star missing from Underdog's board: lean 90% on Underdog's price
    (it has the news; our model doesn't). Every other line: same as live."""
    if str(r.get("star_out") or "") not in ("1", "True", "true"):
        return prop_live(r)
    a, b = _prop_prices(r)
    if a is None and b is None:
        return prop_live(r)
    o, u = float(r["p_over"]), float(r["p_under"])
    if a is not None:
        o, u, _ = market_blend(o, u, a, b, w=0.9)
    else:
        u, o, _ = market_blend(u, o, b, w=0.9)
    return round(o, 4), round(u, 4)


def _is_atd(r):
    try:
        return r.get("stat") == "tds" and float(r.get("line")) == 0.5
    except (TypeError, ValueError):
        return False


def _reblend(r, w):
    """Raw model chances re-mixed with Underdog's price at market share w -> (over, under), or None without a price."""
    a, b = _prop_prices(r)
    if a is None and b is None:
        return None
    o, u = float(r["p_over"]), float(r["p_under"])
    if a is not None:
        o, u, _ = market_blend(o, u, a, b, w=w)
    else:
        u, o, _ = market_blend(u, o, b, w=w)
    return round(o, 4), round(u, 4)


def attd_market(w):
    """Anytime TD only, at a fixed market share (live uses the learned share; 77% after Week 14)."""
    return lambda r: _reblend(r, w) if _is_atd(r) else None


def fill_live(rows, share_for):
    """Lines logged before the bot showed market-adjusted chances: fill p_over_adj/p_under_adj with the learned
    mix (share_for(stat) -> market share), so 'live' means what the bot shows today, the same as the money test."""
    for r in rows:
        try:
            ok = float(r.get("p_over_adj")) == float(r.get("p_over_adj"))
        except (TypeError, ValueError):
            ok = False
        if not ok:
            v = _reblend(r, share_for(r.get("stat")))
            if v:
                r["p_over_adj"], r["p_under_adj"] = v
    return rows


def nfl_consensus_veto(r):
    """NFL props: keep the live chance, except drop to Underdog's own price (= no edge) when the outside
    projection sites (ESPN/Sleeper average, logged as `consensus`) sit on the other side of Underdog's number."""
    try:
        cons = float(r.get("consensus"))
    except (TypeError, ValueError):
        return None
    if cons != cons:
        return None
    mkt = _reblend(r, 1.0)
    if not mkt:
        return None
    lo, lu = prop_live(r)
    m_over = mkt[0] / max(sum(mkt), 1e-9)
    model_over = lo / max(lo + lu, 1e-9) > m_over                      # the side the model finds value on
    cons_over = cons > m_over if _is_atd(r) else cons > float(r["line"])
    return mkt if model_over != cons_over else (lo, lu)


_NFELO = {}


def nfelo_home_by(r, path="data/nfelo.csv"):
    """Points nfelo has the home team winning by (tools/fetch_nfelo.py), or None."""
    if path not in _NFELO:
        import csv
        try:
            with open(path) as f:
                _NFELO[path] = {(x["season"], x["week"], x["home"], x["away"]): float(x["home_by"]) for x in csv.DictReader(f)}
        except OSError:
            _NFELO[path] = {}
    return _NFELO[path].get((str(r.get("season")), str(r.get("week")), r.get("home"), r.get("away")))


def nfl_nfelo(r):
    """NFL spreads: keep the live chance, except drop to Underdog's own price (= no edge) when nfelo's spread is on the
    other side of Underdog's number from our pick."""
    if r.get("kind") != "spread" or r.get("p_win_raw") in (None, "") or r["p_win_raw"] != r["p_win_raw"]:
        return None                                          # only NFL lines log the model's own chance
    a, b, by = _profit(r.get("odds")), _profit(r.get("odds_other")), nfelo_home_by(r)
    if a is None or b is None or by is None:
        return None
    pw, pl = float(r["p_win_raw"]), float(r["p_lose_raw"])
    mw, ml, mkt = market_blend(pw, pl, a, b, w=1.0)          # Underdog's price alone
    gap = (by if r["team"] == r["home"] else -by) + float(r["line"])
    if gap == 0:
        return float(r["p_win"]), float(r["p_lose"])         # right on the number: no opinion, keep live
    ours = pw / max(pw + pl, 1e-9) > mkt
    return (round(mw, 4), round(ml, 4)) if ours != (gap > 0) else (float(r["p_win"]), float(r["p_lose"]))


# ---------- NHL: goalie quality in the game lines

def _pois(mu, n=25):
    p = [math.exp(-mu)]
    for k in range(1, n): p.append(p[-1] * mu / k)
    return p


EMPTY_NET = 0.12         # chance a one-goal lead in regulation ends as a two-goal win (empty-netters). Without it +1.5 came out
                         # ~2 points too high; 0.12 was more accurate on both 2023-25 and 2025-27.


def empty_net_scale(mu_h, mu_a, n=25):
    """Shrinks both teams' goals a touch so adding late empty-netters leaves the average total where it was."""
    ph, pa = _pois(mu_h, n), _pois(mu_a, n)
    one = sum(ph[i] * pa[i + 1] + ph[i + 1] * pa[i] for i in range(n - 1))
    return 1 - EMPTY_NET * one / max(mu_h + mu_a, 1e-9)


def nhl_game_probs(mu_h, mu_a, home_ot=0.52, n=25):
    """-> ({home margin: p}, {total: p}) with team goals ~ Poisson, some one-goal leads padded into an empty net, and
    regulation ties settled in OT (+1 to one side): the same rules as nhl/daily.py's simulation, computed exactly."""
    k = empty_net_scale(mu_h, mu_a, n)
    ph, pa = _pois(mu_h * k, n), _pois(mu_a * k, n)
    marg, tot = {}, {}
    for h in range(n):
        for a in range(n):
            p = ph[h] * pa[a]
            if h == a:
                for m, t, q in ((1, 2 * h + 1, home_ot), (-1, 2 * h + 1, 1 - home_ot)):
                    marg[m] = marg.get(m, 0) + p * q; tot[t] = tot.get(t, 0) + p * q
            else:
                late = EMPTY_NET if abs(h - a) == 1 else 0.0
                for m, t, q in ((h - a, h + a, 1 - late), (2 * (h - a), h + a + 1, late)):
                    marg[m] = marg.get(m, 0) + p * q; tot[t] = tot.get(t, 0) + p * q
    return marg, tot


def nhl_row_probs(row, marg, tot):
    """(p_win, p_lose) for a logged NHL game row, read off the margin/total distributions (same rules as price_game)."""
    if row["kind"] == "total":
        line = float(row["line"])
        over = sum(p for t, p in tot.items() if t > line); under = sum(p for t, p in tot.items() if t < line)
        return (under, over) if row.get("pick") == "under" else (over, under)
    home = row["team"] == row["home"]
    sm = {(m if home else -m): p for m, p in marg.items()}
    line = float(row["line"]) if str(row.get("line") or "") not in ("", "nan") else 0.0
    win = sum(p for m, p in sm.items() if m + line > 0); lose = sum(p for m, p in sm.items() if m + line < 0)
    if row["kind"] == "ml":
        win = win + (1 - win - lose) / 2; lose = 1 - win
    return win, lose


def nhl_goalie_shadow(game_rows, goalies, listed, lg_sv, mus):
    """Add 'nhl_goalie' to each NHL game row's shadow JSON.
    goalies: {team: [(player_id, p_start, sv_rate), ...]} from tonight's projections; listed: player_ids Underdog posted a
    saves line for today (= the expected starter). mus: {(home, away): (expected goals home, away)}. A team's goalie is the listed one if exactly one is listed, else the
    model's start-chance mix. Each team's expected goals (sum of its skaters', which assumes a league-average goalie)
    scale by the opposing goalie's goals allowed per shot vs league: (1 - sv) / (1 - league sv)."""
    def sv_for(team):
        gs = goalies.get(team) or []
        on = [g for g in gs if str(g[0]) in listed]
        if len(on) == 1:
            return on[0][2], True
        tot = sum(g[1] for g in gs)
        return (sum(g[1] * g[2] for g in gs) / tot if tot else lg_sv), False
    for r in game_rows:
        try:
            sv_h, conf_h = sv_for(r["home"]); sv_a, conf_a = sv_for(r["away"])
            if not (conf_h or conf_a):            # no confirmed goalie: no opinion
                continue
            mh, ma = mus[(r["home"], r["away"])]
            mu_h = mh * (1 - sv_a) / (1 - lg_sv)
            mu_a = ma * (1 - sv_h) / (1 - lg_sv)
            w, l_ = nhl_row_probs(r, *nhl_game_probs(mu_h, mu_a))
            sh = json.loads(r.get("shadow") or "{}")
            sh["nhl_goalie"] = [round(w, 4), round(l_, 4)]
            r["shadow"] = json.dumps(sh, separators=(",", ":"))
        except Exception:
            continue
    return game_rows


def nhl_team_shadows(game_rows, games):
    """Add 'nhl_defense' and 'nhl_xg' to each NHL game row's shadow JSON, from tonight's expected goals (nhl/defense.py)."""
    for name, k in (("nhl_defense", "def"), ("nhl_xg", "xg")):
        mus = {(g["home"], g["away"]): (g[f"{k}_home"], g[f"{k}_away"]) for g in games.values() if g.get(f"{k}_home")}
        for r in game_rows:
            if (r["home"], r["away"]) not in mus:
                continue
            w, l_ = nhl_row_probs(r, *nhl_game_probs(*mus[(r["home"], r["away"])]))
            sh = json.loads(r["shadow"]) if isinstance(r.get("shadow"), str) and r["shadow"] else {}
            sh[name] = [round(w, 4), round(l_, 4)]
            r["shadow"] = json.dumps(sh, separators=(",", ":"))
    return game_rows


def nba_defense_shadow(game_rows, games):
    """Add 'nba_defense' to each NBA game row's shadow JSON, from tonight's defense-aware margin and total (nba/team_defense.py)."""
    cdf = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
    mus = {(g["home"], g["away"]): g for g in games.values() if g.get("def_margin") is not None}
    for r in game_rows:
        g = mus.get((r["home"], r["away"]))
        if g is None:
            continue
        if r["kind"] == "total":
            w = cdf((g["def_total"] - float(r["line"])) / g["def_tsd"])
            w = 1 - w if r.get("pick") == "under" else w
        else:
            line = float(r["line"]) if r["kind"] == "spread" else 0.0
            w = cdf(((g["def_margin"] if r["team"] == r["home"] else -g["def_margin"]) + line) / g["def_msd"])
        sh = json.loads(r["shadow"]) if isinstance(r.get("shadow"), str) and r["shadow"] else {}
        sh["nba_defense"] = [round(w, 4), round(1 - w, 4)]
        r["shadow"] = json.dumps(sh, separators=(",", ":"))
    return game_rows


VERDICTS = []          # one plain line per shadow from the last compare() calls (nightly.one_page)

SHADOWS = {
    "game_market50": dict(kind="game", started="2026-12-15", fn=game_market50,
                          about="Game lines mixed 50/50 with Underdog's price (live = model alone)"),
    "nhl_goalie": dict(kind="game", started="2026-12-18", fn=lambda r: None,
                       about="NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, "
                             "and each team's goals scale by the opposing goalie's save rate (live ignores goalies)"),
    "nhl_defense": dict(kind="game", started="2026-12-22", fn=lambda r: None,
                        about="NHL game lines counting team defense: expected goals from our skaters, the team's recent scoring "
                              "and the goals its opponent has been allowing (live barely sees defense)"),
    "nhl_xg": dict(kind="game", started="2026-12-22", fn=lambda r: None,
                   about="NHL game lines counting team defense AND shot quality: how good the 5-on-5 chances each team creates and "
                         "allows have been (built from MoneyPuck.com data)"),
    "nba_defense": dict(kind="game", started="2026-12-23", fn=lambda r: None,
                        about="NBA game lines counting team defense at full weight, adjusted for opponents faced, plus who's "
                              "playing (live counts defense at half and ignores who's out)"),
    "nba_star_out": dict(kind="nba_prop", started="2026-12-15", fn=prop_star_out_mkt90,
                         about="NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix",
                         only="star_out"),
    "nba_dvp": dict(kind="nba_prop", raw=True, started="2026-12-22", fn=lambda r: None,
                    about="NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this "
                          "defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in"),
    "nfl_dvp": dict(kind="nfl_prop", raw=True, started="2026-12-22", fn=lambda r: None,
                    about="NFL defense vs. position: catches (WR/TE/RB), tight end yards and running back rushing yards "
                          "scaled by what this defense has allowed that position vs. our projections. Both before Underdog's price is mixed in"),
    "nfl_attd_mkt25": dict(kind="nfl_prop", started="2026-12-15", fn=attd_market(0.25),
                           about="NFL anytime TD trusting the model more: 25% market (live: learned, 77% after Week 14)"),
    "nfl_attd_mkt50": dict(kind="nfl_prop", started="2026-12-15", fn=attd_market(0.50),
                           about="NFL anytime TD at a fixed 50% market (live: learned, 77% after Week 14)"),
    "nfl_nfelo": dict(kind="game", started="2026-12-22", fn=nfl_nfelo,
                      about="NFL spreads: no edge when nfelo's spread (nfeloapp.com, before it mixes in the market) is on the other "
                            "side of Underdog's number from our pick"),
    "nfl_consensus_veto": dict(kind="nfl_prop", started="2026-12-15", fn=nfl_consensus_veto,
                               about="NFL props: no edge when ESPN/Sleeper disagree with the model's side"),
}


def shadow_json(kind, row):
    """Shadow chances for a freshly logged row, as the JSON string stored in its `shadow` column ('' if none)."""
    out = {}
    for name, s in SHADOWS.items():
        if s["kind"] == kind:
            v = s["fn"](row)
            if v:
                out[name] = list(v)
    return json.dumps(out, separators=(",", ":")) if out else ""


def _shadow_for(row, name):
    """The logged shadow chance, else recompute it (allowed: shadows only use what was logged with the line)."""
    try:
        v = json.loads(row.get("shadow") or "{}").get(name)
    except (TypeError, ValueError):
        v = None
    return tuple(v) if v else SHADOWS[name]["fn"](row)


def _money(p_win, p_lose, a, b, won):
    """Bet the side with EV over +5% (if any) at its price -> units for this line, or None for no bet."""
    best = None
    for pw, pl, pr, side_won in ((p_win, p_lose, a, won), (p_lose, p_win, b, not won)):
        if pr is None:
            continue
        q = pw / max(pw + pl, 1e-9)
        ev = q * (1 + pr) - 1
        if ev > CLEAR_EV and (best is None or ev > best[0]):
            best = (ev, pr if side_won else -1.0)
    return None if best is None else best[1]


def compare(rows, kind):
    """rows: dicts with p_win, p_lose, odds, odds_other, logged_at, won (bool), push (bool)
    (kinds 'nba_prop' / 'nfl_prop': the logged prop row; won = went over).
    -> markdown lines: live vs each shadow on the same lines (money test + log loss), all lines and since it started."""
    import pandas as pd
    md = []
    for name, s in SHADOWS.items():
        if s["kind"] != kind:
            continue
        recs = []
        for r in rows:
            if r.get("push") or (s.get("only") and str(r.get(s["only"]) or "") not in ("1", "True", "true")):
                continue
            sh = _shadow_for(r, name)
            if not sh:
                continue
            if kind.endswith("_prop"):
                (pw, pl), (a, b) = prop_live(r), _prop_prices(r)
                if s.get("raw"):                    # both sides before the market is mixed in
                    pw, pl = float(r["p_over"]), float(r["p_under"])
            else:
                a, b = _profit(r.get("odds")), _profit(r.get("odds_other"))
                pw, pl = float(r["p_win"]), float(r["p_lose"])
            for ver, (x, y) in (("live", (pw, pl)), ("shadow", sh)):
                q = min(max(x / max(x + y, 1e-9), 1e-4), 1 - 1e-4)
                recs.append(dict(ver=ver, new=str(r.get("logged_at", ""))[:10] >= s["started"],
                                 units=_money(x, y, a, b, r["won"]),
                                 ll=-math.log(q if r["won"] else 1 - q)))
        if not recs:
            continue
        d = pd.DataFrame(recs)
        new = d[d.new]
        if len(new):
            a, b = (new[new.ver == v].ll.mean() for v in ("live", "shadow"))
            word = "about even" if abs(a - b) < 0.002 else "ahead of live" if b < a else "behind live"
            VERDICTS.append(f"`{name}`: {word} after {len(new) // 2} lines (error {b:.3f} vs {a:.3f} live)")
        out = []
        for period, sub in (("since it started", d[d.new]), ("all logged lines", d)):
            for ver in ("live", "shadow"):
                v = sub[sub.ver == ver]
                bets = v.units.dropna()
                if v.empty:
                    continue
                out.append({"lines": period, "version": ver, "graded": len(v), "log loss": round(v.ll.mean(), 4),
                            "bets": len(bets), "units": round(bets.sum(), 1),
                            "per bet": f"{bets.mean():+.1%}" if len(bets) else "–"})
        md += ["", f"**🧪 Shadow `{name}`:** {s['about']} · started {s['started']}", "",
               pd.DataFrame(out).to_markdown(index=False),
               "_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; "
               "'since it started' is the clean test. Promote only after a few hundred graded lines._"]
    return md
