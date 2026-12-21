# Cleanup + model work — queued Dec 21, 2026 (start after Tuesday's regrade)

1. Code check / cleanup (housekeeping first)
2. Reports
   - [x] Discord style A (one short line per pick, edges first, key pinned) — shipped Dec 21
   - [ ] Morning results post: lead with paper trades + favorites; drop the "every logged line" W–L/units
   - [ ] Nightly grading report: one-page summary on top, shadow tests + full tables in an appendix
3. NFL game lines: blend with market price (like props). Tuesday NFL grades stay as is.
4. NHL projection-miss table (avg miss / inside 80% / inside 90%), matching NBA + NFL
5. Lead-back override for NFL RBs (like data/overrides_qb.csv) — Bucky Irving/Sean Tucker case
6. NHL saves calibration (60%+ picks hitting 29%) — pull toward market
7. Range test: target 91–93% inside the 90% range (NBA REB/AST/3PM sit at 95–98%) — shadow first
8. Schedules: NHL daily + NBA morning on cron-job.org (Rick adds jobs; token stays with him)
9. Defense vs. position: backtest NFL first (allowed-vs-position, opponent-adjusted, shrunk);
   if it predicts misses, run as a shadow model; NBA (guards/wings/bigs) second
10. NFL parlay grading hookup (p42, p43, p61–p66 waiting)
