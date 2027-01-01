## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      3288 | 47%           | 81%         | 90%         | 89%      |        5   |
| REB    |      3288 | 49%           | 89%         | 93%         | 96%      |        1.9 |
| AST    |      3288 | 47%           | 91%         | 94%         | 96%      |        1.5 |
| 3PM    |      3288 | 48%           | 94%         | 95%         | 98%      |        1   |
| PRA    |      3288 | 47%           | 82%         | 91%         | 91%      |        6.4 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-31) | 15 | 7–8 | -1.9 | -12.9% |
|   · props | 3 | 1–2 | -1.1 | -37.7% |
|   · game lines | 12 | 6–6 | -0.8 | -6.7% |
| All graded | 825 | 426–399 | -19.2 | -2.3% |
|   · props | 572 | 301–271 | -16.6 | -2.9% |
|   · game lines | 253 | 125–128 | -2.6 | -1.0% |
| ⚠️ EV over +30% (not in totals) | 57 | 29–28 | +12.1 | +21.2% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 299 lines (error 0.679 vs 0.680 live)
- `nba_dvp`: about even after 300 lines (error 0.701 vs 0.702 live)
- `game_market50`: ahead of live after 196 lines (error 0.688 vs 0.691 live)
- `nba_defense`: ahead of live after 168 lines (error 0.652 vs 0.659 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_7618 graded · 361 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    2560 | 50%         | -271.04 |     2559 |
| 🟡 55–60% |    2160 | 53%         | -171.13 |     2158 |
| 🟢 60%+   |    2898 | 59%         | -157.25 |     2800 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   3589 | 53%   | -232.75 | -6.5%     |
| EV > +5%  |   2289 | 53%   | -113.05 | -4.9%     |
| EV > +10% |   1347 | 52%   |  -86.65 | -6.4%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1337 | 54%   |  -46.12 | -3.4%     |
| EV > +5%  |    431 | 55%   |    2.7  | +0.6%     |
| EV > +10% |    156 | 57%   |    4.61 | +3.0%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 7618 graded priced lines, recent lines count more; overall 80% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1385 | 77%      | 23%     | 0.675 / 0.666             |
| points   |    1150 | 84%      | 16%     | 0.703 / 0.688             |
| pra      |    1694 | 83%      | 17%     | 0.705 / 0.687             |
| ra       |      27 | 59%      | 41%     | 0.603 / 0.601             |
| rebounds |    1743 | 62%      | 38%     | 0.686 / 0.683             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 59%      | 41%     | 0.647 / 0.638             |
| threes   |    1594 | 82%      | 18%     | 0.681 / 0.674             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      299 |     0.6801 |      5 |    -1   | -20.6%    |
| since it started | shadow    |      299 |     0.6794 |      0 |     0   | –         |
| all logged lines | live      |      612 |     0.6735 |     13 |     2.4 | +18.4%    |
| all logged lines | shadow    |      612 |     0.6736 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_dvp`:** NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      300 |     0.702  |    117 |     0.5 | +0.4%     |
| since it started | shadow    |      300 |     0.7011 |    116 |    -5.8 | -5.0%     |
| all logged lines | live      |      300 |     0.702  |    117 |     0.5 | +0.4%     |
| all logged lines | shadow    |      300 |     0.7011 |    116 |    -5.8 | -5.0%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Thu Dec 31 results:** model 198–197 · 🟢 79–73 · -57.82 units
✅ Demin (BKN) u3.5 reb · 88% → 1  
✅ Thompson (MIA) u3.5 reb · 85% → 1  
✅ Porter (ORL) o2.5 ast · 75% → 8  
✅ McCollum (ATL) o16.5 pra · 73% → 18  
❌ Bryant (SA) o0.5 3pm · 73% → 0  
❌ Dosunmu (MIN) o1.5 3pm · 73% → 1  
✅ Bilodeau (BKN) u3.5 reb · 72% → 1  
❌ Dosunmu (MIN) o3.5 ast · 72% → 3  
❌ Porter (CLE) u3.5 reb · 72% → 4  
❌ Bridges (NY) u2.5 3pm · 72% → 5  
❌ Bilodeau (BKN) o0.5 3pm · 71% → 0  
✅ Harper (SA) u29.5 pra · 71% → 19  
❌ Ball (MIN) o33.5 pra · 71% → 30  
✅ Ball (MIN) o3.5 3pm · 71% → 4  
❌ Herro (MIL) o3.5 reb · 71% → 3  
✅ Suggs (ORL) u2.5 3pm · 70% → 1  
❌ Williams (LAL) o0.5 3pm · 69% → 0  
❌ Vucevic (ORL) u1.5 3pm · 69% → 3  
❌ Harper (SA) u5.5 ast · 69% → 7  
✅ Strus (LAC) o1.5 3pm · 69% → 3  
✅ Fears (NO) u1.5 3pm · 69% → 0  
❌ Lyles (MIN) o16.5 pra · 68% → 10  
❌ McDaniels (MIN) o5.5 reb · 68% → 4  
✅ Harper (SA) u1.5 3pm · 68% → 0  
✅ Herro (MIL) o4.5 ast · 68% → 6  
✅ Jovic (MIA) u1.5 3pm · 68% → 0  
✅ Schroder (CHA) u1.5 3pm · 68% → 1  
✅ Kispert (ATL) u2.5 3pm · 67% → 2  
✅ Hart (NY) u5.5 ast · 67% → 3  
❌ Ball (MIN) o4.5 reb · 67% → 3  
✅ Larsson (MIA) u3.5 reb · 67% → 1  
❌ Dosunmu (MIN) o27.5 pra · 67% → 27  
✅ Ball (MIN) o21.5 pts · 67% → 23  
✅ Harden (CLE) u7.5 ast · 67% → 6  
✅ Thybulle (LAL) u1.5 3pm · 67% → 1  
✅ Champagnie (SA) u5.5 reb · 67% → 2  
✅ McCollum (ATL) o2.5 ast · 66% → 5  
❌ Lyles (MIN) o5.5 reb · 66% → 3  
❌ Towns (NY) u13.5 reb · 66% → 20  
✅ Harper (SA) u18.5 pts · 66% → 6  
✅ Zubac (IND) u10.5 reb · 66% → 10  
❌ Antetokounmpo (MIA) u44.5 pra · 66% → 48  
❌ Fears (NO) u4.5 reb · 66% → 6  
✅ Brown (BKN) u24.5 pra · 66% → 23  
❌ Herro (MIL) o29.5 pra · 66% → 22  
❌ Zubac (IND) u25.5 pra · 66% → 27  
✅ Gordon (LAC) u1.5 3pm · 65% → 1  
❌ Doncic (LAL) u48.5 pra · 65% → 55  
❌ Wembanyama (SA) u29.5 pts · 65% → 31  
✅ Randle (BKN) u34.5 pra · 65% → 29  
✅ Oubre (IND) u4.5 reb · 65% → 3  
❌ Dort (ATL) u17.5 pra · 65% → 20  
✅ Randle (BKN) u23.5 pts · 65% → 19  
❌ Alexander-Walker (ATL) u22.5 pts · 65% → 32  
✅ Fears (NO) u5.5 ast · 65% → 4  
✅ Gobert (MIN) o27.5 pra · 65% → 40  
❌ Herro (MIL) o2.5 3pm · 65% → 0  
✅ Suggs (ORL) u15.5 pts · 65% → 8  
❌ Alexander-Walker (ATL) u29.5 pra · 65% → 46  
✅ Reaves (LAL) u4.5 reb · 65% → 3  
❌ Randle (BKN) u4.5 ast · 65% → 5  
❌ Castle (SA) u7.5 ast · 65% → 14  
❌ McDaniels (MIN) o28.5 pra · 65% → 25  
✅ Brown (BKN) u4.5 ast · 65% → 4  
✅ Strawther (DEN) u18.5 pra · 65% → 18  
✅ Ament (MIL) u1.5 3pm · 65% → 1  
✅ Dieng (MIL) o3.5 ast · 64% → 8  
❌ Wembanyama (SA) u11.5 reb · 64% → 13  
✅ Stirtz (OKC) o1.5 3pm · 64% → 2  
❌ Dosunmu (MIN) o18.5 pts · 64% → 17  
❌ Ball (MIN) o7.5 ast · 64% → 4  
✅ Mitchell (CLE) u4.5 reb · 64% → 3  
❌ Brown (BKN) u17.5 pts · 64% → 19  
❌ Mitchell (CLE) u5.5 ast · 64% → 9  
✅ Poole (BKN) u1.5 3pm · 64% → 1  
❌ Adebayo (MIA) u1.5 3pm · 64% → 2  
✅ Maluach (PHX) u7.5 reb · 64% → 5  
❌ McCain (OKC) u3.5 reb · 64% → 6  
✅ Oubre (IND) u19.5 pra · 64% → 12  
❌ Johnson (DEN) u2.5 ast · 64% → 6  
❌ Booker (PHX) u3.5 reb · 64% → 6  
✅ Bridges (NY) u3.5 ast · 64% → 2  
❌ Allen (CHA) o2.5 ast · 64% → 2  
❌ Braun (DEN) u19.5 pra · 63% → 24  
✅ Gobert (MIN) o12.5 reb · 63% → 16  
✅ Suggs (ORL) u25.5 pra · 63% → 25  
✅ Watson (CLE) u1.5 3pm · 63% → 1  
❌ Reaves (LAL) u2.5 3pm · 63% → 4  
❌ Ejiofor (ATL) u16.5 pra · 63% → 17  
✅ Gordon (LAC) u3.5 ast · 63% → 2  
❌ Mobley (CLE) u29.5 pra · 63% → 35  
❌ Reaves (LAL) u33.5 pra · 63% → 44  
✅ Caruso (OKC) u17.5 pra · 63% → 14  
✅ Brunson (NY) u35.5 pra · 63% → 32  
❌ Suggs (ORL) u5.5 ast · 63% → 13  
✅ Gillespie (PHX) u3.5 reb · 63% → 3  
✅ Ingram (LAC) u28.5 pra · 63% → 17  
❌ Okongwu (ATL) u8.5 reb · 63% → 9  
❌ Doncic (LAL) u33.5 pts · 63% → 36  
✅ Allen (CLE) u8.5 reb · 63% → 7  
✅ Schroder (CHA) u19.5 pra · 63% → 12  
❌ Wembanyama (SA) u42.5 pra · 63% → 47  
❌ Antetokounmpo (MIA) u11.5 reb · 62% → 13  
✅ Green (NO) u3.5 reb · 62% → 2  
❌ Kispert (ATL) u17.5 pra · 62% → 22  
❌ Mobley (CLE) u17.5 pts · 62% → 21  
✅ Larsson (MIA) o0.5 3pm · 62% → 1  
✅ Mobley (CLE) u1.5 3pm · 62% → 0  
✅ Braun (DEN) u2.5 ast · 62% → 2  
❌ Castle (SA) u28.5 pra · 62% → 44  
❌ Reaves (LAL) u23.5 pts · 62% → 33  
❌ Mitchell (CLE) u35.5 pra · 62% → 54  
✅ Maluach (PHX) u16.5 pra · 62% → 7  
❌ Dort (ATL) u11.5 pts · 62% → 16  
✅ Gobert (MIN) o2.5 ast · 62% → 4  
❌ Herro (MIL) o20.5 pts · 62% → 13  
✅ Brunson (NY) u6.5 ast · 62% → 6  
✅ Gordon (LAC) u22.5 pra · 62% → 15  
❌ Johnson (DEN) u18.5 pra · 62% → 38  
❌ Flemings (ATL) u22.5 pra · 62% → 24  
✅ Thompson (MIA) u17.5 pra · 62% → 11  
✅ Nembhard (IND) u23.5 pra · 62% → 15  
❌ LaVine (SAC) u3.5 reb · 62% → 6  
❌ Mobley (CLE) u8.5 reb · 62% → 10  
✅ Thompson (MIA) u13.5 pts · 62% → 9  
✅ Bane (ORL) u3.5 ast · 62% → 3  
✅ Harden (CLE) u31.5 pra · 61% → 28  
✅ Flemings (ATL) u12.5 pts · 61% → 12  
✅ Bridges (PHX) u6.5 reb · 61% → 5  
✅ Braun (DEN) u1.5 3pm · 61% → 1  
❌ Alexander-Walker (ATL) u3.5 3pm · 61% → 6  
✅ Dosunmu (MIN) o4.5 reb · 61% → 7  
❌ Doncic (LAL) u6.5 reb · 61% → 8  
✅ Gordon (LAC) u13.5 pts · 61% → 7  
✅ Schroder (CHA) u11.5 pts · 61% → 7  
❌ Johnson (DEN) u12.5 pts · 61% → 27  
❌ Doncic (LAL) u4.5 3pm · 61% → 5  
✅ Green (MIL) u3.5 3pm · 61% → 3  
✅ Jokic (DEN) u25.5 pts · 60% → 19  
✅ McDaniels (MIN) o3.5 ast · 60% → 5  
❌ Lopez (LAC) o1.5 3pm · 60% → 0  
❌ Allen (CLE) u13.5 pts · 60% → 17  
✅ Burries (MIL) o3.5 ast · 60% → 5  
❌ Diabate (CHA) o8.5 reb · 60% → 6  
✅ Ament (MIL) u4.5 reb · 60% → 3  
❌ Black (ORL) u23.5 pra · 60% → 25  
✅ Brunson (NY) u25.5 pts · 60% → 24  
❌ Allen (CLE) u23.5 pra · 60% → 24  
❌ Strawther (DEN) u12.5 pts · 60% → 16  
❌ Fears (NO) u24.5 pra · 60% → 37  
❌ Okongwu (ATL) o1.5 3pm · 60% → 1  
✅ Thybulle (LAL) u2.5 reb · 60% → 1  
❌ Lyles (MIN) o1.5 3pm · 60% → 1  
✅ Allen (CHA) o13.5 pts · 60% → 18  
✅ Castle (SA) u4.5 reb · 60% → 2  
❌ Merrill (CLE) u2.5 ast · 60% → 3  
❌ Booker (PHX) u28.5 pts · 60% → 37  
❌ Ejiofor (ATL) u5.5 reb · 60% → 9  
✅ Jokic (DEN) u1.5 3pm · 60% → 0  
✅ Bane (ORL) u3.5 3pm · 60% → 3  
✅ Allen (CHA) o2.5 3pm · 60% → 3  
❌ Porter (CLE) u2.5 ast · 60% → 4  
❌ Reid (CHA) o16.5 pts · 60% → 15  
❌ Castle (SA) u16.5 pts · 60% → 28  
✅ Ware (MIL) o10.5 reb · 60% → 13  
❌ Mamukelashvili (LAL) o0.5 3pm · 60% → 0  
✅ Anderson (CHA) o1.5 3pm · 59% → 2  
❌ Bane (ORL) u26.5 pra · 59% → 27  
❌ Reid (CHA) o28.5 pra · 59% → 26  
✅ Oubre (IND) u13.5 pts · 59% → 9  
✅ Adebayo (MIA) u31.5 pra · 59% → 27  
❌ Miller (CHA) o2.5 3pm · 59% → 1  
✅ Wolf (BKN) u5.5 reb · 59% → 5  
✅ Jokic (DEN) u45.5 pra · 59% → 32  
✅ Sabonis (SAC) u14.5 pts · 59% → 8  
✅ Hartenstein (OKC) u11.5 reb · 59% → 5  
❌ Black (ORL) u1.5 3pm · 59% → 2  
❌ Reaves (LAL) u5.5 ast · 59% → 8  
❌ Braun (DEN) u4.5 reb · 59% → 6  
❌ Mitchell (CLE) u25.5 pts · 59% → 42  
✅ Adebayo (MIA) u3.5 ast · 59% → 3  
✅ Harden (CLE) u4.5 reb · 59% → 3  
✅ Towns (NY) u1.5 3pm · 59% → 1  
❌ Towns (NY) u36.5 pra · 59% → 47  
✅ Black (ORL) u4.5 ast · 59% → 1  
✅ Sabonis (SAC) u30.5 pra · 59% → 18  
❌ Bane (ORL) u19.5 pts · 59% → 22  
❌ Sharpe (BKN) u8.5 reb · 59% → 9  
❌ Antetokounmpo (MIA) u25.5 pts · 59% → 27  
✅ Daniels (ATL) u6.5 ast · 59% → 4  
❌ Green (NO) u21.5 pra · 59% → 26  
✅ LaRavia (LAL) o0.5 3pm · 59% → 2  
✅ Sabonis (SAC) u11.5 reb · 59% → 7  
❌ Champagnie (SA) u2.5 3pm · 59% → 3  
✅ Bridges (NY) u20.5 pra · 59% → 18  
✅ Gilgeous-Alexander (OKC) o1.5 3pm · 59% → 2  
❌ Allen (CHA) o20.5 pra · 59% → 20  
❌ Gordon (LAC) u5.5 reb · 59% → 6  
❌ Nesmith (IND) u14.5 pts · 58% → 20  
❌ Harper (SA) u4.5 reb · 58% → 6  
✅ Bridges (PHX) o1.5 3pm · 58% → 2  
✅ Siakam (IND) u3.5 ast · 58% → 3  
✅ Caruso (OKC) u3.5 reb · 58% → 2  
✅ Bridges (NY) u3.5 reb · 58% → 1  
❌ Williams (LAL) o9.5 pra · 58% → 3  
✅ Siakam (IND) u29.5 pra · 58% → 16  
✅ Mitchell (MIA) u22.5 pra · 58% → 22  
❌ Alexander-Walker (ATL) u3.5 ast · 58% → 9  
❌ Silva (ORL) o3.5 reb · 58% → 2  
✅ Mitchell (MIA) u12.5 pts · 58% → 12  
✅ Anderson (CHA) o2.5 ast · 58% → 4  
❌ Nesmith (IND) u20.5 pra · 58% → 24  
❌ Vucevic (ORL) u7.5 reb · 58% → 9  
✅ Nesmith (IND) u2.5 3pm · 58% → 1  
❌ Mobley (CLE) u3.5 ast · 58% → 4  
✅ Acuff (SAC) u3.5 reb · 58% → 2  
❌ Sabonis (SAC) o3.5 ast · 58% → 3  
✅ Acuff (SAC) u7.5 ast · 58% → 5  
✅ Murray (DEN) o2.5 3pm · 58% → 3  
❌ Brunson (NY) o1.5 3pm · 58% → 1  
❌ Gilgeous-Alexander (OKC) u31.5 pts · 58% → 40  
✅ Sharpe (BKN) u22.5 pra · 57% → 21  
❌ Grimes (LAL) o2.5 reb · 57% → 0  
❌ Dunn (PHX) u4.5 reb · 57% → 6  
❌ Gilgeous-Alexander (OKC) u41.5 pra · 57% → 49  
✅ Miller (CHA) o4.5 reb · 57% → 7  
✅ Champagnie (SA) u16.5 pra · 57% → 15  
✅ Ingram (LAC) u18.5 pts · 57% → 10  
✅ Murphy (BKN) u4.5 reb · 57% → 4  
❌ Nesmith (IND) u2.5 ast · 57% → 3  
❌ McDaniels (MIN) o1.5 3pm · 57% → 1  
✅ Acuff (SAC) u34.5 pra · 57% → 32  
✅ McCain (OKC) o2.5 3pm · 57% → 6  
❌ LaVine (SAC) u2.5 3pm · 57% → 3  
❌ McDaniels (MIN) o19.5 pts · 57% → 16  
❌ Merrill (CLE) u15.5 pra · 57% → 17  
✅ Okongwu (ATL) u26.5 pra · 57% → 25  
❌ Williams (OKC) u4.5 reb · 57% → 8  
❌ Doncic (LAL) u7.5 ast · 57% → 11  
✅ Harden (CLE) u19.5 pts · 57% → 19  
✅ Thompson (MIA) u3.5 3pm · 57% → 3  
❌ Booker (PHX) u35.5 pra · 57% → 52  
✅ Ware (MIL) o29.5 pra · 57% → 46  
❌ McCain (OKC) u23.5 pra · 57% → 33  
❌ Demin (BKN) u12.5 pra · 57% → 17  
❌ Kispert (ATL) u3.5 reb · 57% → 5  
✅ Mara (OKC) u8.5 reb · 57% → 7  
❌ Murray (DEN) u36.5 pra · 57% → 44  
❌ Reid (CHA) o8.5 reb · 57% → 7  
✅ Daniels (ATL) u26.5 pra · 56% → 25  
✅ McCollum (ATL) o1.5 3pm · 56% → 3  
❌ Towns (NY) u19.5 pts · 56% → 24  
✅ Randle (BKN) u6.5 reb · 56% → 5  
❌ Bridges (NY) u13.5 pts · 56% → 15  
✅ Bane (ORL) u3.5 reb · 56% → 2  
❌ Ighodaro (PHX) u4.5 reb · 56% → 8  
❌ Ware (MIL) u1.5 3pm · 56% → 5  
✅ Hartenstein (OKC) u25.5 pra · 56% → 10  
✅ Okongwu (ATL) u15.5 pts · 56% → 13  
❌ Niederhauser (LAC) u4.5 reb · 56% → 9  
✅ Larsson (MIA) u15.5 pra · 56% → 12  
✅ Mitchell (MIA) u7.5 ast · 56% → 7  
✅ Nembhard (IND) u7.5 ast · 56% → 5  
✅ Adebayo (MIA) u8.5 reb · 56% → 6  
❌ Black (ORL) u13.5 pts · 56% → 17  
✅ Dieng (MIL) o3.5 reb · 56% → 7  
❌ Ingram (LAC) u4.5 reb · 56% → 5  
✅ Adebayo (MIA) u18.5 pts · 56% → 18  
❌ Hart (NY) u1.5 3pm · 56% → 2  
✅ Reid (CHA) o2.5 ast · 56% → 4  
❌ Kalkbrenner (CHA) o5.5 reb · 56% → 2  
✅ Burries (MIL) o1.5 3pm · 56% → 4  
❌ Johnson (DEN) u3.5 reb · 55% → 5  
✅ Grimes (LAL) o2.5 ast · 55% → 3  
✅ Booker (PHX) u2.5 3pm · 55% → 2  
❌ Vassell (SA) u17.5 pra · 55% → 24  
✅ Nesmith (IND) u3.5 reb · 55% → 1  
❌ Miller (CHA) o28.5 pra · 55% → 23  
❌ Acuff (SAC) u23.5 pts · 55% → 25  
❌ Dunn (PHX) u11.5 pra · 55% → 15  
✅ Siakam (IND) u20.5 pts · 55% → 9  
❌ Diabate (CHA) o20.5 pra · 55% → 17  
✅ Murray (DEN) u4.5 reb · 55% → 4  
❌ Grimes (LAL) o1.5 3pm · 55% → 1  
❌ Fears (NO) u14.5 pts · 55% → 27  
✅ Merrill (CLE) u2.5 3pm · 55% → 2  
✅ Wembanyama (SA) o1.5 3pm · 55% → 3  
✅ Mara (OKC) u2.5 ast · 55% → 1  
❌ Vucevic (ORL) u2.5 ast · 55% → 4  
❌ Toppin (IND) o1.5 3pm · 55% → 0  
✅ Silva (ORL) u13.5 pts · 55% → 11  
❌ Vassell (SA) u3.5 reb · 55% → 6  
✅ Silva (ORL) u19.5 pra · 55% → 14  
❌ Murray (DEN) u25.5 pts · 55% → 32  
✅ Flemings (ATL) o5.5 ast · 55% → 7  
✅ Dort (ATL) o1.5 3pm · 55% → 2  
❌ Lopez (LAC) o17.5 pra · 55% → 13  
✅ LaVine (SAC) u2.5 ast · 55% → 1  
❌ LaVine (SAC) u17.5 pts · 55% → 29  
❌ Green (NO) u14.5 pts · 55% → 24  
✅ Dunn (PHX) o0.5 3pm · 55% → 1  
❌ Dunn (DEN) u3.5 ast · 55% → 7  
✅ Castle (SA) o1.5 3pm · 54% → 4  
✅ Burries (MIL) o27.5 pra · 54% → 34  
✅ Burries (MIL) o16.5 pts · 54% → 26  
✅ Mamukelashvili (LAL) u3.5 reb · 54% → 2  
✅ Gillespie (PHX) u17.5 pra · 54% → 15  
✅ Carter (ORL) o0.5 3pm · 54% → 3  
❌ Gillespie (PHX) u3.5 ast · 54% → 4  
❌ Wolf (BKN) u16.5 pra · 54% → 23  
✅ Gilgeous-Alexander (OKC) o5.5 ast · 54% → 7  
✅ Vassell (SA) o1.5 3pm · 54% → 2  
❌ LaRavia (LAL) u12.5 pra · 54% → 20  
✅ Gillespie (PHX) u2.5 3pm · 54% → 2  
✅ Larsson (MIA) u2.5 ast · 54% → 0  
✅ Bridges (PHX) u25.5 pra · 54% → 22  
❌ McCain (OKC) u17.5 pts · 54% → 24  
❌ Daniels (ATL) u8.5 reb · 54% → 11  
✅ Allen (CHA) u3.5 reb · 53% → 0  
✅ Harris (SA) o16.5 pra · 53% → 17  
✅ Watson (CLE) u16.5 pra · 53% → 12  
✅ Schroder (CHA) u4.5 ast · 53% → 3  
❌ Murphy (BKN) u16.5 pts · 53% → 23  
❌ Black (ORL) u4.5 reb · 53% → 7  
❌ Towns (NY) o3.5 ast · 53% → 3  
❌ Demin (BKN) u1.5 3pm · 53% → 3  
❌ Mitchell (MIA) u2.5 reb · 53% → 3  
❌ Ingram (LAC) o3.5 ast · 53% → 2  
✅ Randle (BKN) u1.5 3pm · 53% → 1  
✅ LaRavia (LAL) o3.5 reb · 53% → 4  
❌ Antetokounmpo (MIA) u0.5 3pm · 53% → 1  
❌ Murphy (BKN) u23.5 pra · 53% → 28  
✅ Jokic (DEN) u8.5 ast · 52% → 3  
❌ Sanders (LAC) o1.5 3pm · 52% → 1  
✅ Carter (ORL) o19.5 pra · 52% → 23  
❌ Silva (ORL) u2.5 3pm · 52% → 3  
✅ Ware (MIL) o16.5 pts · 52% → 29  
✅ Johnson (DEN) o1.5 3pm · 52% → 4  
❌ Dunn (DEN) o0.5 3pm · 52% → 0  
❌ Dort (ATL) u3.5 reb · 52% → 4  
❌ Caruso (OKC) o2.5 ast · 52% → 1  
❌ Green (NO) o2.5 ast · 52% → 0  
✅ Brown (BKN) o2.5 3pm · 52% → 3  
✅ Miller (CHA) u3.5 ast · 52% → 2  
✅ Suggs (ORL) u4.5 reb · 52% → 4  
✅ Ingram (LAC) u1.5 3pm · 52% → 0  
❌ Miller (CHA) o20.5 pts · 52% → 14  
❌ Grimes (LAL) o17.5 pra · 52% → 15  
❌ Vassell (SA) o2.5 ast · 52% → 2  
✅ Hart (NY) u20.5 pra · 52% → 14  
✅ Jokic (DEN) u10.5 reb · 52% → 10  
❌ LaVine (SAC) u22.5 pra · 52% → 36  
✅ Nembhard (IND) u1.5 3pm · 52% → 0  
✅ Bridges (PHX) u16.5 pts · 52% → 12  
❌ Acuff (SAC) o2.5 3pm · 52% → 1  
✅ Antetokounmpo (MIA) o4.5 ast · 52% → 8  
❌ Williams (OKC) u15.5 pra · 52% → 23  
❌ Green (NO) u1.5 3pm · 51% → 3  
✅ Hart (NY) u6.5 reb · 51% → 2  
❌ Murray (DEN) u5.5 ast · 51% → 8  
❌ Burries (MIL) o6.5 reb · 51% → 3  
❌ Strus (LAC) o4.5 reb · 51% → 3  
❌ Toppin (IND) u3.5 reb · 51% → 4  
❌ Mara (OKC) o12.5 pts · 51% → 6  
✅ Bagley (DEN) o4.5 reb · 51% → 6  
❌ Reid (CHA) o2.5 3pm · 51% → 1  
✅ Vucevic (ORL) o18.5 pra · 51% → 26  
❌ Siakam (IND) o1.5 3pm · 51% → 0  
❌ Mitchell (CLE) u2.5 3pm · 51% → 3  
❌ Caruso (OKC) u1.5 3pm · 51% → 3  
❌ Lopez (LAC) o4.5 reb · 51% → 4  
❌ Hartenstein (OKC) u3.5 ast · 51% → 5  
✅ Harris (SA) u4.5 reb · 51% → 4  
❌ Murphy (BKN) u2.5 3pm · 51% → 7  
❌ Dunn (DEN) u3.5 reb · 51% → 4  
✅ Watson (CLE) o3.5 reb · 51% → 4  
✅ Carter (ORL) u7.5 reb · 51% → 5  
✅ Bridges (PHX) o2.5 ast · 51% → 5  
❌ Wembanyama (SA) u2.5 ast · 51% → 3  
❌ Mitchell (MIA) o1.5 3pm · 51% → 1  
❌ McConnell (IND) o4.5 ast · 51% → 2  
✅ Mara (OKC) u23.5 pra · 51% → 14  
❌ Wolf (BKN) u1.5 3pm · 51% → 4  
❌ Oubre (IND) o1.5 3pm · 50% → 1  
✅ Strawther (DEN) o1.5 3pm · 50% → 2  
❌ Williams (OKC) u1.5 3pm · 50% → 4  
✅ Mamukelashvili (LAL) u11.5 pra · 50% → 6  
✅ Sharpe (BKN) o3.5 ast · 50% → 5  
❌ Murphy (BKN) o2.5 ast · 50% → 1  
✅ Gilgeous-Alexander (OKC) u3.5 reb · 50% → 2  
❌ Strus (LAC) o17.5 pra · 50% → 16  
✅ Okongwu (ATL) o2.5 ast · 50% → 3  
✅ Booker (PHX) o4.5 ast · 50% → 9  
❌ Harden (CLE) u2.5 3pm · 50% → 3  
❌ Siakam (IND) o4.5 reb · 50% → 4  

### NBA game lines
_648 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     312 | 62%              |
| spread |     168 | 56%              |
| total  |     168 | 50%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      196 |     0.691  |    106 |     6.9 | +6.5%     |
| since it started | shadow    |      196 |     0.688  |     35 |     2.3 | +6.5%     |
| all logged lines | live      |      336 |     0.6903 |    188 |     9.1 | +4.8%     |
| all logged lines | shadow    |      336 |     0.6862 |     70 |     8.7 | +12.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_defense`:** NBA game lines counting team defense at full weight, adjusted for opponents faced, plus who's playing (live counts defense at half and ignores who's out) · started 2026-12-23

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      168 |     0.6589 |     75 |    -3.9 | -5.3%     |
| since it started | shadow    |      168 |     0.652  |     51 |    -0.6 | -1.1%     |
| all logged lines | live      |      168 |     0.6589 |     75 |    -3.9 | -5.3%     |
| all logged lines | shadow    |      168 |     0.652  |     51 |    -0.6 | -1.1%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
