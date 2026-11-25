"""Resilient nflverse loaders: if a Parquet release file is missing (it happens during re-uploads), fall back to CSV."""
import io, urllib.request
import pandas as pd
import polars as pl
import nflreadpy as nfl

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
