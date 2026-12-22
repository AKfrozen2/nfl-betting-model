import math
"""Shared pricing helpers: simulated distributions -> probabilities, payout text -> profit, EV and its labels.

Standard library only, because line_bot.py must start in seconds on GitHub Actions (no pandas import).
"""
import csv
import os

# Confidence labels use whole percents, so 0.5499 shows as 55% and gets 🟡 (matches the % the reader sees).
STRONG_LEAN_PCT = 60   # 🟢
LEAN_PCT = 55          # 🟡

# Weeks 11-12: model edges above +30% won only 46% (-12% ROI): usually news/role changes the model hasn't caught.
BIG_EV = 0.30
CLEAR_EV = 0.05        # |EV| under this is a coin flip at the price: ➖


def confidence_mark(p):
    pct = round(p * 100)
    return "🟢" if pct >= STRONG_LEAN_PCT else ("🟡" if pct >= LEAN_PCT else "⚪")


def ev_mark(ev):
    return "⚠️" if ev > BIG_EV else ("✅" if ev > CLEAR_EV else ("➖" if ev > -CLEAR_EV else "❌"))


def big_ev_note(ev):
    return " · _too big to trust: check news / role change_" if ev > BIG_EV else ""


def expected_value(p_win, p_lose, profit):
    """EV per $1 staked. Pushes (neither win nor lose) return the stake, so they don't enter."""
    return p_win * profit - p_lose


def break_even(profit):
    """Win probability needed for zero EV at this payout."""
    return 1 / (1 + profit)


def price_distribution(dist, line):
    """dist = [values, counts] from the simulations. Returns (P(over), P(under), median); ties with the line are pushes."""
    values, counts = dist
    n = sum(counts)
    over = sum(c for v, c in zip(values, counts) if v > line) / n
    under = sum(c for v, c in zip(values, counts) if v < line) / n
    seen, median = 0, values[-1]
    for v, c in zip(values, counts):
        seen += c
        if seen >= n / 2:
            median = v
            break
    return over, under, median


def american_profit(odds):
    """+150 -> 1.50, -130 -> 0.769 (profit per $1 staked)."""
    return odds / 100 if odds > 0 else 100 / abs(odds)


def profit_from_text(txt):
    """'1.83x' (payout multiplier) or '+150' / '-130' (American) -> profit per $1. None if unreadable."""
    txt = str(txt).strip()
    try:
        if txt.endswith("x"):
            return float(txt[:-1]) - 1
        return american_profit(int(txt))
    except ValueError:
        return None


def two_sided_profits(txt):
    """'o1.86x/u1.73x' (as the line bot logs both prices) -> (over_profit, under_profit); None if not two-sided.
    A side that can't be read comes back as None."""
    if not isinstance(txt, str) or "/" not in txt:
        return None
    over, under = txt.split("/", 1)
    return profit_from_text(over[1:]), profit_from_text(under[1:])


MARKET_WEIGHT = 0.5   # NBA props: share of the market's price in the adjusted % (live grading, Nov 24-Dec 7: the price
                      # alone predicted results better than the model alone; a 50/50 mix beat the model on both halves)


UD_OVERROUND = 1.10   # Underdog NBA props: both sides' 1/payout add to ~110% (1,728 two-sided lines logged through Dec 8)


def market_blend(p_over, p_under, over_profit, under_profit=None, w=MARKET_WEIGHT):
    """Model chances + both sides' payouts -> (adjusted over, adjusted under, market's over %).
    The market's chance is its no-vig price (each side's 1/payout, rescaled to 100%); the mix is in log-odds.
    Push chance stays the model's."""
    io = 1 / (1 + over_profit)
    if under_profit is None:            # one side offered: strip Underdog's usual margin
        mkt = min(io / UD_OVERROUND, 0.99)
    else:
        iu = 1 / (1 + under_profit)
        mkt = io / (io + iu)
    decided = p_over + p_under
    if decided <= 0:
        return p_over, p_under, mkt
    lo = lambda x: math.log(min(max(x, 1e-4), 1 - 1e-4) / (1 - min(max(x, 1e-4), 1 - 1e-4)))
    mix = 1 / (1 + math.exp(-((1 - w) * lo(p_over / decided) + w * lo(mkt))))
    return mix * decided, (1 - mix) * decided, mkt


KELLY_FRACTION, KELLY_CAP = 0.25, 0.02   # quarter Kelly, never more than 2% of bankroll on one bet


def kelly_stake(p_win, p_lose, profit, frac=KELLY_FRACTION, cap=KELLY_CAP):
    """Suggested stake as a share of bankroll: fractional Kelly on the (market-adjusted) chances, capped.
    Pushes return the stake, so only win vs. lose enter. 0 when there's no edge."""
    if not profit or profit <= 0 or p_win + p_lose <= 0:
        return 0.0
    q = p_win / (p_win + p_lose)
    f = (q * profit - (1 - q)) / profit
    return max(0.0, min(cap, f * frac))


def dist_quantile(dist, q):
    """q-quantile of a simulated distribution [[values], [counts]] (smallest value with cumulative share >= q)."""
    values, counts = dist
    pairs = sorted(zip(values, counts))
    total, run = sum(c for _, c in pairs), 0
    for v, c in pairs:
        run += c
        if run >= q * total:
            return v
    return pairs[-1][0]


def shortest_range(dist, share=0.90):
    """Narrowest [low, high] holding at least `share` of a simulated distribution [[values], [counts]].
    Cutting 5% off each end overshoots on small whole numbers (0-3 threes held 98%); this doesn't waste that room."""
    pairs = sorted(zip(*dist))
    need, best, run, j = share * sum(c for _, c in pairs) - 1e-9, None, 0, 0
    for i, (low, c) in enumerate(pairs):
        while j < len(pairs) and run < need:
            run += pairs[j][1]; j += 1
        if run < need:
            break
        if best is None or pairs[j - 1][0] - low < best[1] - best[0]:
            best = (low, pairs[j - 1][0])
        run -= c
    return best


def append_csv_rows(path, rows):
    """Append rows to a CSV log, widening the header if new columns appeared (old rows get blanks)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = list(csv.DictReader(open(path))) if os.path.exists(path) else []
    fields = list(dict.fromkeys([*(old[0].keys() if old else []), *rows[0].keys()]))
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, restval="")
        writer.writeheader()
        writer.writerows(old + rows)
