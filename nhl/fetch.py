"""Download NHL regular-season box scores (skaters + goalies) from the NHL's public API into data/nhl/.

    python nhl/fetch.py 20232024 20242025 20252026 20262027

Game ids are {season}02{0001..1312}. Finished games only; seasons already complete on disk are skipped, the current
season is topped up. Output: data/nhl/skaters_{season}.csv.gz and goalies_{season}.csv.gz (one row per player-game).
"""
import csv, gzip, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT = "data/nhl"
API = "https://api-web.nhle.com/v1/gamecenter/{gid}/boxscore"
SK = ["game_id", "date", "team", "opp", "home", "player_id", "name", "pos", "toi", "goals", "assists", "points", "sog",
      "ppg", "hits", "blocks", "shifts", "pim", "plus_minus"]
GO = ["game_id", "date", "team", "opp", "home", "player_id", "name", "starter", "toi", "shots_against", "saves",
      "goals_against", "decision", "team_goals", "opp_goals"]


def secs(t):
    try:
        m, s = str(t).split(":"); return int(m) * 60 + int(s)
    except Exception:
        return 0


def get(gid):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(API.format(gid=gid), headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            time.sleep(2 * (attempt + 1))
        except Exception:
            time.sleep(2 * (attempt + 1))
    return None


def rows(b):
    if not b or b.get("gameState") not in ("OFF", "FINAL"):
        return [], []
    sk, go = [], []
    date = b.get("gameDate")
    for side, other, home in (("homeTeam", "awayTeam", 1), ("awayTeam", "homeTeam", 0)):
        t, o = b[side]["abbrev"], b[other]["abbrev"]
        tg, og = b[side].get("score"), b[other].get("score")
        ps = b.get("playerByGameStats", {}).get(side, {})
        for grp in ("forwards", "defense"):
            for p in ps.get(grp, []):
                sk.append(dict(game_id=b["id"], date=date, team=t, opp=o, home=home, player_id=p["playerId"],
                               name=p.get("name", {}).get("default", ""), pos=p.get("position", ""), toi=secs(p.get("toi")),
                               goals=p.get("goals", 0), assists=p.get("assists", 0), points=p.get("points", 0), sog=p.get("sog", 0),
                               ppg=p.get("powerPlayGoals", 0), hits=p.get("hits", 0), blocks=p.get("blockedShots", 0),
                               shifts=p.get("shifts", 0), pim=p.get("pim", 0), plus_minus=p.get("plusMinus", 0)))
        for p in ps.get("goalies", []):
            go.append(dict(game_id=b["id"], date=date, team=t, opp=o, home=home, player_id=p["playerId"],
                           name=p.get("name", {}).get("default", ""), starter=int(bool(p.get("starter"))), toi=secs(p.get("toi")),
                           shots_against=p.get("shotsAgainst", 0), saves=p.get("saves", 0), goals_against=p.get("goalsAgainst", 0),
                           decision=p.get("decision", ""), team_goals=tg, opp_goals=og))
    return sk, go


def write(path, fields, data):
    with gzip.open(path, "wt", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(data)


def season(s, current):
    sk_path, go_path = f"{OUT}/skaters_{s}.csv.gz", f"{OUT}/goalies_{s}.csv.gz"
    if os.path.exists(sk_path) and not current:
        print(f"{s}: on disk, skipped"); return
    ids = [int(f"{s[:4]}02{n:04d}") for n in range(1, 1313)]
    old_sk, old_go = [], []
    if os.path.exists(sk_path):                          # top-up: keep finished games, fetch only the rest
        with gzip.open(sk_path, "rt") as f: old_sk = list(csv.DictReader(f))
        with gzip.open(go_path, "rt") as f: old_go = list(csv.DictReader(f))
        have = {int(r["game_id"]) for r in old_go}
        ids = [g for g in ids if g not in have]
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(lambda g: rows(get(g)), ids))
    sk = old_sk + [r for a, _ in res for r in a]; go = old_go + [r for _, b in res for r in b]
    games = len({r["game_id"] for r in go})
    write(sk_path, SK, sk); write(go_path, GO, go)
    print(f"{s}: {games} finished games, {len(sk)} skater rows, {len(go)} goalie rows")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    seasons = sys.argv[1:] or ["20232024", "20242025", "20252026", "20262027"]
    for i, s in enumerate(seasons):
        season(s, current=(i == len(seasons) - 1))
