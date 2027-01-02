"""Unit tests for the pricing helpers and the line bot's odds parsing.  Run: python -m pytest tests -q"""
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "nba")]

from pricing import (break_even, confidence_mark, ev_mark, expected_value, price_distribution, profit_from_text,
                     two_sided_profits)


# ---------- probabilities from simulated distributions

def test_price_distribution_counts_ties_as_pushes():
    dist = [[20, 25, 30], [30, 40, 30]]             # 100 sims
    over, under, median = price_distribution(dist, 25)
    assert (over, under, median) == (0.30, 0.30, 25)  # the 40 sims landing on 25 are pushes


def test_price_distribution_half_line():
    over, under, _ = price_distribution([[20, 25, 30], [30, 40, 30]], 24.5)
    assert over + under == pytest.approx(1.0)
    assert over == pytest.approx(0.70)


# ---------- odds text -> profit per $1

@pytest.mark.parametrize("txt, profit", [("1.83x", 0.83), ("2x", 1.0), ("+150", 1.5), ("-200", 0.5), (" 1.5x ", 0.5)])
def test_profit_from_text(txt, profit):
    assert profit_from_text(txt) == pytest.approx(profit)


@pytest.mark.parametrize("txt", ["", "abc", "x", "1.8"])
def test_profit_from_text_unreadable(txt):
    # "1.8" with no x is ambiguous (not American, not a multiplier): treated as unpriced rather than guessed
    assert profit_from_text(txt) is None


def test_two_sided_profits():
    assert two_sided_profits("o1.86x/u1.73x") == pytest.approx((0.86, 0.73))
    assert two_sided_profits("o+120/u-150") == pytest.approx((1.2, 2 / 3))
    assert two_sided_profits("1.86x") is None
    assert two_sided_profits(float("nan")) is None
    assert two_sided_profits("o1.86x/u??") == (pytest.approx(0.86), None)


# ---------- EV and labels

def test_expected_value_and_break_even():
    assert expected_value(0.6, 0.4, 0.83) == pytest.approx(0.6 * 0.83 - 0.4)
    assert expected_value(break_even(0.83), 1 - break_even(0.83), 0.83) == pytest.approx(0.0)


@pytest.mark.parametrize("p, mark", [(0.60, "🟢"), (0.596, "🟢"), (0.594, "🟡"), (0.55, "🟡"), (0.544, "⚪"), (0.5, "⚪")])
def test_confidence_mark_uses_shown_percent(p, mark):
    assert confidence_mark(p) == mark


@pytest.mark.parametrize("ev, mark", [(0.31, "⚠️"), (0.30, "✅"), (0.06, "✅"), (0.05, "➖"), (-0.05, "❌"), (-0.04, "➖")])
def test_ev_mark_thresholds(ev, mark):
    assert ev_mark(ev) == mark


# ---------- line bot parsing

def test_line_bot_reads_two_prices():
    import line_bot
    p = line_bot.parse("Karl-Anthony Towns 21.5 1.86x 1.76x")
    assert p["line"] == 21.5
    assert p["over_px"] == ("1.86x", pytest.approx(0.86)) and p["under_px"] == ("1.76x", pytest.approx(0.76))


def test_line_bot_reads_american_odds():
    import line_bot
    rest, txt, profit = line_bot.take_odds("Chase rec yds 84.5 -130")
    assert txt == "-130" and profit == pytest.approx(100 / 130)
    assert "84.5" in rest


# ---------- re-check

def test_recheck_best_ev_handles_american_odds():
    import recheck
    side, ev = recheck.best_ev(0.6, 0.4, "o+120/u-150")
    assert side == "over" and ev == pytest.approx(0.6 * 1.2 - 0.4)
    assert recheck.best_ev(0.6, 0.4, "1.8x") is None          # one price only: no best side


def _logged(rows):
    import pandas as pd
    cols = ["player_id", "player", "team", "stat", "line", "p_over", "p_under", "odds"]
    return pd.DataFrame(rows, columns=cols)


def test_reprice_flags_ruled_out_player_once_and_big_moves():
    from recheck_core import GONE, reprice
    lines = _logged([("a", "Jacobs", "GB", "rush_yds", 49.5, 0.20, 0.80, "o2.11x/u1.51x"),
                     ("b", "Watson", "GB", "rec_yds", 73.5, 0.34, 0.66, "o1.8x/u1.74x"),
                     ("c", "Golden", "GB", "rec_yds", 69.5, 0.41, 0.59, None)])
    players = {"b": {"stats": {"rec_yds": [[60, 90], [40, 60]]}},      # Watson now 60% over: +26 pts
               "c": {"stats": {"rec_yds": [[60, 80], [58, 42]]}}}      # Golden 42%: noise
    label = lambda r: f"{r.stat} {r.line:g}"
    rows, gone, ch = reprice(lines, players, {}, label)
    assert gone == {("Jacobs", "GB"): ["rush_yds 49.5"]}
    assert sum(len(v) for v in ch.values()) == 1 and any("Watson" in t for _, t in ch["moved"] + ch["in"])
    assert rows[0]["status"] == GONE
    prev = {(r["player_id"], r["stat"], r["line"]): r["p_over_now"] for r in rows}
    _, gone2, ch2 = reprice(lines, players, prev, label)               # next hourly run: nothing new to say
    assert gone2 == {} and not any(ch2[k] for k in ("in", "out", "warn", "moved"))


def test_recheck_edges_use_market_adjusted_bar():
    from recheck_core import classify, edge
    e_in = edge(0.62, 0.38, "o1.9x/u1.9x", w=0.5)                       # 50/50 market, model 62% -> adj 56% at 1.9x
    assert e_in["side"] == "over" and e_in["tag"] == "✅"
    e_none = edge(0.52, 0.48, "o1.9x/u1.9x", w=0.5)
    assert e_none["tag"] == ""
    assert classify(e_none, e_in) == "in" and classify(e_in, e_none) == "out" and classify(e_in, e_in) == "held"


def test_nfl_recheck_skips_games_already_kicked_off():
    import pandas as pd
    import nfl_recheck
    lines = _logged([("a", "Mahomes", "KC", "pass_yds", 250.5, .5, .5, None),
                     ("b", "Goff", "DET", "pass_yds", 259.5, .5, .5, None),
                     ("c", "Someone", "XXX", "rec_yds", 9.5, .5, .5, None)])
    ET = "America/New_York"
    kicks = {"KC": pd.Timestamp("2026-12-03 20:15", tz=ET), "DET": pd.Timestamp("2026-12-06 13:00", tz=ET)}
    left = nfl_recheck.not_started(lines, kicks, pd.Timestamp("2026-12-06 11:00", tz=ET))
    assert list(left.player) == ["Goff", "Someone"]                  # unknown team kept: better a false alert


def test_nfl_recheck_labels_anytime_td():
    import nfl_recheck
    row = lambda stat, line: type("R", (), dict(stat=stat, line=line))()
    assert nfl_recheck.label(row("tds", 0.5)) == "Anytime TD"
    assert nfl_recheck.label(row("rec_yds", 73.5)) == "Rec yds 73.5"


# ---------- NBA report: projected score line

def test_projected_score_line():
    import daily
    gp = dict(home="DEN", away="PHI", margin=[[-5, 3, 8], [20, 30, 50]], proj_margin=3.0, proj_total=229.0)
    line = daily.projected_score_line(gp)
    assert line.startswith("**DEN 80%**") and "PHI 113–116 DEN" in line and "total 229" in line
    assert daily.projected_score_line(None) == ""


def test_relay_check_rules():
    import relay_check as rc
    mine = {"user": {"login": "me"}, "body": "Tatum pts 26.5"}
    assert rc.should_handle(mine, "me")
    assert not rc.should_handle({**mine, "body": "<!-- no-bot --> note"}, "me")
    assert rc.should_handle({**mine, "body": "<!-- no-bot --><!-- relay -->\nlines"}, "me")
    assert not rc.should_handle({**mine, "user": {"login": "github-actions[bot]"}}, "me")
    assert rc.delivered({"reactions": {"rocket": 1}}) and not rc.delivered({"reactions": {"rocket": 0}})


# ---------- compact Discord post

def test_compact_render_groups_and_filters():
    import compact
    D = {"players": {"1": {"game": "KC @ LA"}, "2": {"game": "KC @ LA"}}}
    rows = [dict(player_id="2", player="Zed", team="KC", stat="receptions", line="4.5", pick="", p_over="0.28", p_under="0.72", odds="o2.29x/u1.6x"),
            dict(player_id="1", player="Abe", team="KC", stat="rec_yds", line="49.5", pick="", p_over="0.5", p_under="0.5", odds="o1.8x/u1.8x")]
    md = compact.render(rows, [], D, None, "nfl")
    assert "**KC @ LA**" in md and "✅ Zed u4.5 rec · 72% · 1.6x · +15%" in md
    assert "❌ Abe o49.5 rec yds" in md and md.index("Zed") < md.index("Abe") and "1 with an edge" in md   # edges first


def test_compact_short_names():
    import compact
    assert compact.last_name("Kelly Oubre Jr.") == "Oubre" and compact.last_name("Shai Gilgeous-Alexander") == "Gilgeous-Alexander"
    assert compact.short_name("Matthew Tkachuk", {"Tkachuk"}) == "M. Tkachuk" and compact.short_name("Adem Bona", set()) == "Bona"


def test_injury_text():
    from injury_text import describe, with_injury
    assert describe({"details": {"type": "Hamstring", "detail": "Strain", "side": "Left"}}) == "left hamstring strain"
    assert describe({"details": {"type": "Ankle", "detail": "Sprain", "side": "Not Specified"}}) == "ankle sprain"
    assert describe({"details": {"type": "Rest"}}) == "rest"
    assert describe({"status": "Out"}) == "" and describe({"details": {"type": "Not Specified"}}) == ""
    assert with_injury("Out", "ankle sprain") == "ankle sprain · Out" and with_injury("Out", "") == "Out"


# ---------- outside projections

def test_norm_name_matches_across_sites():
    import external_proj as x
    assert x.norm_name("Marvin Harrison Jr.") == x.norm_name("Marvin Harrison") == "marvin harrison"
    assert x.norm_name("Ja'Marr Chase") == "jamarr chase"
    assert x.norm_name("Amon-Ra St. Brown") == "amon ra st brown"


def test_outside_text_and_others_flag():
    import compact
    import line_bot
    cons = {("p1", "rec_yds"): (64.0, {"ESPN": 66.0, "Sleeper": 62.0}), ("p1", "tds"): (0.5, {"ESPN": 0.5})}
    text, val = line_bot.outside_text(cons, "p1", "rec_yds", False)
    assert val == 64.0 and "ESPN 66.0" in text
    _, p_score = line_bot.outside_text(cons, "p1", "tds", True)
    assert p_score == round(1 - 2.718281828 ** -0.5, 3)
    r = dict(consensus=64.0, line=73.5)
    assert compact._others(r, True, False).endswith("🆚")          # model over 73.5, others at 64: disagree
    assert "🆚" not in compact._others(r, False, False)
    assert compact._others(dict(consensus="", line=1), True, False) == ""


def test_external_save_keeps_rows_for_games_already_started(tmp_path):
    import pandas as pd
    import external_proj as x
    path = tmp_path / "wk.csv"
    first = pd.DataFrame(dict(source="ESPN", player_id=["early", "late"], player=["E", "L"], team="X", stat="rec_yds", proj=[50.0, 60.0]))
    x.save(first, str(path))
    later = pd.DataFrame(dict(source="ESPN", player_id=["late"], player=["L"], team="X", stat="rec_yds", proj=[65.0]))
    x.save(later, str(path))                                  # early game kicked off: not in this pull
    got = pd.read_csv(path, dtype={"player_id": str}).set_index("player_id").proj.to_dict()
    assert got == {"early": 50.0, "late": 65.0}


def test_live_minutes_cal_trims_rotation_only():
    import sys; sys.path.insert(0, "nba")
    import pandas as pd
    from daily import live_minutes_cal, LIVE_MIN_CAL, LIVE_MIN_FAV_PER_PT
    pr = pd.DataFrame(dict(team=["A", "A", "B"], opp=["B", "B", "A"], proj_min=[30.0, 10.0, 30.0],
                           mu_points=[20.0, 5.0, 15.0], team_mu_points=[110.0, 110.0, 100.0]))
    out = live_minutes_cal(pr.copy())
    fac_fav = LIVE_MIN_CAL - LIVE_MIN_FAV_PER_PT * 10        # A projected +10 (25 vs 15)
    assert abs(out.mu_points[0] - 20.0 * fac_fav) < 1e-9
    assert out.mu_points[1] == 5.0                            # bench untouched
    assert abs(out.proj_min[2] - 30.0 * LIVE_MIN_CAL) < 1e-9  # underdog: base cut only
    assert out.team_mu_points.tolist() == [110.0, 110.0, 100.0]


def test_market_blend():
    from pricing import market_blend
    o, u, mkt = market_blend(0.70, 0.30, 0.8, 0.8)          # even prices: market 50%, mix sits between
    assert abs(mkt - 0.5) < 1e-9 and 0.5 < o < 0.70 and abs(o + u - 1.0) < 1e-9
    o, u, mkt = market_blend(0.5, 0.5, 0.8, 0.8)
    assert abs(o - 0.5) < 1e-9
    o, u, mkt = market_blend(0.60, 0.40, 1.25)               # one price 2.25x: 44% less the margin
    assert abs(mkt - (1 / 2.25) / 1.10) < 1e-9 and o < 0.60
    o, u, mkt = market_blend(0.55, 0.40, 0.8, 0.8)           # push chance is kept
    assert abs(o + u - 0.95) < 1e-9


def test_nba_props_pull(tmp_path, monkeypatch):
    import sys, csv; sys.path.insert(0, "nba")
    import props_pull as pp
    from datetime import datetime
    assert pp.is_last_day(datetime(2026, 12, 31)) and not pp.is_last_day(datetime(2026, 12, 30))
    assert pp.plan(10, 100) == (list(pp.MARKETS), 10)                 # 5 markets x 2 regions x 10 games
    mk, n = pp.plan(10, 60)
    assert len(mk) == 3 and n == 10
    mk, n = pp.plan(10, 30)
    assert len(mk) == 3 and n == 5
    assert pp.plan(5, 0) == ([], 0)
    monkeypatch.setenv("ODDS_FIXTURE_DIR", "tests/fixtures")
    monkeypatch.setenv("NOW", "2026-12-31T16:00:00+00:00")          # 9am MT on the last day
    monkeypatch.setattr(pp, "OUT_DIR", str(tmp_path))
    pp.main("early")
    rows = list(csv.DictReader(open(tmp_path / "2026-12-31_early.csv")))
    assert {r["book"] for r in rows} == {"underdog", "draftkings"}
    assert {r["region"] for r in rows} == {"us", "us_dfs"}
    assert rows[0]["stat"] == "points" and rows[0]["side"] == "over"
    assert {r["event_id"] for r in rows} == {"e1", "e2"}            # e2 tips at 8pm MT the same day; e0 already started
    monkeypatch.setenv("FIXTURE_REMAINING", "40")                     # below the floor: nothing spent
    monkeypatch.setattr(pp, "OUT_DIR", str(tmp_path / "x"))
    pp.main("late")
    assert not (tmp_path / "x").exists()


def test_market_weights_learns_side():
    import sys; sys.path.insert(0, "nba")
    import numpy as np, pandas as pd
    import market_weights as mw
    rng = np.random.default_rng(0)
    n = 600
    truth = rng.uniform(0.3, 0.7, n)
    y = rng.random(n) < truth
    mk = truth                                       # market knows the truth, model is noise
    model = np.clip(truth + rng.normal(0, 0.2, n), 0.05, 0.95)
    io, iu = mk, 1 - mk
    odds = [f"o{1/a:.3f}x/u{1/b:.3f}x" for a, b in zip(io, iu)]
    d = pd.DataFrame(dict(date="2026-12-01", stat="points", p_over=model, p_under=1 - model, odds=odds, pick="",
                          result=np.where(y, "over", "under")))
    w = mw.fit(d)
    assert w["points"]["market_share"] > 0.7
    assert mw.share_for("points", w) == w["points"]["market_share"]
    assert mw.share_for("blocks", w) == w["_all"]["market_share"]


def test_kelly_stake():
    from pricing import kelly_stake, KELLY_CAP
    assert kelly_stake(0.5, 0.5, 0.8) == 0.0                      # no edge
    s = kelly_stake(0.60, 0.40, 0.8)                              # full Kelly (.6*.8-.4)/.8 = 0.10 -> quarter 0.025 -> cap
    assert s == KELLY_CAP
    s = kelly_stake(0.58, 0.42, 0.8)                              # full 0.055 -> quarter 0.01375
    assert abs(s - 0.01375) < 1e-9
    assert abs(kelly_stake(0.55, 0.40, 0.8) - kelly_stake(0.55 / 0.95, 0.40 / 0.95, 0.8)) < 1e-12   # pushes drop out


def test_stake_only_nfl_believable_edge(monkeypatch):
    import line_bot
    monkeypatch.setattr(line_bot, "SPORT", "nfl")
    assert line_bot.stake_for(0.10, 0.6, 0.4, 0.8) > 0
    assert line_bot.stake_for(0.02, 0.6, 0.4, 0.8) == 0           # coin flip at the price
    assert line_bot.stake_for(0.40, 0.8, 0.2, 0.8) == 0           # too big to trust
    monkeypatch.setattr(line_bot, "SPORT", "nba")
    assert line_bot.stake_for(0.10, 0.6, 0.4, 0.8) == 0           # NBA tracking only


def test_find_player_initial_does_not_match_inside_another_name():
    import line_bot
    players = {"a": {"name": "Emmett Johnson"}, "b": {"name": "Ty Johnson"},
               "c": {"name": "Shedeur Sanders"}, "d": {"name": "Raheim Sanders"}}
    assert line_bot.find_player("T. Johnson", players) == ["b"]
    assert line_bot.find_player("R. Sanders", players) == ["d"]
    assert line_bot.find_player("Johnson", players) == ["a", "b"]


def test_edge_rundown_picks_best_side_and_skips_coin_flips():
    import importlib.util, os
    spec = importlib.util.spec_from_file_location("edge_rundown", os.path.join("tools", "edge_rundown.py"))
    er = importlib.util.module_from_spec(spec); spec.loader.exec_module(er)
    assert er.prices("o1.8x/u1.74x") == {"over": 0.8, "under": 0.74}
    assert er.prices("7.13x") == {"over": 6.13}
    base = dict(player="A", team="X", stat="receptions", line="1.5", p_over="0.4", p_under="0.6")
    edge = er.prop_edges([dict(base, odds="o1.8x/u1.9x", p_over_adj="0.4", p_under_adj="0.6")], "nfl")
    assert len(edge) == 1 and "**U**" in edge[0]["text"] and edge[0]["stake"] > 0     # 0.6*0.9-0.4 = +14%
    flat = er.prop_edges([dict(base, odds="o1.8x/u1.74x", p_over_adj="0.45", p_under_adj="0.55")], "nfl")
    assert flat == []                                                                  # best side +2%: not an edge


def test_shadow_game_market50_and_compare():
    import json, shadow
    row = dict(p_win=0.65, p_lose=0.35, odds="1.83x", odds_other="1.83x", logged_at="2026-12-16T00:00:00")
    w, l = shadow.game_market50(row)
    assert 0.5 < w < 0.65 and abs(w + l - 1) < 1e-3            # pulled halfway (log-odds) toward a 50/50 market
    assert shadow.game_market50(dict(row, odds_other="")) is None   # one price: no opinion
    assert json.loads(shadow.shadow_json("game", row))["game_market50"][0] == w
    md = "\n".join(shadow.compare([dict(row, won=True, push=False), dict(row, won=False, push=False)], "game"))
    assert "since it started" in md and "| shadow" in md


def test_shadow_nba_star_out():
    import pandas as pd, shadow
    proj = pd.DataFrame(dict(name=["Star", "Mate", "Bench", "Other"], team=["SA", "SA", "SA", "BOS"],
                             mu_points=[30, 18, 16, 25], proj_min=[38, 34, 12, 36]))
    assert shadow.nba_star_out(proj, ["Mate"]) == {"SA": ["Star"]}          # bench guy too few minutes; BOS not on the board
    row = dict(p_over=0.40, p_under=0.60, p_over_adj=0.45, p_under_adj=0.55, odds="o1.8x/u1.8x", star_out=1)
    o, u = shadow.prop_star_out_mkt90(row)
    assert 0.45 < o < 0.5                                                   # 90% toward a 50/50 market
    assert shadow.prop_star_out_mkt90(dict(row, star_out="")) == (0.45, 0.55)   # unflagged: same as live


def test_shadow_nfl_props():
    import shadow
    atd = dict(stat="tds", line=0.5, p_over=0.30, p_under=0.70, odds="4.0x", pick="")
    lo, _ = shadow.SHADOWS["nfl_attd_mkt25"]["fn"](atd); hi, _ = shadow.SHADOWS["nfl_attd_mkt50"]["fn"](atd)
    assert lo > hi > 0.25 * 1 / 1.1                                   # more model weight -> closer to the model's 30%
    assert shadow.SHADOWS["nfl_attd_mkt25"]["fn"](dict(atd, stat="rec_yds", line=50.5)) is None
    yds = dict(stat="rec_yds", line=50.5, p_over=0.60, p_under=0.40, p_over_adj=0.56, p_under_adj=0.44,
               odds="o1.8x/u1.8x", consensus=45)                      # model likes over, sites say 45 < 50.5
    o, u = shadow.nfl_consensus_veto(yds)
    assert abs(o - 0.5) < 1e-3                                        # vetoed to the market (no edge)
    assert shadow.nfl_consensus_veto(dict(yds, consensus=58)) == (0.56, 0.44)   # sites agree: live stands


def test_line_bot_reads_nhl_lines(monkeypatch):
    import importlib, sys
    monkeypatch.setenv("SPORT", "nhl")
    sys.modules.pop("line_bot", None)
    lb = importlib.import_module("line_bot")
    p = lb.read_prop("Sam Reinhart 2.9x", "goals")
    assert p["stat"] == "goals" and p["line"] == 0.5                 # anytime goal: no number needed
    assert lb.read_prop("Brady Tkachuk sog 3.5", None)["stat"] == "sog"
    assert lb.teams_in("FLA BOS total 6.5") == ["FLA", "BOS"]
    sys.modules.pop("line_bot", None)


def test_norm_ignores_accents():
    import line_bot
    assert line_bot.norm("Alexis Lafrenière") == line_bot.norm("Alexis Lafreniere")


def test_nba_headings_with_spaces_and_hyphens(monkeypatch):
    import importlib, sys
    monkeypatch.setenv("SPORT", "nba")
    sys.modules.pop("line_bot", None)
    lb = importlib.import_module("line_bot")
    assert lb.stat_heading("Pts + Rebs + Asts") == "pra"
    assert lb.stat_heading("3-Pointers Made") == "threes"
    assert lb.stat_heading("Rebounds + Assists") == "ra"
    sys.modules.pop("line_bot", None)


def test_find_player_ignores_name_suffix():
    import line_bot
    players = {1: {"name": "Michael Porter Jr."}, 2: {"name": "Mikel Brown Jr."}, 3: {"name": "Morez Johnson Jr."}}
    assert line_bot.find_player("M. Brown Jr.", players) == [2]


def test_paper_trades_pick_and_settle():
    import paper
    prop = dict(date="d1", p_over=0.6, p_under=0.4, p_over_adj=0.58, p_under_adj=0.42, odds="o2.0x/u1.7x", result="over")
    assert paper.pick_prop(prop)["side"] == "over"                       # 58% at 2.0x = +16% EV
    t = paper.settle_props([prop, dict(prop, result="push")])
    assert len(t) == 1 and t[0]["won"] and abs(t[0]["units"] - 1.0) < 1e-9
    assert paper.pick_prop(dict(prop, p_over_adj=0.5, p_under_adj=0.5)) is None   # no edge at a coin flip
    total = dict(date="d1", kind="total", p_win=0.37, p_lose=0.63, odds="1.9x", odds_other="1.85x", won=False, push=False)
    g = paper.settle_games([total])                                      # under 63% at 1.85x: other side, wins when over loses
    assert len(g) == 1 and g[0]["won"] and abs(g[0]["units"] - 0.85) < 1e-9
    ml = dict(date="d1", kind="ml", p_win=0.3, p_lose=0.7, odds="2.0x", odds_other="", won=True, push=False)
    assert paper.settle_games([ml]) == []                                # moneyline: only the logged team can be picked
    rep = "\n".join(paper.report(t + g, "NBA"))
    assert "2–0" in rep and "+1.9" in rep


def test_paper_parlay_settles():
    import paper
    assert paper._leg_result("DET", "DET", "PHX", "spread", 6.5, 100, 105) is True
    assert paper._leg_result("over", "NO", "NY", "total", 223.5, 110, 120) is True
    assert paper._leg_result("TOR", "TOR", "SA", "ml", 0, 99, 100) is False


def test_nhl_recheck_labels():
    import importlib.util, pandas as pd
    spec = importlib.util.spec_from_file_location("nhl_recheck", "nhl/recheck.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    lab = m.make_label({"1": {"p_start": 0.83}})
    r = lambda **k: pd.Series(k)
    assert lab(r(player_id="1", stat="saves", line=21.5)) == "Saves 21.5 (start 83%)"
    assert lab(r(player_id="2", stat="goals", line=0.5)) == "Anytime goal"


def test_paper_slips_settle_nba_nfl_voids():
    import pandas as pd, paper
    box = pd.DataFrame([dict(pid="1", date="2026-12-16", points=12, rebounds=1, assists=3, threes=2, tds=1)])
    sc = pd.DataFrame([dict(date="2026-12-16", home="GB", away="MIA", home_score=28, away_score=7)])
    slip = lambda legs, date="2026-12-16": dict(date=date, sport="nba", id="x", multiplier="2.34", model_prob="0.5", legs=legs, note="t")
    run = lambda *a: paper.settle_slips([slip(*a)], sc, box)
    r = run("prop|1|points|9.5|A Bee;prop|1|tds|0.5|A Bee;GB|GB|MIA|spread|-5.5")[0]
    assert r["result"] == "won" and r["hit"] == 3 and abs(r["units"] - 1.34) < 1e-9 and "Bee TD" in r["hits"] and "10+ pts (12)" in r["hits"]
    r = run("prop|1|pa|15.5|A Bee;prop|9|points|9.5|C Dee")[0]
    assert r["result"] == "lost" and r["void"] == 1 and r["misses"] == "Bee 16+ p+a (15)"
    assert run("prop|9|points|9.5|C Dee")[0]["result"] == "void" and run("prop|9|points|9.5|C Dee")[0]["units"] == 0
    assert run("prop|1|points|9.5|A Bee", "2026-12-17") == []          # that day's games aren't in yet


def test_parlay_report_esym_matches_brute_force():
    import itertools, math, importlib.util
    spec = importlib.util.spec_from_file_location("pr", "tools/parlay_report.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    v = [0.6, 0.55, 0.7, 0.4, 0.5, 0.65]
    e = m.esym(v)
    for k in range(1, 6):
        assert abs(e[k] - sum(math.prod(c) for c in itertools.combinations(v, k))) < 1e-9


def test_favorites_parlays_one_game_line_per_game():
    import favorites
    c = lambda lab, game, kind="game", pc=0.5, mult=2.2: dict(sport="nhl", kind=kind, label=lab, game=game, pc=pc, mult=mult)
    pool = [c("CGY to win", "CGY@TBL"), c("CGY +1.5", "CGY@TBL", pc=0.62, mult=1.71), c("SEA to win", "SEA@CBJ"),
            c("Werenski U0.5 ast", "CBJ", kind="prop")]
    pl = favorites.best_parlays(pool)
    for p in pl.values():
        games = [x["game"] for x in p["legs"] if x["kind"] == "game"]
        assert len(games) == len(set(games))
    assert 4 not in pl and 3 in pl


def test_first_goal_probabilities_sum_to_p_any_goal():
    import importlib.util, math
    spec = importlib.util.spec_from_file_location("fg", "tools/first_goal.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    goals = lambda mu: [[0, 1], [round((1 - mu) * 1000), round(mu * 1000)]]
    D = {"players": {"1": {"team": "A", "stats": {"goals": goals(0.4)}}, "2": {"team": "A", "stats": {"goals": goals(0.2)}},
                     "3": {"team": "B", "stats": {"goals": goals(0.3)}}}}
    G = {"games": {"g": {"home": "A", "away": "B", "proj_home": 3.0, "proj_away": 2.0}}}
    total = sum(m.price(pid, D, G)[0] for pid in D["players"])
    assert abs(total - (1 - math.exp(-5.0))) < 1e-9
    assert m.read_rows("Anytime goalscorer\nX 2.5x 1.4x\nFirst Goalscorer\nE. Malkin 15.4x\nS. Crosby 15.4x") == [("E. Malkin", 15.4), ("S. Crosby", 15.4)]


def test_nhl_defense_shadow():
    import json, shadow
    row = dict(kind="ml", team="AAA", home="AAA", away="BBB", line="", pick="", shadow="")
    rows = [dict(row), dict(row, home="CCC", team="CCC")]
    shadow.nhl_team_shadows(rows, {"1": dict(home="AAA", away="BBB", def_home=3.5, def_away=2.5), "2": dict(home="CCC", away="BBB")})
    w, l_ = json.loads(rows[0]["shadow"])["nhl_defense"]
    assert w > 0.6 and abs(w + l_ - 1) < 1e-3
    assert rows[1]["shadow"] == ""                                              # no defense numbers for that game: no opinion


def test_nba_defense_shadow():
    import json, shadow
    r = dict(home="AAA", away="BBB", shadow='{"game_market50":[0.5,0.5]}', pick="", line="")
    rows = [dict(r, kind="ml", team="AAA"), dict(r, kind="ml", team="BBB"), dict(r, kind="spread", team="BBB", line=5.0),
            dict(r, kind="total", team="", line=220.0), dict(r, kind="ml", team="CCC", home="CCC")]
    shadow.nba_defense_shadow(rows, {"1": dict(home="AAA", away="BBB", def_margin=5.0, def_total=230.0, def_msd=14.0, def_tsd=18.6)})
    p = [json.loads(x["shadow"]).get("nba_defense", [None])[0] for x in rows]
    assert p[0] > 0.6 and abs(p[0] + p[1] - 1) < 1e-3 and abs(p[2] - 0.5) < 1e-6 and p[3] > 0.65 and p[4] is None
    assert "game_market50" in rows[0]["shadow"]


def test_nba_defense_ratings_adjust_for_opponents():
    import numpy as np, pandas as pd
    sys.path.insert(0, os.path.join(ROOT, "nba"))
    import team_defense
    rng = np.random.default_rng(0); off = dict(A=4, B=0, C=0, D=-4); dfn = dict(A=0, B=-6, C=6, D=0); rows = []
    for i in range(400):
        h, a = rng.choice(list("ABCD"), 2, replace=False)
        for t, o, at in ((h, a, True), (a, h, False)):
            rows.append(dict(game_date=pd.Timestamp("2026-10-01") + pd.Timedelta(days=i // 5), team=t, opp=o, home=at, off=110 + off[t] + dfn[o] + rng.normal(0, 3)))
    t = pd.DataFrame(rows); day = pd.Timestamp("2026-12-25")
    r = team_defense.ratings(t, day)
    assert r["A"][0] > r["B"][0] > r["D"][0] and r["C"][1] > r["A"][1] > r["B"][1]
    assert team_defense.ratings(t.assign(game_date=day), day) is None                  # never uses the day itself


def test_nfl_nfelo_shadow(tmp_path):
    import shadow
    f = tmp_path / "nfelo.csv"; f.write_text("season,week,away,home,home_by\n2026,16,BUF,DEN,-4.5\n")
    r = dict(kind="spread", season=2026, week=16, home="DEN", away="BUF", team="DEN", line=3.0, odds="1.9x", odds_other="1.9x",
             p_win=0.54, p_lose=0.44, p_win_raw=0.60, p_lose_raw=0.38)
    shadow._NFELO["data/nfelo.csv"] = {}; assert shadow.nfl_nfelo(r) is None               # no nfelo number: no opinion
    shadow.nfelo_home_by(r, str(f)); shadow._NFELO["data/nfelo.csv"] = shadow._NFELO[str(f)]
    w, l_ = shadow.nfl_nfelo(r); assert abs(w - l_) < 1e-6                                  # nfelo likes BUF: back to the even price
    assert shadow.nfl_nfelo(dict(r, line=5.0)) == (0.54, 0.44)                             # both like DEN +5: live chance kept
    assert shadow.nfl_nfelo(dict(r, kind="ml")) is None
    shadow._NFELO.clear()


def test_nhl_team_form():
    import pandas as pd
    sys.path.insert(0, os.path.join(ROOT, "nhl"))
    import defense
    rows = []
    for i in range(60):                                                         # AAA wins 4-2 every time
        for t, o, g in (("AAA", "BBB", 4), ("BBB", "AAA", 2)):
            rows.append(dict(season=1, game_id=i, date=pd.Timestamp("2026-10-01") + pd.Timedelta(days=i), team=t, opp=o, goals=g))
    lg, form = defense.team_form(pd.DataFrame(rows))
    assert lg == 3 and form["AAA"][0] > 0 > form["AAA"][1] and form["BBB"][1] > 0
    h, a = defense.expected("2026-12-15", "AAA", "BBB", 3.0, 3.0, lg, form)
    assert h > 3 > a
    even = dict(AAA=[0.0, 0.0], BBB=[0.0, 0.0]); good = dict(AAA=[0.2, -0.1], BBB=[0.0, 0.1])       # better chances -> more goals
    args = ("2026-12-15", "AAA", "BBB", 3.0, 3.0, lg, form)
    assert defense.expected(*args, xg=good)[0] > defense.expected(*args, xg=even)[0]
    assert defense.expected(*args, xg=good)[1] < defense.expected(*args, xg=even)[1]


def test_override_qbs(tmp_path, monkeypatch):
    import pandas as pd, props
    f = tmp_path / "qb.csv"
    f.write_text("season,week,team,player\n2026,15,MIA,Malik Willis\n2026,15,JAX,Nobody Here\n2026,14,DAL,Old Row\n")
    monkeypatch.setattr(props, "QB_OVERRIDES_PATH", str(f))
    rw = pd.DataFrame(dict(full_name=["Malik Willis", "Kyle McCord"], team=["GB", "MIA"], gsis_id=["W1", "M1"]))
    out = props._override_qbs(rw, 2026, 15)
    assert out == {"MIA": ("W1", "Malik Willis")}      # roster team lagging still matches by name; unknown ignored


def test_nba_pool_drops_traded_players_old_team(monkeypatch):
    import pandas as pd, types, sys
    sys.path.insert(0, "nba")
    import daily
    pb = pd.DataFrame(dict(season=2027, game_date=pd.to_datetime(["2026-11-01", "2026-12-15", "2026-12-15", "2026-12-16"]),
                           team=["NO", "PHX", "NO", "PHX"], pid=[1, 1, 2, 3], name=["Murray", "Murray", "A", "B"],
                           pos="G", minutes=30.0, game_id=[10, 11, 12, 11]))
    monkeypatch.setattr(daily, "team_rotation", lambda tp: (tp.game_id.drop_duplicates(), tp.groupby("pid").size(),
                                                            tp.groupby("pid").minutes.mean(), tp.drop_duplicates("pid", keep="last")))
    m = types.SimpleNamespace(pb=pb, season=2027)
    games = pd.DataFrame(dict(game_id=[1, 2], game_date=["2026-12-20"] * 2, home=["MEM", "NO"], away=["PHX", "SA"], t=["", ""]))
    out = daily.player_pool(m, games, {})
    assert set(out[out.pid == 1].team) == {"PHX"}


def test_nba_pool_moves_traded_player_after_one_game():
    import pandas as pd, types, sys
    sys.path.insert(0, "nba")
    import daily
    d = pd.date_range("2026-12-01", periods=12, freq="D")
    rows = [dict(team=t, pid=p, name=n, game_date=x, game_id=f"{t}{i}", minutes=20.0)
            for t, p, n in (("DEN", 1, "Stay"), ("LAC", 2, "Local")) for i, x in enumerate(d)]
    rows += [dict(team="DEN", pid=3, name="Gordon", game_date=x, game_id=f"DEN{i}", minutes=22.0) for i, x in enumerate(d[:11])]
    rows += [dict(team="LAC", pid=3, name="Gordon", game_date=d[11], game_id="LAC11", minutes=20.0)]
    rows += [dict(team="LAC", pid=4, name="Jones", game_date=x, game_id=f"LAC{i}", minutes=21.0) for i, x in enumerate(d[:11])]
    pb = pd.DataFrame(rows).assign(season=2027, pos="F")
    bench = pd.DataFrame([dict(team="DEN", pid=4, name="Jones", game_date=d[11], game_id="DEN11", minutes=None, season=2027, pos="F")])
    m = types.SimpleNamespace(pb=pb, pb_all=pd.concat([pb, bench]), season=2027)
    games = pd.DataFrame(dict(game_id=[1, 2], game_date=["2026-12-20"] * 2, home=["LAL", "LAC"], away=["DEN", "GS"], t=["", ""]))
    out = daily.player_pool(m, games, {}).groupby("team").name.apply(set)
    assert out["LAC"] == {"Local", "Gordon"} and out["DEN"] == {"Stay", "Jones"}


def test_nfl_game_lines_lean_on_price(monkeypatch):
    import line_bot as lb
    monkeypatch.setattr(lb, "SPORT", "nfl"); monkeypatch.setattr(lb, "ML_PRICES", {"KC": 0.8})
    g = dict(kind="spread", odds="1.8x", odds2="1.8x")
    w, l_, note = lb.blend_game(g, 0.60, 0.40, "KC")
    assert 0.51 < w < 0.54 and abs(w + l_ - 1) < 1e-9 and "Underdog 50%" in note
    w, _, note = lb.blend_game(dict(kind="ml", odds="1.8x"), 0.60, 0.40, "KC")     # the other team's price de-vigs it
    assert "Underdog 50%" in note
    assert lb.blend_game(dict(kind="ml"), 0.6, 0.4, "KC")[:2] == (0.6, 0.4)        # no price: model alone
    monkeypatch.setattr(lb, "SPORT", "nba")
    assert lb.blend_game(g, 0.6, 0.4, "KC")[:2] == (0.6, 0.4)
    monkeypatch.setattr(lb, "SPORT", "nhl")
    assert lb.nba_market_share("saves") == 0.75 and lb.nba_market_share("sog") == 0.5


def test_lead_back_override_shares():
    import pandas as pd, props
    P = pd.DataFrame(dict(tgt_share=[.1, .1, .0], car_share=[.2, .4, .15], lead_share=[.55, None, None]))
    props._renormalize_shares(P)
    assert abs(P.cs[0] - .55) < 1e-9 and P.cs.sum() <= 1 + 1e-9 and P.cs[1] < .5
    Q = P.drop(columns=["lead_share", "cs", "ts"]); props._renormalize_shares(Q)
    assert abs(Q.cs.sum() - .75 * 1.25) < 1e-9


def test_results_post_lines():
    import nightly
    l = nightly.result_line("Tyler Kolek", "NY", "pra", 21.5, "under", .92, 16, "under")
    assert l == "✅ Kolek (NY) u21.5 pra · 92% → 16"
    assert nightly.result_line("A Bee", "NY", "points", 20.0, "over", .6, 20, "push").startswith("➖")
    assert nightly.short("NY@CLE O219.5") == "NY@CLE o219.5" and nightly.short("LAC to win") == "LAC to win"
    assert l in nightly.results("nba", "2026-12-21", "head", [l], "2026-12-22")
    assert nightly.results("nba", "2026-12-21", "head", [l], "2026-12-25") is None


def test_groups_only_count_new_picks():
    import importlib.util, pandas as pd
    spec = importlib.util.spec_from_file_location("pr", "tools/parlay_report.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    t = lambda day, p, mult, won: dict(day=day, p=p, mult=mult, won=won, units=mult - 1 if won else -1.0)
    d = pd.DataFrame([t("2026-12-21", .75, 1.5, True), t("2026-12-22", .75, 1.5, False), t("2026-12-23", .50, 2.5, True), t("2026-12-23", .55, 2.0, True)])
    md = "\n".join(m.groups_md(d))
    assert "70%+ chance** · 1 of 100" in md and "New: 0–1" in md and "Before Dec 22: 1–0" in md
    assert "EV 20–30%** · 1 of 100" in md and "Everything else since Dec 22: 1–0" in md


def test_plays_by_sport_then_mixed():
    import favorites as F
    c = lambda sp, lab, mult=2.2: dict(sport=sp, kind="game", label=lab, text=f"{lab} @{mult:g}x", game=lab[:3], pc=0.5, p=.55, ev=.2, evc=.1, mult=mult)
    good = [c("nba", "LAC to win"), c("nba", "CHI to win"), c("nhl", "VAN to win", 2.1)]
    m = F.best_parlays(good, mixed=True)
    assert all(len({x["sport"] for x in p["legs"]}) > 1 for p in m.values()) and set(m) == {2, 3}
    md = "\n".join(F.render("2026-12-21", good, good, dict(nba=F.best_parlays(good[:2]), mixed=m), {"nba", "nhl"}))
    assert md.index("NBA") < md.index("🏒 NHL") < md.index("🔀 Mixed") and "✅ ⭐ LAC to win @2.2x" in md and "NFL" not in md


def test_nba_dvp_shadow_logged_beside_live(monkeypatch):
    import json, line_bot as lb
    monkeypatch.setattr(lb, "SPORT", "nba"); monkeypatch.setattr(lb, "nba_market_share", lambda s: 0.5)
    monkeypatch.setattr(lb, "LABEL", {"assists": "AST"})
    D = dict(season=2027, week="2026-12-22", date="2026-12-22", players={"1": dict(
        name="A Bee", team="PHX", stats=dict(assists=[[3, 6], [50, 50]]), dvp=dict(assists=[[3, 6], [40, 60]]))})
    p = dict(player_text="A Bee", stat="assists", line=4.5, pick="", profit=None, over_px=("1.8x", 0.8), under_px=("1.8x", 0.8), odds=None)
    try:
        _, row = lb.check_prop_line("x", p, D, "0")
    except KeyError as e:
        raise AssertionError(f"prop fields changed: {e}")
    sh = json.loads(row["shadow"])["nba_dvp"]
    assert row["p_over"] == 0.5 and row["p_over_adj"] == 0.5 and sh == [0.6, 0.4]       # raw, not blended
    import shadow
    r = dict(row, p_over_adj=0.52, p_under_adj=0.48, odds="o1.8x/u1.8x", won=True, push=False, logged_at="2026-12-23")
    shadow.VERDICTS.clear(); shadow.compare([r], "nba_prop")
    assert any("nba_dvp" in v and "0.511 vs 0.693" in v for v in shadow.VERDICTS)      # graded against the model's own 50%


def test_shortest_range():
    from pricing import shortest_range
    assert shortest_range([[0, 1, 2, 3, 4], [50, 30, 12, 5, 3]]) == (0, 2)          # old 5%-each-end cut gave 0-3
    assert shortest_range([[3, 1, 2], [5, 5, 90]]) == (2, 2)
    assert shortest_range([[7], [10]]) == (7, 7)


def test_nfl_dvp_factors_and_scaling():
    import numpy as np, pandas as pd, nfl_dvp
    v = pd.DataFrame([dict(week=w, opp=o, pos="TE", stat="receptions", actual=a, mean=5.0)
                      for w in range(1, 9) for o, a in (("CAR", 6.0), ("NE", 4.0))])
    f = nfl_dvp.factors(v).set_index("opp").factor
    assert 1 < f["CAR"] < 1.05 and 0.95 < f["NE"] < 1                               # soft up, tough down, both small
    x = nfl_dvp.scaled(np.full(20000, 5), 1.04, np.random.default_rng(0))
    assert abs(x.mean() - 5.2) < 0.02 and set(x) <= {5, 6}


def test_plays_update_finds_new_dropped_and_out(monkeypatch):
    import pandas as pd, line_bot as lb, plays_update as pu
    monkeypatch.setattr(lb, "nba_market_share", lambda s: 0.0); monkeypatch.setattr(pu, "SPORT", "nba"); monkeypatch.setattr(lb, "SPORT", "nba")
    G = dict(games={"1": dict(home="GS", away="DAL", tip="2026-12-22T20:30:00-07:00", margin=[[-5, 5], [35, 65]], total=[[220, 230], [50, 50]])})
    prop = lambda pid, name, po: ("prop", dict(player_id=pid, player=name, team="GS", stat="points", line=9.5, odds="o1.8x/u1.8x", p_over=po, p_under=1 - po))
    ml = ("game", dict(kind="ml", team="GS", home="GS", away="DAL", line=None, odds="1.8x", p_win=.5, p_lose=.5))
    rows = [prop("1", "A Up", .5), prop("2", "B Down", .65), prop("3", "C Out", .65), ml]
    D = dict(players={"1": dict(stats=dict(points=[[5, 15], [30, 70]])), "2": dict(stats=dict(points=[[5, 15], [50, 50]]))})
    now, sh = pd.Timestamp("2026-12-22T22:00Z"), dict(prop=1.0, game=1.0)
    new, warn, dropped, out, st = pu.compare(rows, D, G, {}, sh, now)
    assert {c["label"] for c in new} == {"A Up points O9.5", "GS to win"} and not warn
    assert len(dropped) == 1 and "B Down" in dropped[0] and len(out) == 1 and "C Out" in out[0]
    again = pu.compare(rows, D, G, st, sh, now)
    assert not any(again[:4])                                                              # nothing new: stays quiet
    assert not any(pu.compare(rows, D, G, {}, sh, pd.Timestamp("2026-12-23T04:00Z"))[:4])    # game under way: ignored
    assert "New plays (2)" in pu.render(new, warn, dropped, out, now)
    # already a play, then it jumps past +30%: warn once, even though the pick is the same
    dal = ("game", dict(kind="ml", team="DAL", home="GS", away="DAL", line=None, odds="2.2x", p_win=.5, p_lose=.5))
    G["games"]["1"]["margin"] = [[-5, 5], [65, 35]]
    _, w, _, _, st = pu.compare([dal], D, G, {}, sh, now)
    assert len(w) == 1 and not any(pu.compare([dal], D, G, st, sh, now)[:4])


def test_nhl_back_to_back_and_empty_net():
    import importlib.util, pandas as pd, pytest, shadow
    marg, tot = shadow.nhl_game_probs(3.1, 3.1)
    assert abs(sum(marg.values()) - 1) < 1e-9 and abs(sum(tot.values()) - 1) < 1e-9
    assert 0.695 < sum(p for m, p in marg.items() if m > -1.5) < 0.735                     # was ~0.735 before the empty-net fix
    pytest.importorskip("scipy")
    spec = importlib.util.spec_from_file_location("nhl_model", "nhl/model.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    g = pd.DataFrame([(1, "STL", "2026-12-21"), (1, "FLA", "2026-12-21"), (2, "STL", "2026-12-22"), (2, "TBL", "2026-12-22"), (3, "TBL", "2026-12-20")],
                     columns=["game_id", "team", "date"]); g["date"] = pd.to_datetime(g.date)
    b = m.back_to_back(g)
    assert b[(2, "STL")] and not b[(2, "TBL")] and not b[(1, "STL")]


def test_favorites_follow_the_latest_recheck():
    import favorites as F
    r = dict(kind="ml", team="CBJ", home="CBJ", away="MTL", line=None, odds="2.36x")
    assert F.current_pick("game", r, dict(label="", ev=-.01, text="")) is None
    p = F.current_pick("game", r, dict(label="CBJ to win", ev=.10, text="x"))
    assert p["side"] == "this" and abs(p["p"] - 1.10 / 2.36) < 1e-9
    s = dict(kind="spread", team="STL", home="TBL", away="STL", line=1.5, odds="1.68x", odds_other="2.09x")
    assert F.current_pick("game", s, dict(label="TBL -1.5", ev=.07, text="x"))["profit"] == 2.09 - 1


def test_named_back_on_practice_squad_counts_as_active(monkeypatch):
    import pandas as pd, props
    m = props.Props.__new__(props.Props); m.c = {"ESPN_NEWS": False}
    m.inj = pd.DataFrame(columns=["season", "week", "gsis_id", "team", "report_status"])
    rw = pd.DataFrame([dict(gsis_id="a", team="HOU", status="ACT", full_name="A"), dict(gsis_id="b", team="HOU", status="DEV", full_name="B"),
                       dict(gsis_id="c", team="HOU", status="DEV", full_name="C")])
    monkeypatch.setattr(props, "_override_outs", lambda *a: set()); monkeypatch.setattr(props, "_override_qbs", lambda *a: {})
    monkeypatch.setattr(props, "_override_rbs", lambda *a: {"b": 0.4})
    active, _, _ = m._availability(rw, None, 2026, 16)
    assert set(active.player_id) == {"a", "b"}


def test_nhl_game_probs_even_teams():
    import shadow
    marg, tot = shadow.nhl_game_probs(3.0, 3.0)
    assert abs(sum(marg.values()) - 1) < 1e-9 and 0 not in marg                  # OT: no ties
    row = dict(kind="ml", team="AAA", home="AAA", away="BBB", line="", pick="", shadow="")
    w, l_ = shadow.nhl_row_probs(row, marg, tot)
    assert abs(w + l_ - 1) < 1e-9 and 0.50 < w < 0.53                              # even teams, 52% OT edge at home


def test_nba_minutes_shadow(monkeypatch):
    import sys, json, line_bot as lb
    if "nba" not in sys.path: sys.path.insert(0, "nba")
    import minutes_shadow as M
    mu = dict(points=20.0, rebounds=6.0, assists=5.0, threes=2.0)
    assert M.means(34, mu) == {} and M.means(float("nan"), mu) == {}                     # 34 or under: live is left alone
    a = M.means(38, mu)
    assert 33 < M.expected(38) < 34 and 18 < a["points"] < 20 and 5 < a["rebounds"] < 5.5
    assert abs(a["pra"] - a["points"] - a["rebounds"] - a["assists"]) < 1e-9
    monkeypatch.setattr(lb, "SPORT", "nba"); monkeypatch.setattr(lb, "nba_market_share", lambda s: 0.5)
    monkeypatch.setattr(lb, "LABEL", {"assists": "AST"})
    D = dict(season=2027, week="w", date="d", players={"1": dict(name="A Bee", team="PHX", stats=dict(assists=[[3, 6], [50, 50]]),
             dvp=dict(assists=[[3, 6], [40, 60]]), mins=dict(assists=[[3, 6], [70, 30]]))})
    p = dict(player_text="A Bee", stat="assists", line=4.5, pick="", profit=None, over_px=("1.8x", 0.8), under_px=("1.8x", 0.8), odds=None)
    row = lb.check_prop_line("x", p, D, "0")[1]
    assert json.loads(row["shadow"]) == {"nba_dvp": [0.6, 0.4], "nba_minutes": [0.3, 0.7]} and row["p_over"] == 0.5


def test_nba_props_pull_window_uses_real_time(tmp_path, monkeypatch, capsys):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "nba"))
    import props_pull as pp
    from datetime import datetime
    at = lambda h, m: datetime(2027, 1, 31, h, m, tzinfo=pp.MT)
    assert [pp.window(at(*t)) for t in ((7, 59), (8, 0), (12, 59), (13, 0), (15, 29), (15, 30), (19, 59), (20, 0))] == \
        [None, "early", "early", None, None, "late", "late", None]
    monkeypatch.setattr(pp, "OUT_DIR", str(tmp_path))
    monkeypatch.setenv("NOW", "2026-12-31T22:02:42+00:00")       # the run that was mislabeled "late" on Dec 31
    assert pp.main("auto") == 0 and not list(tmp_path.iterdir())
    assert "outside" in capsys.readouterr().out
