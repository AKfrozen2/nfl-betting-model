# NFL betting model: line tracker & CLV

Runs the v1.1 NFL model on **early-week lines** from every US book, saves the lines again **right before each kickoff**, and measures whether the Tuesday prices beat the close (**closing-line value, CLV**). Everything runs free on GitHub Actions. Results are committed back to this repo.

## Why CLV
The backtest could only test against *closing* lines, which are the sharpest numbers there are. A model can still have an edge by betting **earlier**, before the market corrects. If our Tuesday prices consistently beat the close, that's real evidence of an edge after ~100 bets. Win/loss alone needs thousands of bets to separate skill from luck.

## Weekly cycle (automatic, triggered by cron-job.org)
| When (UTC) | What | Odds API credits |
|---|---|---|
| Tue 16:00 (9am MT) | Grade last week + write CLV report, then snapshot all books' lines, run the model, log picks | 3 |
| Sat 16:00 (9am MT) | Player prop projections after Friday's injury reports → `reports/props_this_week.md` | 0 |
| Hourly, 12:10–03:10 | Free check: does a game kick off in the next 75 min? If yes, snapshot lines (= closing line) | 0 if no / 3 if yes |

About 35–45 credits a week (~170 a month); the free tier gives 500.

## On your phone
Tuesday picks and Saturday props are posted as **GitHub issues assigned to you** (labels `picks` / `props`). Install the **GitHub mobile app**, sign in, and allow notifications: each report arrives as a push notification and reads cleanly on a phone. Last week's issue closes automatically.

**Discord (optional):** add a channel webhook URL as the repo secret `DISCORD_WEBHOOK_URL` and the same reports post there, one card per game.

**Edge rundown:** after the last Underdog batch of a slate (NFL or NBA), post one summary of every edge across all games:
`python3 tools/edge_rundown.py nfl 2026 14 --since 2026-12-12` or `python3 tools/edge_rundown.py nba 2026-12-10`.
Same edge rule and stakes as the line bot; game lines listed separately as tracking only. Post it to the slate's issue like a line batch.

## Outputs
- `reports/this_week.md`: this week's picks (best regulated-book price), shadow picks, model vs. consensus for every game
- `reports/line_moves.md`: how lines moved since the Tuesday picks, and where your bets stand (updates after every snapshot)
- `reports/clv_report.md`: CLV and results by market: live picks, shadow picks, and an all-sides baseline
- `data/picks/`: every side of every game the model priced on Tuesday (EV, probabilities, best book)
- `data/snapshots/`: raw lines from every book at each snapshot
- `data/graded.csv`: picks joined to closing lines, CLV, and final results

**Live picks** are totals only (v1.1). **Shadow picks** are EV ≥ 3% in any market. They aren't bets; they're tracked to see whether spreads or moneylines show early-week value that closing lines hid.

## Setup (one time)
1. Create a **private** repo and add these files (or let Claude push them).
2. **Settings → Secrets and variables → Actions → New repository secret**: name `ODDS_API_KEY`, value = your key from the-odds-api.com.
3. **Actions** tab → enable workflows if prompted.
4. **Actions → NFL odds tracker → Run workflow → mode `early`** to run it once now and confirm it works. It takes about 2 minutes. Then check `reports/this_week.md`.

## Run locally / in Colab
```bash
pip install -r requirements.txt
export ODDS_API_KEY=...
python snapshot.py early    # or: close
python report.py
```

## Files
- `nflmodel.py`: the v1.1 model (same as the notebook): nflverse data → team/QB/injury features → ridge + market blend → Monte Carlo
- `odds.py`: The Odds API client
- `gate.py`: free "is a game about to start?" check (standard library only)
- `snapshot.py`: early (lines + model + picks) and close (lines only)
- `report.py`: CLV + grading
- `discord_post.py`: posts reports to Discord (if `DISCORD_WEBHOOK_URL` is set)
- `props_report.py`: Saturday props report (phone-friendly) + `data/props/` CSV
- `props.py`: player prop projections (v2); the props notebook writes and uses the same code
- `notebooks/NFL_Betting_Model_v1_1.ipynb`: game-line model, backtest and tuning log (open in Colab)
- `notebooks/NFL_Props_v2.ipynb`: player prop projections, line checker and validation (open in Colab)

_Offshore books are excluded from "best price" picks but kept in the closing consensus._
