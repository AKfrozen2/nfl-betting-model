## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      3080 | 47%           | 81%         | 90%         | 89%      |        5.1 |
| REB    |      3080 | 49%           | 89%         | 93%         | 96%      |        2   |
| AST    |      3080 | 47%           | 91%         | 94%         | 96%      |        1.5 |
| 3PM    |      3080 | 48%           | 94%         | 95%         | 98%      |        1   |
| PRA    |      3080 | 47%           | 82%         | 91%         | 91%      |        6.4 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-26) | 21 | 11–10 | +0.5 | +2.3% |
|   · props | 8 | 3–5 | -2.0 | -25.4% |
|   · game lines | 13 | 8–5 | +2.5 | +19.3% |
| All graded | 792 | 411–381 | -14.1 | -1.8% |
|   · props | 561 | 294–267 | -18.6 | -3.3% |
|   · game lines | 231 | 117–114 | +4.6 | +2.0% |
| ⚠️ EV over +30% (not in totals) | 52 | 27–25 | +11.9 | +23.0% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 252 lines (error 0.682 vs 0.682 live)
- `nba_dvp`: behind live after 188 lines (error 0.706 vs 0.703 live)
- `game_market50`: about even after 168 lines (error 0.684 vs 0.683 live)
- `nba_defense`: about even after 112 lines (error 0.666 vs 0.666 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_6965 graded · 314 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    2363 | 50%         | -244.08 |     2362 |
| 🟡 55–60% |    1958 | 54%         | -145.35 |     1956 |
| 🟢 60%+   |    2644 | 60%         | -118.63 |     2550 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   3251 | 54%   | -167.25 | -5.1%     |
| EV > +5%  |   2076 | 54%   |  -66.8  | -3.2%     |
| EV > +10% |   1225 | 52%   |  -66.71 | -5.4%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1216 | 55%   |  -20.39 | -1.7%     |
| EV > +5%  |    391 | 56%   |    7.65 | +2.0%     |
| EV > +10% |    138 | 59%   |    7.6  | +5.5%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 6965 graded priced lines, recent lines count more; overall 74% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1270 | 75%      | 25%     | 0.672 / 0.664             |
| points   |    1062 | 77%      | 23%     | 0.698 / 0.688             |
| pra      |    1544 | 77%      | 23%     | 0.700 / 0.685             |
| ra       |      27 | 57%      | 43%     | 0.603 / 0.601             |
| rebounds |    1593 | 54%      | 46%     | 0.685 / 0.684             |
| steals   |      17 | 62%      | 38%     | 0.681 / 0.627             |
| stocks   |       8 | 57%      | 43%     | 0.647 / 0.638             |
| threes   |    1444 | 81%      | 19%     | 0.682 / 0.676             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      252 |     0.6824 |      5 |    -1   | -20.6%    |
| since it started | shadow    |      252 |     0.6823 |      0 |     0   | –         |
| all logged lines | live      |      565 |     0.6739 |     14 |     3.4 | +24.5%    |
| all logged lines | shadow    |      565 |     0.6744 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_dvp`:** NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      188 |     0.7032 |     70 |    -1.6 | -2.3%     |
| since it started | shadow    |      188 |     0.7061 |     73 |    -7.9 | -10.9%    |
| all logged lines | live      |      188 |     0.7032 |     70 |    -1.6 | -2.3%     |
| all logged lines | shadow    |      188 |     0.7061 |     73 |    -7.9 | -10.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Sat Dec 26 results:** model 215–149 · 🟢 75–40 · +3.02 units
❌ Porter (ORL) o2.5 ast · 84% → 0  
✅ Sarr (WSH) o18.5 pra · 80% → 34  
✅ Sarr (WSH) o5.5 reb · 80% → 10  
❌ Williams (POR) u7.5 reb · 79% → 10  
✅ Young (WSH) o27.5 pra · 78% → 28  
❌ Dybantsa (WSH) o6.5 reb · 78% → 3  
✅ Lopez (LAC) o15.5 pra · 78% → 16  
❌ Young (WSH) o1.5 3pm · 76% → 1  
❌ Williams (POR) u14.5 pra · 76% → 17  
❌ Lopez (LAC) o3.5 reb · 76% → 2  
✅ Queen (NO) u19.5 pra · 76% → 15  
✅ Young (WSH) o7.5 ast · 75% → 10  
✅ Green (NO) u4.5 ast · 75% → 0  
❌ Schroder (CHA) u1.5 3pm · 74% → 3  
✅ Johnson (DAL) u0.5 3pm · 73% → 0  
✅ Reed (DET) u0.5 3pm · 73% → 0  
✅ Demin (BKN) u16.5 pra · 73% → 11  
✅ Queen (NO) u0.5 3pm · 73% → 0  
❌ Young (WSH) o17.5 pts · 73% → 13  
✅ Graves (TOR) u1.5 3pm · 73% → 1  
✅ Collins (DET) u6.5 reb · 72% → 0  
✅ Missi (NO) u6.5 reb · 71% → 6  
✅ Johnson (DAL) u21.5 pra · 70% → 20  
❌ Sensabaugh (UTAH) u2.5 ast · 70% → 3  
✅ Thompson (DET) u8.5 reb · 70% → 3  
✅ Queen (NO) u2.5 ast · 70% → 2  
✅ Queen (NO) u6.5 reb · 70% → 5  
✅ Edey (MEM) u17.5 pra · 70% → 13  
❌ Ejiofor (ATL) o3.5 reb · 69% → 3  
✅ Thompson (DET) u26.5 pra · 69% → 20  
❌ Johnson (DAL) u7.5 reb · 69% → 10  
✅ Thompson (DET) u12.5 pts · 69% → 12  
✅ Edey (MEM) u7.5 reb · 69% → 4  
✅ Coward (MEM) u30.5 pra · 68% → 27  
✅ Martin (DAL) u3.5 ast · 68% → 3  
✅ Jackson (UTAH) o0.5 3pm · 68% → 2  
✅ Shead (TOR) u1.5 3pm · 68% → 0  
✅ Robinson (DET) o14.5 pra · 68% → 20  
❌ Williamson (NO) u0.5 3pm · 68% → 1  
✅ Dybantsa (WSH) o28.5 pra · 68% → 33  
✅ Grant (MEM) u11.5 pts · 68% → 7  
✅ Coward (MEM) u19.5 pts · 68% → 15  
❌ Cissoko (POR) o0.5 3pm · 67% → 0  
✅ Gafford (DAL) u0.5 3pm · 67% → 0  
✅ Markkanen (UTAH) u3.5 3pm · 67% → 3  
❌ Boozer (MEM) o19.5 pra · 67% → 18  
✅ Johnson (DAL) u11.5 pts · 67% → 8  
✅ Vucevic (ORL) u1.5 3pm · 67% → 1  
❌ Claxton (CHI) u6.5 reb · 67% → 15  
❌ Brown (BKN) u18.5 pts · 67% → 23  
✅ Kent (POR) u1.5 3pm · 67% → 1  
✅ Okongwu (ATL) o1.5 3pm · 66% → 3  
✅ Powell (CHI) u26.5 pra · 66% → 22  
❌ Aldama (DAL) u19.5 pra · 66% → 23  
❌ Brown (BKN) u25.5 pra · 66% → 33  
❌ Joe (DET) u21.5 pra · 66% → 31  
❌ Murray (PHX) o3.5 ast · 66% → 1  
✅ Kent (POR) u2.5 reb · 66% → 1  
✅ Holiday (POR) o1.5 3pm · 65% → 2  
✅ Powell (CHI) u21.5 pts · 65% → 21  
✅ Okoro (CHI) o0.5 3pm · 65% → 1  
✅ Buzelis (CHI) u2.5 3pm · 65% → 1  
✅ Coward (MEM) u7.5 reb · 65% → 6  
✅ Murray-Boyles (TOR) u24.5 pra · 65% → 23  
❌ Joe (DET) u15.5 pts · 65% → 28  
❌ Spencer (MEM) u26.5 pra · 65% → 35  
✅ Gordon (LAC) o2.5 ast · 65% → 3  
❌ Buzelis (CHI) u5.5 reb · 65% → 8  
✅ Suggs (ORL) u17.5 pts · 65% → 8  
❌ Ingram (LAC) o3.5 ast · 65% → 0  
✅ Collins (DET) u21.5 pra · 64% → 0  
✅ Johnson (DAL) u2.5 ast · 64% → 2  
✅ Miller (CHA) o4.5 reb · 64% → 5  
✅ Giddey (CHI) u7.5 reb · 64% → 7  
❌ Walter (TOR) o1.5 3pm · 64% → 1  
❌ Schroder (CHA) u18.5 pra · 64% → 27  
✅ Randle (BKN) u4.5 ast · 63% → 3  
❌ Randle (BKN) u33.5 pra · 63% → 45  
✅ Collins (DET) u14.5 pts · 63% → 0  
✅ Dybantsa (WSH) o17.5 pts · 63% → 25  
✅ Avdija (POR) u38.5 pra · 63% → 19  
✅ Quickley (TOR) o5.5 ast · 63% → 6  
❌ Jenkins (DET) u3.5 reb · 63% → 4  
✅ Kalkbrenner (CHA) u18.5 pra · 63% → 12  
✅ Sharpe (BKN) u9.5 reb · 63% → 8  
✅ Jenkins (DET) u2.5 3pm · 63% → 0  
❌ George (UTAH) u7.5 ast · 63% → 8  
✅ Fears (NO) u1.5 3pm · 63% → 0  
❌ Markkanen (UTAH) u6.5 reb · 63% → 8  
✅ Green (NO) u24.5 pra · 62% → 12  
✅ Salaun (CHA) u1.5 3pm · 62% → 0  
❌ Dort (ATL) u2.5 3pm · 62% → 4  
❌ Coward (MEM) u3.5 ast · 62% → 6  
✅ Giddey (CHI) u1.5 3pm · 62% → 0  
✅ Aldama (DAL) u2.5 ast · 62% → 2  
✅ Brown (BKN) u4.5 ast · 62% → 4  
✅ Jackson (UTAH) u4.5 reb · 62% → 4  
❌ Lopez (LAC) o1.5 3pm · 62% → 1  
❌ Wagler (LAC) o2.5 ast · 61% → 1  
❌ Randle (BKN) u21.5 pts · 61% → 33  
❌ Spencer (MEM) u15.5 pts · 61% → 20  
✅ Silva (ORL) o18.5 pra · 61% → 20  
✅ Porter (NO) u19.5 pts · 61% → 19  
✅ Gafford (DAL) u2.5 ast · 61% → 0  
✅ Sensabaugh (UTAH) u2.5 3pm · 61% → 1  
❌ Aldama (DAL) u1.5 3pm · 60% → 3  
✅ Reid (CHA) o2.5 ast · 60% → 3  
✅ Huerter (DET) u1.5 3pm · 60% → 1  
❌ Flagg (DAL) u8.5 ast · 60% → 15  
❌ Dunn (PHX) u4.5 reb · 60% → 5  
✅ Reid (CHA) o30.5 pra · 60% → 44  
✅ Avdija (POR) u23.5 pts · 60% → 9  
❌ Spencer (MEM) u3.5 reb · 60% → 4  
✅ Boozer (MEM) u1.5 3pm · 60% → 1  
✅ Fears (NO) u5.5 ast · 60% → 4  
✅ Gordon (LAC) u1.5 3pm · 60% → 0  
❌ Suggs (ORL) o1.5 3pm · 60% → 1  
✅ Wells (MEM) u12.5 pra · 60% → 11  
✅ Powell (CHI) u2.5 3pm · 60% → 1  
✅ George (UTAH) u2.5 3pm · 60% → 2  
✅ Risacher (DAL) u12.5 pts · 60% → 3  
✅ Murray (PHX) u1.5 3pm · 59% → 1  
✅ Bridges (PHX) o1.5 3pm · 59% → 2  
❌ Gordon (LAC) o21.5 pra · 59% → 19  
❌ Fears (NO) u4.5 reb · 59% → 5  
✅ Nesmith (IND) u22.5 pra · 59% → 22  
❌ Miller (CHA) o2.5 3pm · 59% → 2  
✅ Shead (TOR) u17.5 pra · 59% → 6  
✅ Carter (ORL) o7.5 reb · 59% → 12  
✅ Toppin (IND) u4.5 reb · 59% → 2  
❌ Williamson (NO) u22.5 pts · 59% → 29  
❌ Giddey (CHI) u26.5 pra · 59% → 27  
✅ Green (NO) u16.5 pts · 59% → 11  
❌ Ighodaro (PHX) o12.5 pra · 59% → 7  
✅ Jenkins (DET) u15.5 pts · 59% → 9  
❌ Zubac (IND) u10.5 reb · 59% → 14  
❌ Williamson (NO) u31.5 pra · 59% → 37  
✅ Williamson (NO) o2.5 ast · 59% → 4  
✅ Reed (DET) u6.5 reb · 59% → 5  
✅ George (UTAH) u31.5 pra · 59% → 28  
❌ Nembhard (IND) o1.5 3pm · 59% → 1  
✅ Avdija (POR) u7.5 reb · 59% → 6  
✅ Wells (MEM) u1.5 3pm · 58% → 0  
✅ Morant (POR) o5.5 ast · 58% → 9  
✅ Demin (BKN) u2.5 ast · 58% → 2  
✅ Morant (POR) o2.5 reb · 58% → 8  
❌ Martin (DAL) u1.5 3pm · 58% → 2  
❌ Morant (POR) u19.5 pts · 58% → 35  
❌ Flagg (DAL) u45.5 pra · 58% → 63  
❌ Toppin (IND) o1.5 3pm · 58% → 1  
❌ Booker (PHX) u38.5 pra · 58% → 40  
✅ Dybantsa (WSH) u1.5 3pm · 58% → 0  
✅ Suggs (ORL) u27.5 pra · 58% → 18  
✅ Risacher (DAL) u1.5 3pm · 58% → 1  
✅ Wagler (LAC) u4.5 reb · 58% → 4  
✅ Wagler (LAC) u15.5 pts · 58% → 7  
❌ Camara (POR) u20.5 pra · 58% → 25  
✅ Flagg (DAL) u7.5 reb · 58% → 7  
❌ Murray-Boyles (TOR) u6.5 reb · 58% → 9  
✅ Kalkbrenner (CHA) u7.5 reb · 58% → 5  
✅ Okongwu (ATL) o2.5 ast · 58% → 3  
✅ Barrett (TOR) o3.5 ast · 58% → 5  
✅ Murray-Boyles (TOR) u13.5 pts · 57% → 12  
✅ Thompson (DET) u5.5 ast · 57% → 5  
❌ Graves (TOR) u5.5 reb · 57% → 7  
❌ Murray (PHX) o3.5 reb · 57% → 0  
✅ Bey (NO) o16.5 pra · 57% → 27  
✅ Suggs (ORL) o4.5 reb · 57% → 7  
❌ Jenkins (DET) u23.5 pra · 57% → 26  
❌ Booker (PHX) u29.5 pts · 57% → 31  
✅ Reid (CHA) o9.5 reb · 57% → 10  
❌ Booker (PHX) o4.5 ast · 57% → 4  
❌ Clingan (POR) u10.5 reb · 57% → 14  
✅ Goodwin (PHX) o1.5 3pm · 57% → 3  
❌ Spencer (MEM) u2.5 3pm · 57% → 3  
❌ Nesmith (IND) u15.5 pts · 57% → 18  
❌ Bailey (UTAH) o1.5 3pm · 57% → 1  
❌ Randle (BKN) u1.5 3pm · 57% → 3  
❌ Boozer (MEM) o3.5 ast · 57% → 1  
❌ Porter (NO) u27.5 pra · 57% → 31  
❌ Ingram (LAC) o28.5 pra · 57% → 20  
✅ Black (ORL) o12.5 pts · 57% → 18  
❌ Camara (POR) o2.5 3pm · 57% → 2  
✅ Daniels (ATL) o24.5 pra · 57% → 40  
✅ Siakam (IND) u5.5 reb · 57% → 5  
❌ Cissoko (POR) o2.5 reb · 57% → 2  
❌ Clingan (POR) u23.5 pra · 57% → 37  
✅ Collins (DET) u1.5 3pm · 56% → 0  
✅ Barrett (TOR) o28.5 pra · 56% → 42  
✅ Bane (ORL) o26.5 pra · 56% → 37  
✅ Quickley (TOR) u18.5 pts · 56% → 17  
✅ Henderson (POR) u18.5 pra · 56% → 12  
✅ Siakam (IND) o1.5 3pm · 56% → 2  
✅ Henderson (POR) o1.5 3pm · 56% → 2  
✅ Sharpe (BKN) u22.5 pra · 56% → 19  
✅ Okongwu (ATL) o25.5 pra · 56% → 40  
✅ Anderson (CHA) o1.5 3pm · 56% → 2  
✅ Oubre (IND) o3.5 reb · 56% → 8  
✅ Grant (MEM) u1.5 3pm · 56% → 0  
❌ Huerter (DET) o2.5 reb · 56% → 1  
❌ Flagg (DAL) u29.5 pts · 56% → 41  
❌ Camara (POR) u13.5 pts · 56% → 16  
❌ Buzelis (CHI) u21.5 pra · 56% → 29  
✅ Coward (MEM) u2.5 3pm · 56% → 2  
❌ Clingan (POR) o0.5 3pm · 56% → 0  
❌ Porter (NO) u6.5 reb · 56% → 9  
❌ Siakam (IND) u3.5 ast · 56% → 8  
❌ Landale (ATL) o4.5 reb · 56% → 3  
✅ Joe (DET) u2.5 reb · 56% → 0  
❌ Morant (POR) u28.5 pra · 56% → 52  
✅ George (UTAH) u3.5 reb · 56% → 3  
✅ Gafford (DAL) u23.5 pra · 55% → 18  
❌ Buzelis (CHI) u14.5 pts · 55% → 15  
✅ Murray (PHX) u14.5 pts · 55% → 9  
✅ Bane (ORL) o19.5 pts · 55% → 29  
✅ Avdija (POR) u6.5 ast · 55% → 4  
✅ Kispert (ATL) u2.5 3pm · 55% → 0  
✅ Joe (DET) o2.5 ast · 55% → 3  
✅ Black (ORL) o21.5 pra · 55% → 31  
✅ Siakam (IND) u22.5 pts · 55% → 20  
❌ Black (ORL) u4.5 ast · 55% → 6  
✅ Flemings (ATL) u12.5 pts · 55% → 12  
❌ Siakam (IND) u31.5 pra · 55% → 33  
❌ Avdija (POR) o1.5 3pm · 55% → 0  
✅ Wagler (LAC) u22.5 pra · 55% → 12  
✅ Nembhard (IND) u14.5 pts · 55% → 10  
❌ Schroder (CHA) u4.5 ast · 55% → 5  
✅ Black (ORL) u1.5 3pm · 55% → 1  
✅ Reid (CHA) o18.5 pts · 55% → 31  
✅ Sensabaugh (UTAH) u19.5 pra · 55% → 11  
✅ Nembhard (IND) u25.5 pra · 55% → 20  
✅ Murphy (BKN) o2.5 ast · 55% → 3  
❌ Bailey (UTAH) u4.5 reb · 55% → 9  
❌ Martin (DAL) u15.5 pra · 55% → 20  
❌ Nembhard (IND) o7.5 ast · 55% → 6  
✅ Miller (CHA) o30.5 pra · 55% → 31  
❌ Morant (POR) u1.5 3pm · 55% → 3  
❌ Spencer (MEM) u6.5 ast · 54% → 11  
❌ Zubac (IND) u25.5 pra · 54% → 30  
❌ Vucevic (ORL) u7.5 reb · 54% → 12  
❌ Sharpe (BKN) u3.5 ast · 54% → 5  
✅ Henderson (POR) u12.5 pts · 54% → 9  
❌ Murphy (BKN) u25.5 pra · 54% → 35  
❌ Robinson (DET) u13.5 pts · 54% → 16  
✅ McConnell (IND) o15.5 pra · 54% → 17  
✅ Williamson (NO) u5.5 reb · 54% → 4  
✅ Wolf (BKN) u5.5 reb · 54% → 4  
✅ Gordon (LAC) o5.5 reb · 54% → 6  
❌ Ighodaro (PHX) o4.5 reb · 54% → 1  
✅ Holiday (POR) o3.5 reb · 54% → 4  
❌ Dort (ATL) u17.5 pra · 54% → 21  
✅ Dunn (PHX) o0.5 3pm · 54% → 1  
❌ Gordon (LAC) o13.5 pts · 54% → 10  
❌ Kispert (ATL) o18.5 pra · 54% → 4  
❌ Bane (ORL) u3.5 ast · 54% → 6  
❌ Booker (PHX) u2.5 3pm · 54% → 4  
❌ Ingram (LAC) o19.5 pts · 54% → 19  
✅ Barrett (TOR) o19.5 pts · 54% → 28  
✅ Murray (PHX) u23.5 pra · 54% → 10  
❌ Shead (TOR) o5.5 ast · 53% → 4  
✅ Gafford (DAL) u7.5 reb · 53% → 7  
❌ Holiday (POR) o4.5 ast · 53% → 4  
✅ Silva (ORL) o13.5 pts · 53% → 17  
✅ Ingram (LAC) u5.5 reb · 53% → 1  
❌ Nesmith (IND) u2.5 3pm · 53% → 4  
✅ Okongwu (ATL) o15.5 pts · 53% → 29  
❌ Daniels (ATL) u8.5 reb · 53% → 14  
✅ Jenkins (DET) o4.5 ast · 53% → 13  
✅ Sensabaugh (UTAH) u3.5 reb · 53% → 1  
✅ Miller (LAC) o15.5 pra · 53% → 20  
✅ Risacher (DAL) u17.5 pra · 53% → 6  
✅ Fears (NO) u24.5 pra · 53% → 24  
❌ Markkanen (UTAH) u27.5 pra · 53% → 29  
✅ Bridges (PHX) u25.5 pra · 53% → 25  
✅ Markkanen (UTAH) u19.5 pts · 53% → 19  
✅ Barrett (TOR) o5.5 reb · 53% → 9  
✅ Silva (ORL) o2.5 3pm · 53% → 3  
✅ Risacher (DAL) u4.5 reb · 53% → 2  
✅ Goodwin (PHX) u4.5 reb · 53% → 3  
❌ Claxton (CHI) u16.5 pra · 53% → 34  
❌ Cissoko (POR) o10.5 pra · 53% → 3  
✅ Brown (BKN) o2.5 3pm · 53% → 5  
✅ Robinson (DET) o2.5 3pm · 53% → 4  
❌ Bridges (PHX) o5.5 reb · 53% → 5  
✅ Bey (NO) o1.5 3pm · 53% → 2  
✅ Nembhard (IND) o2.5 reb · 53% → 4  
❌ Miller (LAC) u4.5 reb · 53% → 10  
✅ Quickley (TOR) u28.5 pra · 52% → 28  
✅ Maluach (PHX) o15.5 pra · 52% → 16  
✅ Ingram (LAC) o1.5 3pm · 52% → 2  
✅ Murphy (BKN) o2.5 3pm · 52% → 4  
❌ Jackson (UTAH) u19.5 pra · 52% → 20  
❌ Camara (POR) u4.5 reb · 52% → 7  
✅ Murray (MEM) u3.5 reb · 52% → 3  
❌ Henderson (POR) o2.5 ast · 52% → 0  
❌ Toppin (IND) o17.5 pra · 52% → 9  
❌ Dort (ATL) o3.5 reb · 52% → 2  
✅ Robinson (DET) u2.5 ast · 52% → 2  
❌ Flemings (ATL) o21.5 pra · 52% → 21  
✅ Huerter (DET) u3.5 ast · 52% → 3  
❌ Sarr (WSH) u1.5 3pm · 52% → 4  
❌ Green (NO) o1.5 3pm · 52% → 1  
✅ Salaun (CHA) o3.5 reb · 52% → 4  
✅ Oubre (IND) o1.5 3pm · 52% → 2  
✅ Bailey (UTAH) u14.5 pts · 52% → 13  
❌ Flemings (ATL) u6.5 ast · 52% → 8  
✅ Aldama (DAL) u4.5 reb · 52% → 3  
✅ Miller (CHA) o3.5 ast · 52% → 7  
✅ Bey (NO) o3.5 reb · 52% → 8  
✅ George (UTAH) u19.5 pts · 52% → 17  
✅ Wagler (LAC) u1.5 3pm · 52% → 0  
✅ Huerter (DET) u16.5 pra · 52% → 11  
✅ Suggs (ORL) u5.5 ast · 52% → 3  
❌ Porter (NO) o2.5 3pm · 52% → 1  
✅ Bridges (PHX) u16.5 pts · 52% → 16  
✅ Powell (CHI) u2.5 reb · 51% → 1  
✅ Green (NO) u3.5 reb · 51% → 1  
❌ Demin (BKN) o1.5 3pm · 51% → 1  
❌ Maluach (PHX) o6.5 reb · 51% → 6  
❌ Sanders (LAC) o13.5 pra · 51% → 8  
❌ Randle (BKN) u6.5 reb · 51% → 9  
✅ Holiday (POR) o12.5 pts · 51% → 13  
✅ Quickley (TOR) o3.5 reb · 51% → 5  
❌ Vucevic (ORL) u20.5 pra · 51% → 23  
❌ Alexander-Walker (ATL) o29.5 pra · 51% → 20  
❌ Barrett (TOR) o1.5 3pm · 51% → 1  
✅ Murphy (BKN) o16.5 pts · 51% → 27  
✅ Fears (NO) o14.5 pts · 51% → 15  
❌ Boozer (MEM) o6.5 reb · 51% → 6  
❌ Giddey (CHI) u7.5 ast · 51% → 9  
✅ Miller (CHA) u22.5 pts · 51% → 19  
✅ Okongwu (ATL) o7.5 reb · 51% → 8  
❌ Nesmith (IND) o3.5 reb · 51% → 1  
✅ Bane (ORL) u3.5 3pm · 51% → 3  
✅ Kispert (ATL) u13.5 pts · 51% → 0  
❌ Flagg (DAL) o1.5 3pm · 51% → 0  
❌ Daniels (ATL) o6.5 ast · 51% → 4  
✅ Alexander-Walker (ATL) u3.5 3pm · 51% → 1  
✅ Wolf (BKN) u1.5 3pm · 51% → 0  
✅ Quickley (TOR) u2.5 3pm · 51% → 0  
✅ Reid (CHA) o2.5 3pm · 51% → 3  
❌ Slawson (IND) u0.5 3pm · 51% → 1  
✅ Silva (ORL) u4.5 reb · 51% → 3  
✅ Black (ORL) o4.5 reb · 51% → 7  
❌ Flemings (ATL) o3.5 reb · 50% → 1  
❌ Sanders (LAC) o1.5 3pm · 50% → 1  
❌ Henderson (POR) u2.5 reb · 50% → 3  
❌ Alexander-Walker (ATL) o22.5 pts · 50% → 12  
✅ Alexander-Walker (ATL) o3.5 ast · 50% → 4  
✅ Jackson (UTAH) o13.5 pts · 50% → 15  
❌ Reed (DET) o18.5 pra · 50% → 16  
❌ Murray (MEM) o0.5 3pm · 50% → 0  
❌ Joe (DET) u2.5 3pm · 50% → 7  
✅ Murphy (BKN) o4.5 reb · 50% → 5  
❌ Dybantsa (WSH) u3.5 ast · 50% → 5  
❌ Boozer (MEM) o12.5 pts · 50% → 11  
✅ Bridges (PHX) o2.5 ast · 50% → 4  
❌ Okoro (CHI) o2.5 reb · 50% → 1  
❌ Williams (CHA) o1.5 3pm · 50% → 1  
✅ Walter (TOR) u3.5 reb · 50% → 1  
✅ Carter (ORL) o22.5 pra · 50% → 23  
❌ Bailey (UTAH) u20.5 pra · 50% → 24  
✅ Gafford (DAL) u12.5 pts · 50% → 11  
❌ Holiday (POR) o21.5 pra · 50% → 21  

### NBA game lines
_592 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     284 | 60%              |
| spread |     154 | 58%              |
| total  |     154 | 52%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      168 |     0.683  |     90 |    10   | +11.1%    |
| since it started | shadow    |      168 |     0.6844 |     30 |     1.7 | +5.7%     |
| all logged lines | live      |      308 |     0.6859 |    172 |    12.2 | +7.1%     |
| all logged lines | shadow    |      308 |     0.6841 |     65 |     8.1 | +12.5%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_defense`:** NBA game lines counting team defense at full weight, adjusted for opponents faced, plus who's playing (live counts defense at half and ignores who's out) · started 2026-12-23

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      112 |     0.6662 |     48 |     3.1 | +6.4%     |
| since it started | shadow    |      112 |     0.6657 |     32 |     6   | +18.9%    |
| all logged lines | live      |      112 |     0.6662 |     48 |     3.1 | +6.4%     |
| all logged lines | shadow    |      112 |     0.6657 |     32 |     6   | +18.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
