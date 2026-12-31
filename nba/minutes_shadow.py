"""Shadow `nba_minutes`: pull big minutes projections back toward what players really get.

32 slates, Nov 24 - Dec 30, 2026: players projected 34-37 min played ~2 fewer, 37+ played 5.5 fewer (mostly stars with
teammates out). Everyone at 34 or under was within a minute, so they're left alone. Fit on each half and checked on the
other, players over 34: average miss in minutes 4.8 -> 3.7, points 6.10 -> 5.95 and 5.77 -> 5.59, rebounds 2.17 -> 2.07 and
2.10 -> 1.98, assists 1.80 -> 1.79 and 1.84 -> 1.81. Numbers below use all 32 slates and are frozen Dec 31, 2026, so
lines logged after that are a clean test. Paper only: live prices don't use it."""
FROM, AT, SLOPE = 34, 32.9, 0.16               # over 34 projected: expect AT + SLOPE x (projection - 34)
# How much of the lost time a stat loses: scoring and passing hold up better in fewer minutes than rebounds do.
POWER = dict(points=0.50, rebounds=0.95, assists=0.35, threes=0.50)
PARTS = dict(pra=("points", "rebounds", "assists"), pr=("points", "rebounds"), pa=("points", "assists"), ra=("rebounds", "assists"))


def expected(proj_min):
    return proj_min if proj_min <= FROM else min(proj_min, AT + SLOPE * (proj_min - FROM))


def means(proj_min, mu):
    """{stat: adjusted mean} for a player projected over FROM minutes, else {}. mu: {stat: live mean}."""
    if not proj_min > FROM:
        return {}
    k = expected(proj_min) / proj_min
    out = {s: mu[s] * k ** p for s, p in POWER.items() if s in mu}
    out.update({c: sum(out[s] for s in parts) for c, parts in PARTS.items() if all(s in out for s in parts)})
    return out
