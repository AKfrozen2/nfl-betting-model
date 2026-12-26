import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "nhl"))
import pandas as pd
import injuries as I

ROS = {1: dict(name="Star Wing", pos="R"), 2: dict(name="Depth Guy", pos="C"), 3: dict(name="Spare Fwd", pos="L"),
       4: dict(name="Hurt Spare", pos="L"), 5: dict(name="Blue Liner", pos="D"), 6: dict(name="Extra Dman", pos="D")}


def past():
    r = [(10, "2026-12-10", 4, 15), (10, "2026-12-10", 6, 12), (11, "2026-12-15", 3, 9), (11, "2026-12-15", 1, 20),
         (12, "2026-12-22", 1, 20), (12, "2026-12-22", 2, 8), (12, "2026-12-22", 5, 22)]
    return pd.DataFrame(r, columns=["game_id", "date", "player_id", "toi"]).assign(date=lambda d: pd.to_datetime(d.date))


def go(inj={}, ovr={}):
    return I.lineup(past(), ROS, "AAA", "2026-12-26", inj, ovr)


def test_nothing_changes_without_news():
    assert set(go()[0]) == {1, 2, 5} and go()[1] == [] and go()[2] == {"F": 0, "D": 0}


def test_out_player_is_replaced_by_a_healthy_same_group_skater():
    ids, _, holes = go({I.key("Star Wing", "R"): "Injured Reserve", I.key("Hurt Spare", "L"): "Out"})
    assert set(ids) == {2, 3, 5} and holes["F"] == 0


def test_day_to_day_stays_and_override_wins():
    d2d = {I.key("Star Wing", "R"): "Day-To-Day"}
    assert 1 in go(d2d)[0]
    assert 1 not in go(d2d, {("AAA", "star wing"): "out"})[0]


def test_returning_player_bumps_the_lightest_forward():
    ids = go({I.key("Hurt Spare", "L"): "Injured Reserve"}, {("AAA", "hurt spare"): "in"})[0]
    assert set(ids) == {1, 4, 5}


def test_unfilled_slot_is_counted():
    out = {I.key(ROS[i]["name"], ROS[i]["pos"]): "Out" for i in (1, 3, 4)}
    assert go(out)[2]["F"] == 1


def test_same_name_different_position_and_accents():
    assert I.key("Elias Pettersson", "C") != I.key("Elias Pettersson", "D")
    assert I.key("Matt Boldy", "L") == I.key("Matthew Boldy", "LW")
    assert I.key("Juraj Slafkovský", "L") == I.key("Juraj Slafkovsky", "LW")


def test_parse():
    d = {"injuries": [{"injuries": [{"status": "Out", "athlete": {"displayName": "Jordan Kyrou", "position": {"abbreviation": "RW"}}},
                                    {"status": "Out", "athlete": {"displayName": "No Position"}}]}]}
    assert I.parse(d) == {I.key("Jordan Kyrou", "R"): "Out"}
