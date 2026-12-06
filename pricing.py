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


def append_csv_rows(path, rows):
    """Append rows to a CSV log, widening the header if new columns appeared (old rows get blanks)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = list(csv.DictReader(open(path))) if os.path.exists(path) else []
    fields = list(dict.fromkeys([*(old[0].keys() if old else []), *rows[0].keys()]))
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, restval="")
        writer.writeheader()
        writer.writerows(old + rows)
