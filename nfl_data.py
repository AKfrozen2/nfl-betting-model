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
