import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "nba"))
import daily


def test_overrides_only_for_the_day(tmp_path):
    f = tmp_path / "o.csv"
    f.write_text("date,team,player,status\n2027-01-01,DAL,Cooper Flagg,out\n2027-01-02,DAL,Max Christie,in\n")
    assert daily.overrides("2027-01-01", f) == {("DAL", "cooper flagg"): "out"}
    assert daily.overrides("2027-01-03", tmp_path / "none.csv") == {}


def test_traded_player_moves_until_his_first_box_score(tmp_path):
    import pandas as pd
    f = tmp_path / "o.csv"
    f.write_text("date,team,player,status\n2027-01-02,GS,Anthony Davis,traded\n")
    assert daily.trades("2027-01-01", f) == []
    moves = daily.trades("2027-01-05", f)
    box = pd.DataFrame(dict(name=["Anthony Davis"] * 2, pid=[7, 7], team=["WSH"] * 2, minutes=[34.0, None],
                            game_date=pd.to_datetime(["2026-12-26", "2026-12-28"])))
    cur, share = daily.move_traded(box, pd.Series({7: "WSH"}), {}, moves)
    assert cur[7] == "GS" and share[7] == 0.5
    later = pd.concat([box, box.tail(1).assign(team="GS", game_date=pd.Timestamp("2027-01-02"))])
    cur, share = daily.move_traded(later, pd.Series({7: "GS"}), {7: 1.0}, moves)
    assert share[7] == 1.0
