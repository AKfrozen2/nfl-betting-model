# Cleanup + model work — queued Dec 21, 2026 (start after Tuesday's regrade)

1. Code check / cleanup (housekeeping first)
2. Reports
   - [x] Discord style A (one short line per pick, edges first, key pinned) — shipped Dec 21
   - [x] Morning results post: every line, one short row with team (Rick changed his mind Dec 22); plays + parlays by sport, then mixed, in the parlays channel
   - [x] Nightly grading report: one page on top, appendix below (NBA, NHL) — Dec 22
3. [x] NFL game lines lean 75% on the market price (198 graded lines with both prices) — Dec 22. Tuesday NFL grades stay as is.
4. [x] NHL projection-miss table — Dec 22
5. [x] Lead-back override: data/overrides_rb.csv — Dec 22
   - [x] Warn when a team's listed backs add up to under 14 carries: top of the props post + NFL news channel, once per team a week — Dec 31
6. [x] NHL saves lean 75% on the market (was 50%) — Dec 22. Only 40 lines graded; recheck around 150.
7. Range test: replayed on 2,506 graded NBA players Dec 22. The shortest range holding 90% is narrower AND closer to target
   (REB 96->93%, AST 96->95%, 3PM 98->96%, PTS 90->91%). [x] Live Dec 22; the daily post shows it (it showed the 80% range before).
8. Schedules (Rick adds the cron-job.org jobs; token stays with him)
   - [x] NBA: late GitHub backup runs removed Dec 22
   - [x] NHL morning: cron-job.org confirmed, late GitHub run removed Dec 22
   - [ ] NHL re-checks (Rick's times: 4:30, 5:30 PM, maybe 7:00). Dec 22: his 4:30 job arrived but runs nhl.yml, not nhl_recheck.yml. Once the re-check jobs are seen, delete `schedule:` in nhl_recheck.yml
9. [x] Defense vs. position, NFL: tested 2023-26, week 5 on (tools/dvp_backtest.py). Misses did not shrink for yards or catches;
   TE targets 0.4% better. Rick wants the live check anyway: shadow `nfl_dvp` from Week 16 (nfl_dvp.py, refreshed Tuesdays). 
   [x] NBA, tested 2023-26 (tools/nba_dvp_backtest.py): small but real for guards' assists and centers' points/PRA; no profit vs.
   Underdog on logged lines. Shadow `nba_dvp` runs from Dec 22. Decide after a few hundred lines.
10. [x] Parlay results: short phone report, one line per slip; NFL slips grade too — shipped Dec 22
    - [x] NFL player who played but recorded no stat at all was read as "didn't play" (void); now zeros from snap counts (nfl_data.add_zero_games) — Dec 31
11. [x] Play updates (plays_update.py): after each later refresh, props + game lines are re-priced and the parlays channel hears about new, upgraded, dropped and out plays — Dec 22
    - [ ] Rick: add a 7:45 PM MT nba.yml cron-job.org job (last check is 5:30; late tips are 8:30)
    - [ ] Grade data/late_plays.csv on its own once there are enough
12. [x] Track two groups from Dec 22 on (70%+ chance; EV 20-30%), shown in the parlays results — [ ] decide at 100 new picks each
13. [x] NHL back-to-backs + empty-net fix live Dec 22 (tools/nhl_b2b_backtest.py). Tired team vs. rested: goals x0.92 for, x1.06 against;
    12% of one-goal leads become two-goal wins. First three games that day were logged before the change.
    - [ ] Shadow NHL game lines mixed with the market: the model still rates most games near even
14. [x] OddsPapi backfill NBA Dec 11-21 (69 games). Books' CLOSING prices beat Underdog's morning price (Pinnacle 3%+: 39-27, +8.6u over both
    periods), OPENING prices don't (Dec 11+: 7-15, -8.3u). The gap is news after we log, so it's only usable near tip-off.
    - [ ] Near-tip test: fresh Underdog screenshots vs. live book prices at the same moment
15. [x] Polymarket US test, Dec 22 (tools/probe_polymarket.py, manual polymarket_probe.yml; read-only, no key). `/v1/events` lists games,
    `/v1/events/slug/{slug}` returns every market with buy prices (`marketSides[].quote`). Fee = feeCoefficient (0.11) x p x (1-p) per share.
    After fees, 504 matched sides vs. Underdog (logged 0.5-2 h earlier): Polymarket better on 310, median +0.8%; NBA props +1.6 to +4.2%, NHL about even.
    No NHL shots; NBA points/PRA only at a few round numbers; if a player sits, it settles at the last fair price instead of voiding.
    - [ ] Price check in the rundown: show the better price per play (waiting on Rick's OK)
16. [x] NHL game model + team defense, tested Dec 22 (tools/nhl_defense_backtest.py, 3,212 games 2024-26, weights fit on earlier seasons only).
    Best version = own scorers + recent team scoring + opponent's goals allowed (40-game half-life), back-to-backs refit. The goalie added nothing.
    Win/loss: a bit better, not certain (log loss 0.6759 -> 0.6738, range -5.2 to +1.0 per 1000; worse in 2025-26). Where the live model liked a team
    6+ points more (822 games): live said 51%, new said 42%, actual 44%. Totals: clearly better (0.6891 -> 0.6840 at 5.5), mostly because live
    overs run hot (62%+ overs at 5.5 hit 59%), but still barely better than guessing the average over rate.
    [x] Shadow `nhl_defense` runs from Dec 22 (nhl/defense.py, weights frozen; 8 of 11 games that night: MTL@CBJ, STL@TBL, NJD@NYR were
    logged before the back-to-back fix, so they're left out).
    - [ ] Decide after about 100 graded games
17. Back pocket (Rick, Dec 22: not now): trust label per section in the morning results, like "🧪 121 of 400". Bar: 400+ graded plays (800+ for
    long shots), profit bigger than its margin of error, honest percentages, and beating Underdog's own odds.
18. Outside models compared, Dec 22. NHL 2024-25: MoneyPuck log loss 0.658 / favorites 60.4%; ours live 0.672 / 57.1%; `nhl_defense` 0.665 / 59.5%.
    - [x] Shadow `nhl_xg` from Dec 22: `nhl_defense` + 5v5 shot quality (20-game half-life; MoneyPuck.com data, one download a morning, only our
      ratings saved). 3,212 games: log loss 0.6699 vs 0.6738 `nhl_defense` vs 0.6759 live; ahead of live all three seasons. Same 8 games Dec 22.
    - [x] Shadow `nfl_nfelo` from Week 16, spreads only: no edge when nfelo is on the other side. 1,362 games: against the CLOSING line neither
      model adds anything (ours 49%, agree 48%); against the OPENING line, gap > 1.5: agree 279-244 (53%), disagree 86-115 (43%).
    - Skipped: win record on top of `nhl_defense` (too small). Market blend already runs (`game_market50`).
    - [ ] NFL spreads show no edge on closing lines: log lines early in the week if we want a chance, or stop playing them
19. NBA game model + full team defense, tested Dec 23 (tools/nba_defense_backtest.py, 4,381 games 2023-24 to now, weights fit on earlier seasons only).
    Live counts a team's own scoring fully, the opponent's defense at half, and never who's sitting out. Best version = offense and defense at full
    weight, adjusted for opponents faced, + who's playing: win log loss 0.6196 -> 0.6024, winner right 65.7% -> 67.2%, margin miss 11.34 -> 11.08, better
    all four seasons. Without who's playing: 0.6086. Where live likes a team 10+ points more (923 games): live said 47%, new said 33%, actual 33%.
    But on the 126 games we logged (Dec 1-22) it's a tie on winners and worse on spreads (0.715 vs 0.681, 126 lines), so shadow first, don't promote.
    "Who's playing" assumes the injury news is known before tip.
    [x] Shadow `nba_defense` runs from Dec 23 (nba/team_defense.py, weights frozen Dec 23). Tonight's lines were logged before it existed; its numbers
    were added the same day, before tip.
    - [ ] First look at ~100 games; decide after a few hundred lines. Watch spreads most.
20. Shadow check, Dec 31 (error = log loss, live vs shadow; bootstrap by game). NHL goalie DROPPED: 39 games, 0.682 vs 0.697, worse in ~97% of
    resamples, -11.2u on 45 bets. NHL xg 0.691 vs 0.673 and NHL defense 0.691 vs 0.677 (19 games, ~85% better), NBA defense 0.662 vs 0.658
    (33 games, ~59%). Game counts said on Dec 31 before this were doubled.
    - [ ] Don't use "nba_defense agrees" as a reason to bet yet: live plays it agreed with went 14-19 (-5.0u), disagreed 10-10 (-0.2u). Recheck at 100 games
21. [x] Shadow `nba_minutes` from Dec 31 (nba/minutes_shadow.py, frozen): players projected 37+ min really play 5.5 fewer (292 player-games).
    Points, rebounds, assists, 3pm and their combos, players over 34 projected only. Today's earlier lines were logged before it existed.
    - [ ] Decide after a few hundred lines. Watch overs: live's own overs on 37+ min players are 37-21, +10.1u, so check bets as well as accuracy
22. Month-end book props, Dec 31. GitHub started the morning run at 22:02 UTC (5.5 h late), so it saved as "late" and there's no morning file; the
    second run found a file and skipped. No early-vs-late test this month. Saved: 4 games, 4,303 prices, 10 sources. Checked Jan 2:
    129 logged Underdog props at the same line as 2+ books: log loss Underdog 0.680, books 0.678, our blend 0.679, our raw model 0.684. Only 4 beat the
    books' fair price at all (2-2). Main line the same on 118 of 148. Where the books' main line sat 1+ away ~5.5 h after we logged (25 two-sided), the
    old Underdog price went 16-9 (+3.0u), but that's hindsight: news in between, not a gap we could have bet at the time.
    - [x] Jan 2: 5 morning tries and 4 near-tip tries; the script picks early (8 AM-1 PM MT) or late (3:30-8 PM MT) from the real clock
    - [ ] Jan 31: check both files saved, then compare early vs late
