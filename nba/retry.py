"""Retry flaky sportsdataverse downloads (GitHub release links sometimes come back expired: HTTP 618 jwt:expired)."""
import time


def retry(fn, *args, tries=5, wait=15, **kwargs):
    for i in range(tries):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            if i == tries - 1:
                raise
            print(f"download failed ({str(e)[:70]}); retry {i + 1}/{tries - 1} in {wait * (i + 1)}s")
            time.sleep(wait * (i + 1))
