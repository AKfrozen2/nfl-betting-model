"""How much to trust the model vs. Underdog's price, learned per stat from graded lines (no-regret / exponential weights).

The line bot shows a market-adjusted % = a log-odds mix of the model's chance and Underdog's no-vig price. Instead of a
fixed 50/50, each candidate mix ("expert": market share 0%, 10%, ... 100%) is scored on every graded line by log loss,
and earns weight exp(-loss). The share used is the weighted average. This is the Hedge / exponential-weights rule:
over time it does nearly as well as whichever fixed mix would have been best in hindsight, and it moves on its own if
the model starts beating the market on a stat (or keeps losing).

- Per stat, with pooled (all-stat) evidence as a prior worth PRIOR_LINES lines, so thin stats lean on the overall answer.
- Older lines count less (HALF_LIFE_DAYS), so a fixed model or a changed market shows up within weeks.
- Pushes and unpriced lines are skipped. One-price lines use Underdog's usual margin, like the line bot.

    python nba/market_weights.py          # refits from graded lines, writes WEIGHTS_FILE
"""
import glob, json, math, os, sys
from datetime import date

try:                        # the line bot only needs share_for(), which is stdlib-only (its workflow has no numpy/pandas)
    import numpy as np
    import pandas as pd
except ImportError:
    np = pd = None

sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from pricing import MARKET_WEIGHT, UD_OVERROUND, profit_from_text, two_sided_profits

WEIGHTS_FILE = "data/nba/market_weights.json"
NFL_WEIGHTS_FILE = "data/nfl_market_weights.json"      # NFL props, refit weekly from data/prop_lines_graded.csv
GRID = [round(i / 10, 1) for i in range(11)]    # market share candidates
HALF_LIFE_DAYS = 30
PRIOR_LINES = 100


def _logit(p):
    p = np.clip(p, 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def market_over(odds, pick):
    """Underdog's no-vig over chance from a logged odds string, or NaN."""
    if not isinstance(odds, str) or not odds:
        return np.nan
    both = two_sided_profits(odds)
    if both and None not in both:
        io, iu = 1 / (1 + both[0]), 1 / (1 + both[1])
        return io / (io + iu)
    one = profit_from_text(odds)
    if one is None:
        return np.nan
    side = min(1 / (1 + one) / UD_OVERROUND, 0.99)
    return 1 - side if pick == "under" else side


def prepare(d):
    """Graded lines (with result) -> rows with p_model, p_mkt, y, age_days, stat."""
    d = d[d.result.isin(["over", "under"])].copy()
    dec = d.p_over + d.p_under
    d = d[dec > 0]
    d["p_model"] = d.p_over / (d.p_over + d.p_under)
    d["p_mkt"] = [market_over(o, pk) for o, pk in zip(d.get("odds"), d.get("pick", pd.Series([""] * len(d), index=d.index)).fillna(""))]
    d = d.dropna(subset=["p_mkt"])
    d["y"] = (d.result == "over").astype(float)
    if "date" not in d:                          # NFL graded rows: no slate date, use when the line was logged
        d["date"] = d.logged_at.astype(str).str[:10]
    newest = pd.to_datetime(d.date).max()
    d["age_days"] = (newest - pd.to_datetime(d.date)).dt.days
    return d


def losses(d):
    """Decay-weighted total log loss for each market share in GRID. -> (array, effective line count)."""
    if not len(d):
        return np.zeros(len(GRID)), 0.0
    grid = np.array(GRID)
    lm, lk, y = _logit(d.p_model.to_numpy()), _logit(d.p_mkt.to_numpy()), d.y.to_numpy()
    w = 0.5 ** (d.age_days.to_numpy() / HALF_LIFE_DAYS)
    out = []
    for s in GRID:
        p = 1 / (1 + np.exp(-((1 - s) * lm + s * lk)))
        p = np.clip(p, 1e-4, 1 - 1e-4)
        out.append(-(w * (y * np.log(p) + (1 - y) * np.log(1 - p))).sum())
    return np.array(out), float(w.sum())


def share_from(loss):
    """Exponential weights over GRID -> (weighted market share, posterior over GRID)."""
    z = np.exp(-(loss - loss.min()))
    z /= z.sum()
    return float((z * np.array(GRID)).sum()), z


def fit(d):
    d = prepare(d)
    pooled, n_all = losses(d)
    out = {"_all": dict(market_share=round(share_from(pooled)[0], 3), lines=int(len(d)))}
    for stat, g in d.groupby("stat"):
        own, n = losses(g)
        prior = pooled * (PRIOR_LINES / n_all) if n_all else 0
        s, _ = share_from(own + prior)
        model_alone, market_alone = own[0], own[-1]
        out[stat] = dict(market_share=round(s, 3), lines=int(len(g)),
                         logloss_model=round(model_alone / max(n, 1e-9), 4), logloss_market=round(market_alone / max(n, 1e-9), 4))
    return out


def load(path=None):
    try:
        return json.load(open(path or WEIGHTS_FILE)).get("weights", {})
    except (OSError, ValueError):
        return {}


def share_for(stat, weights=None, path=None):
    w = load(path) if weights is None else weights
    return float(w.get(stat, w.get("_all", {})).get("market_share", MARKET_WEIGHT))


def report_md(weights):
    rows = [dict(stat=k, lines=v["lines"], market=f"{v['market_share']:.0%}", model=f"{1 - v['market_share']:.0%}",
                 **({"log loss model / market": f"{v['logloss_model']:.3f} / {v['logloss_market']:.3f}"} if "logloss_model" in v else {}))
            for k, v in sorted(weights.items()) if k != "_all"]
    a = weights.get("_all", {})
    return ["#### How much the % trusts the model vs. Underdog (learned)",
            f"_Exponential weights over {a.get('lines', 0)} graded priced lines, recent lines count more; "
            f"overall {a.get('market_share', MARKET_WEIGHT):.0%} market. Lower log loss = better forecasts._", "",
            pd.DataFrame(rows).to_markdown(index=False) if rows else "_not enough graded lines yet_", ""]


def save(weights, today=None, path=None):
    path = path or WEIGHTS_FILE
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    hist = []
    try:
        hist = json.load(open(path)).get("history", [])
    except (OSError, ValueError):
        pass
    day = str(today or date.today())
    hist = [h for h in hist if h.get("date") != day][-120:] + [dict(date=day, **{k: v["market_share"] for k, v in weights.items()})]
    json.dump(dict(updated=day, weights=weights, history=hist), open(path, "w"), indent=1)


def update(d, today=None, path=None):
    w = fit(d)
    save(w, today, path)
    return w


if __name__ == "__main__":
    import grade
    files = sorted(glob.glob("data/nba_lines/*.csv"))
    box = grade.box_scores([grade.file_date(f) for f in files])
    L = grade.load_logged_lines(files)
    d, _ = grade.attach_results(L[L.date.isin(set(box.date))], box)
    w = update(d)
    print("\n".join(report_md(w)))
