import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "nba"))
import daily


def test_overrides_only_for_the_day(tmp_path):
    f = tmp_path / "o.csv"
    f.write_text("date,team,player,status\n2027-01-01,DAL,Cooper Flagg,out\n2027-01-02,DAL,Max Christie,in\n")
    assert daily.overrides("2027-01-01", f) == {("DAL", "cooper flagg"): "out"}
    assert daily.overrides("2027-01-03", tmp_path / "none.csv") == {}
