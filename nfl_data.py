"""Resilient nflverse loaders: if a Parquet release file is missing (it happens during re-uploads), fall back to CSV."""
import io, urllib.request
import pandas as pd
import polars as pl
import nflreadpy as nfl

# Every nflreadpy download: if the parquet is missing or half-uploaded (nflverse re-uploads files on Tuesdays),
# retry the same file as CSV. Importing this module turns the fallback on for nflmodel / props / report.
try:
    from nflreadpy.downloader import NflverseDownloader
    from nflreadpy.config import DataFormat
    if not getattr(NflverseDownloader.download, "_csv_fallback", False):
        _orig_download = NflverseDownloader.download

        def _download(self, repository, path, format=DataFormat.PARQUET, **kwargs):
            try:
                return _orig_download(self, repository, path, format=format, **kwargs)
            except Exception as e:
                if format != DataFormat.PARQUET:
                    raise
                print(f"nflverse parquet failed for {path} ({str(e)[:80]}); retrying as CSV")
                url = self._build_url(repository, path, DataFormat.CSV)
                for attempt in range(3):                      # GitHub's signed download links occasionally expire mid-redirect
                    try:
                        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "nfl-model"}), timeout=120) as r:
                            return pl.from_pandas(pd.read_csv(io.BytesIO(r.read()), low_memory=False))
                    except Exception as e2:
                        if attempt == 2:
                            raise
                        print("CSV retry after:", str(e2)[:80])
        _download._csv_fallback = True
        NflverseDownloader.download = _download
except Exception as _e:      # nflreadpy internals changed: fall back to the per-loader fallbacks below
    print("nflverse CSV fallback not installed:", _e)

SCHED_CSV = ["https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv",
             "https://raw.githubusercontent.com/nflverse/nfldata/master/data/games.csv"]


def load_schedules(seasons):
    """Same as nflreadpy.load_schedules(seasons) but survives a missing games.parquet. Returns a polars DataFrame."""
    try:
        return nfl.load_schedules(seasons)
    except Exception as e:
        print("schedules parquet unavailable, using CSV fallback:", str(e)[:120])
    for url in SCHED_CSV:
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                df = pd.read_csv(io.BytesIO(r.read()), low_memory=False)
            df = df[df.season.isin(list(seasons))]
            return pl.from_pandas(df)
        except Exception as e:
            print("fallback failed:", url, str(e)[:120])
    raise RuntimeError("could not load NFL schedules from any source")


def load_injuries(seasons):
    """nflreadpy.load_injuries with a per-season CSV fallback (the parquet can be missing or half-uploaded)."""
    try:
        return nfl.load_injuries(seasons)
    except Exception as e:
        print("injuries parquet unavailable, using CSV fallback:", str(e)[:120])
    frames = []
    for s in seasons:
        url = f"https://github.com/nflverse/nflverse-data/releases/download/injuries/injuries_{s}.csv"
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                frames.append(pd.read_csv(io.BytesIO(r.read()), low_memory=False))
        except Exception as e:
            print("injuries CSV failed for", s, str(e)[:120])
    if not frames:
        raise RuntimeError("could not load NFL injuries from any source")
    return pl.from_pandas(pd.concat(frames, ignore_index=True))


def add_zero_games(ps, snaps=None, ids=None):
    """Box scores leave out anyone who played but never got a target, carry or pass (30-50 a week), so his lines looked
    like "didn't play". Adds a row of zeros for each QB/RB/WR/TE with an offensive snap and no box-score row, only for
    teams whose box score is in. ps: load_player_stats as pandas; snaps / ids are loaded when not given (tests pass them).
    If snap counts can't be loaded, ps comes back unchanged."""
    if ps.empty:
        return ps
    try:
        if snaps is None:
            snaps = nfl.load_snap_counts(sorted(int(s) for s in ps.season.unique())).to_pandas()
        if ids is None:
            ids = nfl.load_players().to_pandas()
    except Exception as e:
        print("::warning::snap counts unavailable, players with no stats stay void:", str(e)[:120])
        return ps
    fix = lambda t: t.replace({"LAR": "LA"})
    ids = ids[["gsis_id", "pfr_id"]].dropna().drop_duplicates("pfr_id")
    z = snaps[(snaps.offense_snaps > 0) & snaps.position.isin(["QB", "RB", "FB", "WR", "TE"])]
    z = z.merge(ids, left_on="pfr_player_id", right_on="pfr_id")
    z = z.assign(team=fix(z.team))
    have = set(zip(ps.player_id, ps.season, ps.week))
    done = set(zip(fix(ps.team), ps.season, ps.week))
    keep = [(p, s, w) not in have and (t, s, w) in done for p, s, w, t in zip(z.gsis_id, z.season, z.week, z.team)]
    z = z[keep].drop_duplicates(["gsis_id", "season", "week"])
    if z.empty:
        return ps
    new = pd.DataFrame({"player_id": z.gsis_id, "player_display_name": z.player, "position": z.position, "team": z.team,
                        "season": z.season, "week": z.week})
    new = new[[c for c in new if c in ps]]
    for c in ps.select_dtypes("number"):
        if c not in new:
            new[c] = 0
    return pd.concat([ps, new], ignore_index=True)
