import pandas as pd
from nfl_data import add_zero_games
from props_report import thin_backfields

IDS = pd.DataFrame(dict(gsis_id=["a", "b", "c", "d", "e"], pfr_id=["pa", "pb", "pc", "pd", "pe"]))
PS = pd.DataFrame([dict(player_id="a", player_display_name="A", position="WR", team="LA", season=2026, week=16, receptions=3, receiving_yards=30.0)])
SN = pd.DataFrame([dict(pfr_player_id=i, player=i, position=p, team=t, season=2026, week=16, offense_snaps=n) for i, p, t, n in
                   (("pa", "WR", "LA", 40), ("pb", "TE", "LAR", 26), ("pc", "WR", "LA", 0), ("pd", "WR", "SEA", 30), ("pe", "T", "LA", 60))])


def test_played_without_stats_gets_zeros():
    d = add_zero_games(PS, SN, IDS)
    assert set(d.player_id) == {"a", "b"}          # c: no snaps (still void) · d: his game's box score isn't in · e: lineman
    b = d[d.player_id == "b"].iloc[0]
    assert b.receptions == 0 and b.receiving_yards == 0 and b.week == 16
    assert d[d.player_id == "a"].receptions.iloc[0] == 3
    assert len(add_zero_games(d, SN, IDS)) == 2    # running it twice changes nothing


def test_thin_backfield_flagged():
    row = lambda t, p, n, c: dict(team=t, pos=p, player=n, carries=c)
    p = pd.DataFrame([row("CIN", "RB", "Backup", 7), row("CIN", "RB", "Third", 1), row("CIN", "QB", "Qb", 9),
                      row("KC", "RB", "Lead", 16), row("KC", "RB", "Two", 5), row("DET", "WR", "Wr", 0)])
    out = thin_backfields(p)
    assert len(out) == 2 and out[0] == "CIN backs: only 8 carries projected (Backup 7, Third 1)" and "no backs listed" in out[1]
