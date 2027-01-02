## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      3365 | 47%           | 81%         | 90%         | 89%      |        5.1 |
| REB    |      3365 | 49%           | 89%         | 93%         | 96%      |        1.9 |
| AST    |      3365 | 48%           | 91%         | 94%         | 96%      |        1.5 |
| 3PM    |      3365 | 48%           | 94%         | 95%         | 98%      |        1   |
| PRA    |      3365 | 47%           | 82%         | 91%         | 91%      |        6.4 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2027-01-01) | 15 | 7–8 | -1.7 | -11.1% |
|   · props | 5 | 1–4 | -3.0 | -60.6% |
|   · game lines | 10 | 6–4 | +1.4 | +13.7% |
| All graded | 840 | 433–407 | -20.9 | -2.5% |
|   · props | 577 | 302–275 | -19.6 | -3.4% |
|   · game lines | 263 | 131–132 | -1.2 | -0.5% |
| ⚠️ EV over +30% (not in totals) | 63 | 31–32 | +13.2 | +20.9% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 332 lines (error 0.680 vs 0.680 live)
- `nba_dvp`: about even after 335 lines (error 0.701 vs 0.702 live)
- `nba_minutes`: ahead of live after 34 lines (error 0.815 vs 0.867 live)
- `game_market50`: ahead of live after 208 lines (error 0.687 vs 0.690 live)
- `nba_defense`: ahead of live after 192 lines (error 0.640 vs 0.649 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_7864 graded · 382 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    2630 | 50%         | -280.29 |     2629 |
| 🟡 55–60% |    2211 | 53%         | -170.58 |     2209 |
| 🟢 60%+   |    3023 | 58%         | -195.61 |     2925 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   3739 | 52%   | -273    | -7.3%     |
| EV > +5%  |   2404 | 52%   | -153.33 | -6.4%     |
| EV > +10% |   1430 | 51%   | -110.79 | -7.7%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1423 | 53%   |  -76.19 | -5.4%     |
| EV > +5%  |    473 | 54%   |  -12.26 | -2.6%     |
| EV > +10% |    172 | 53%   |   -7.55 | -4.4%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 7864 graded priced lines, recent lines count more; overall 86% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1426 | 78%      | 22%     | 0.677 / 0.668             |
| points   |    1189 | 90%      | 10%     | 0.708 / 0.688             |
| pra      |    1751 | 89%      | 11%     | 0.709 / 0.686             |
| ra       |      27 | 61%      | 39%     | 0.603 / 0.601             |
| rebounds |    1796 | 64%      | 36%     | 0.687 / 0.683             |
| steals   |      17 | 65%      | 35%     | 0.681 / 0.627             |
| stocks   |       8 | 61%      | 39%     | 0.647 / 0.638             |
| threes   |    1650 | 86%      | 14%     | 0.683 / 0.675             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      332 |     0.6802 |      5 |    -1   | -20.6%    |
| since it started | shadow    |      332 |     0.6796 |      0 |     0   | –         |
| all logged lines | live      |      645 |     0.6739 |     13 |     2.4 | +18.4%    |
| all logged lines | shadow    |      645 |     0.674  |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_dvp`:** NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      335 |      0.702 |    132 |    -3.6 | -2.7%     |
| since it started | shadow    |      335 |      0.701 |    132 |    -7.1 | -5.4%     |
| all logged lines | live      |      335 |      0.702 |    132 |    -3.6 | -2.7%     |
| all logged lines | shadow    |      335 |      0.701 |    132 |    -7.1 | -5.4%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_minutes`:** NBA props for players projected over 34 minutes, with their minutes pulled back to what such players have really played. Both before Underdog's price is mixed in · started 2026-12-31

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       34 |     0.8665 |     22 |   -10.5 | -47.6%    |
| since it started | shadow    |       34 |     0.8148 |     16 |    -6.6 | -41.6%    |
| all logged lines | live      |       34 |     0.8665 |     22 |   -10.5 | -47.6%    |
| all logged lines | shadow    |       34 |     0.8148 |     16 |    -6.6 | -41.6%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Fri Jan 1 results:** model 116–130 · 🟢 52–73 · -47.06 units
✅ Thomas (UTAH) u29.5 pra · 92% → 25  
✅ Porter (ORL) o2.5 ast · 78% → 5  
❌ Jackson (UTAH) o0.5 3pm · 77% → 0  
✅ Lopez (LAC) u24.5 pra · 76% → 6  
❌ Markkanen (UTAH) o27.5 pra · 76% → 16  
❌ Murray-Boyles (TOR) u26.5 pra · 76% → 35  
❌ George (BOS) u31.5 pra · 76% → 45  
❌ George (BOS) u22.5 pts · 76% → 33  
✅ Simons (PHI) u13.5 pra · 75% → 2  
❌ White (BOS) u26.5 pra · 75% → 44  
✅ Murray-Boyles (TOR) u3.5 ast · 75% → 2  
❌ Walsh (BOS) u1.5 3pm · 74% → 2  
❌ Vassell (SA) o2.5 ast · 74% → 1  
✅ Pritchard (BOS) u27.5 pra · 74% → 20  
❌ Jackson (UTAH) o18.5 pra · 74% → 13  
❌ Markkanen (UTAH) o6.5 reb · 74% → 2  
❌ Clayton (DAL) u17.5 pra · 73% → 19  
✅ Mykhailiuk (UTAH) o1.5 3pm · 73% → 4  
❌ White (BOS) u4.5 reb · 73% → 9  
❌ Murray-Boyles (TOR) u15.5 pts · 72% → 28  
❌ Wembanyama (SA) o1.5 3pm · 72% → 1  
❌ White (BOS) u16.5 pts · 72% → 28  
✅ Sheppard (HOU) u2.5 3pm · 71% → 1  
❌ Wembanyama (SA) o2.5 ast · 71% → 1  
❌ Young (WSH) o1.5 3pm · 71% → 1  
✅ George (BOS) u4.5 ast · 71% → 4  
✅ Marshall (DAL) u4.5 ast · 71% → 2  
✅ Murray-Boyles (TOR) u7.5 reb · 70% → 5  
✅ Wagler (LAC) u4.5 reb · 70% → 4  
❌ Johnson (WSH) u15.5 pra · 70% → 25  
✅ Pritchard (BOS) u18.5 pts · 70% → 10  
❌ George (BOS) u5.5 reb · 70% → 8  
✅ Vassell (SA) o1.5 3pm · 70% → 3  
❌ Pritchard (BOS) u5.5 ast · 70% → 6  
❌ Walter (TOR) u18.5 pra · 70% → 22  
✅ Vassell (SA) o18.5 pra · 69% → 21  
✅ Queta (BOS) u2.5 ast · 69% → 1  
❌ Markkanen (UTAH) o19.5 pts · 69% → 12  
✅ Mykhailiuk (UTAH) o13.5 pra · 69% → 22  
❌ Jackson (UTAH) o12.5 pts · 69% → 10  
❌ Walter (TOR) u12.5 pts · 68% → 18  
✅ Queta (BOS) u8.5 reb · 68% → 5  
✅ Young (WSH) o7.5 ast · 68% → 8  
❌ Walter (TOR) u2.5 3pm · 68% → 5  
❌ George (UTAH) o3.5 reb · 68% → 3  
✅ Sensabaugh (UTAH) o3.5 reb · 68% → 6  
✅ Gordon (LAC) u1.5 3pm · 68% → 0  
❌ Jackson (UTAH) o4.5 reb · 68% → 1  
✅ Marshall (DAL) u1.5 3pm · 67% → 0  
✅ Vucevic (ORL) u1.5 3pm · 67% → 1  
✅ Queta (BOS) u22.5 pra · 67% → 10  
✅ Risacher (DAL) o4.5 reb · 67% → 7  
✅ Bane (ORL) u3.5 3pm · 67% → 1  
❌ George (UTAH) o30.5 pra · 67% → 22  
✅ Embiid (PHI) u8.5 reb · 66% → 8  
✅ Sengun (HOU) u22.5 pts · 66% → 21  
✅ Sengun (HOU) u37.5 pra · 66% → 31  
✅ Vassell (SA) o11.5 pts · 66% → 19  
❌ Sensabaugh (UTAH) o18.5 pra · 66% → 18  
❌ Smith (HOU) u21.5 pra · 66% → 26  
❌ James (PHI) u6.5 reb · 65% → 11  
❌ George (UTAH) o18.5 pts · 65% → 14  
❌ Maxey (PHI) u2.5 3pm · 65% → 3  
❌ Thompson (HOU) u26.5 pra · 65% → 31  
❌ White (BOS) u5.5 ast · 65% → 7  
❌ Barrett (TOR) u23.5 pts · 65% → 25  
❌ Wagler (LAC) u22.5 pra · 65% → 33  
❌ Vassell (SA) o3.5 reb · 65% → 1  
✅ Durant (HOU) u4.5 reb · 65% → 4  
❌ Quickley (TOR) u7.5 ast · 65% → 8  
❌ Maxey (PHI) u3.5 reb · 65% → 4  
✅ Walsh (BOS) u3.5 reb · 65% → 3  
❌ Thompson (HOU) u6.5 reb · 65% → 8  
✅ Bane (ORL) u3.5 ast · 65% → 3  
❌ Wagler (LAC) u15.5 pts · 65% → 27  
❌ Quickley (TOR) u29.5 pra · 65% → 30  
✅ Risacher (DAL) o19.5 pra · 64% → 24  
❌ Dybantsa (WSH) o0.5 3pm · 64% → 0  
✅ Smith (HOU) u5.5 reb · 64% → 4  
❌ Barrett (TOR) u33.5 pra · 64% → 35  
✅ Black (ORL) u4.5 ast · 64% → 4  
❌ Eason (HOU) u1.5 3pm · 64% → 3  
❌ Eason (HOU) u5.5 reb · 64% → 6  
✅ Risacher (DAL) o12.5 pts · 64% → 15  
✅ Black (ORL) u1.5 3pm · 64% → 1  
✅ Dybantsa (WSH) o2.5 ast · 64% → 4  
❌ Wembanyama (SA) o44.5 pra · 63% → 35  
✅ Brown (PHI) u5.5 reb · 63% → 4  
✅ Barlow (PHI) u11.5 pra · 63% → 10  
✅ Johnson (WSH) u2.5 reb · 63% → 2  
❌ Murray-Boyles (TOR) u0.5 3pm · 63% → 2  
❌ Green (MIL) u14.5 pra · 63% → 18  
❌ Maxey (PHI) u23.5 pts · 63% → 28  
❌ George (BOS) u3.5 3pm · 63% → 4  
❌ Coulibaly (WSH) u14.5 pra · 63% → 24  
✅ Jenkins (DET) o1.5 3pm · 63% → 5  
❌ Brown (PHI) u30.5 pra · 63% → 37  
❌ Maxey (PHI) u31.5 pra · 62% → 37  
✅ Sengun (HOU) u8.5 reb · 62% → 7  
❌ Suggs (ORL) u5.5 ast · 62% → 6  
❌ White (BOS) u2.5 3pm · 62% → 3  
❌ Jenkins (DET) o4.5 ast · 62% → 3  
❌ Barrett (TOR) u4.5 ast · 61% → 5  
❌ Ware (MIL) u16.5 pts · 61% → 17  
❌ Bane (ORL) u25.5 pra · 61% → 30  
❌ Sensabaugh (UTAH) u2.5 ast · 61% → 3  
✅ Sengun (HOU) u6.5 ast · 61% → 3  
❌ George (UTAH) o7.5 ast · 61% → 5  
❌ Reed (DET) o5.5 reb · 61% → 1  
✅ Aldama (DAL) o5.5 reb · 61% → 7  
❌ Bane (ORL) u3.5 reb · 61% → 7  
✅ Christie (DAL) u2.5 3pm · 61% → 1  
❌ Smith (HOU) u13.5 pts · 61% → 18  
✅ Durant (HOU) u28.5 pra · 61% → 28  
❌ Wembanyama (SA) o11.5 reb · 60% → 10  
❌ Walter (TOR) u3.5 reb · 60% → 4  
❌ Thompson (HOU) u15.5 pts · 60% → 16  
❌ Embiid (PHI) u21.5 pts · 60% → 26  
❌ Wembanyama (SA) o29.5 pts · 60% → 24  
✅ Carrington (WSH) u2.5 ast · 60% → 2  
❌ Quickley (TOR) u2.5 3pm · 60% → 3  
✅ Durant (HOU) u20.5 pts · 60% → 18  
❌ Embiid (PHI) u33.5 pra · 60% → 35  
✅ Thomas (UTAH) u1.5 3pm · 60% → 1  
✅ Joe (DET) o2.5 ast · 60% → 6  
✅ Jenkins (DET) u3.5 reb · 60% → 2  
✅ VanVleet (HOU) u2.5 3pm · 60% → 0  
❌ Clayton (DAL) u1.5 3pm · 60% → 2  
✅ Gordon (LAC) u22.5 pra · 60% → 20  
❌ Carrington (WSH) u1.5 3pm · 59% → 2  
✅ Aldama (DAL) o1.5 3pm · 59% → 2  
✅ Aldama (DAL) o2.5 ast · 59% → 5  
✅ Ware (MIL) o24.5 pra · 59% → 29  
✅ Sarr (WSH) u7.5 reb · 59% → 4  
✅ Gordon (LAC) u13.5 pts · 59% → 9  
✅ Barlow (PHI) u3.5 reb · 59% → 0  
❌ Sanders (LAC) u2.5 reb · 59% → 4  
✅ Herro (MIL) o3.5 reb · 59% → 4  
✅ Johnson (DAL) o7.5 reb · 59% → 8  
✅ Suggs (ORL) u13.5 pts · 58% → 12  
❌ James (PHI) u6.5 ast · 58% → 11  
❌ Dybantsa (WSH) u18.5 pts · 58% → 23  
✅ Silva (ORL) u2.5 3pm · 58% → 1  
✅ Ware (MIL) u1.5 3pm · 58% → 1  
✅ Marshall (DAL) u23.5 pra · 58% → 19  
❌ Bane (ORL) u18.5 pts · 58% → 20  
❌ Eason (HOU) u16.5 pra · 58% → 23  
❌ Young (WSH) o28.5 pra · 58% → 25  
✅ VanVleet (HOU) u17.5 pra · 58% → 8  
❌ Quickley (TOR) u17.5 pts · 58% → 19  
✅ Aldama (DAL) o23.5 pra · 58% → 35  
❌ Brown (PHI) u20.5 pts · 58% → 30  
❌ Gordon (LAC) u5.5 reb · 57% → 9  
❌ Robinson (DET) o2.5 3pm · 57% → 2  
✅ Porter (ORL) o0.5 3pm · 57% → 4  
❌ Herro (MIL) u20.5 pts · 57% → 35  
❌ James (PHI) u29.5 pra · 57% → 39  
❌ Johnson (DAL) o22.5 pra · 57% → 20  
❌ VanVleet (HOU) u4.5 ast · 57% → 5  
❌ Joe (DET) o2.5 3pm · 57% → 1  
✅ Brown (PHI) u3.5 ast · 56% → 3  
✅ Black (ORL) u21.5 pra · 56% → 16  
✅ Ingram (LAC) u1.5 3pm · 56% → 0  
❌ Black (ORL) u4.5 reb · 56% → 6  
✅ Harper (SA) o30.5 pra · 56% → 42  
✅ Green (MIL) u2.5 reb · 56% → 2  
❌ Lopez (LAC) o1.5 3pm · 56% → 0  
✅ Carter (ORL) u7.5 reb · 56% → 6  
✅ Quickley (TOR) u3.5 reb · 56% → 3  
✅ Sanders (LAC) u13.5 pra · 56% → 9  
✅ Marshall (DAL) u15.5 pts · 55% → 14  
❌ Gordon (LAC) o2.5 ast · 55% → 2  
✅ Ware (MIL) o9.5 reb · 55% → 11  
✅ Thomas (UTAH) o2.5 ast · 55% → 3  
❌ Brown (PHI) u1.5 3pm · 55% → 4  
✅ Jenkins (DET) o13.5 pts · 55% → 25  
✅ Vucevic (ORL) u7.5 reb · 55% → 6  
✅ Dybantsa (WSH) o6.5 reb · 55% → 8  
✅ Ingram (LAC) u4.5 reb · 55% → 2  
❌ Thompson (HOU) u3.5 ast · 55% → 7  
✅ Barrett (TOR) u1.5 3pm · 55% → 1  
❌ Thompson (DET) u7.5 reb · 55% → 10  
✅ Suggs (ORL) u22.5 pra · 55% → 22  
✅ Silva (ORL) u18.5 pra · 55% → 12  
✅ Suggs (ORL) u4.5 reb · 55% → 4  
✅ Smith (HOU) o1.5 3pm · 55% → 3  
❌ Harper (SA) u1.5 3pm · 55% → 2  
❌ Thompson (DET) u5.5 ast · 54% → 6  
❌ Coulibaly (WSH) u3.5 reb · 54% → 5  
❌ Young (WSH) o17.5 pts · 54% → 14  
✅ Young (WSH) o2.5 reb · 54% → 3  
❌ Markkanen (UTAH) o3.5 3pm · 54% → 3  
✅ Huerter (DET) u1.5 3pm · 54% → 1  
✅ Sarr (WSH) u13.5 pts · 54% → 2  
✅ Barrett (TOR) u5.5 reb · 54% → 5  
❌ Robinson (DET) u2.5 ast · 54% → 3  
✅ Joe (DET) u15.5 pts · 54% → 14  
❌ Embiid (PHI) o0.5 3pm · 54% → 0  
✅ Black (ORL) u12.5 pts · 54% → 6  
❌ Risacher (DAL) o1.5 3pm · 54% → 0  
✅ Herro (MIL) o2.5 3pm · 53% → 6  
❌ Silva (ORL) o3.5 reb · 53% → 3  
❌ Herro (MIL) u28.5 pra · 53% → 40  
❌ Vucevic (ORL) u2.5 ast · 53% → 4  
✅ Jenkins (DET) o22.5 pra · 53% → 30  
✅ Sarr (WSH) u22.5 pra · 53% → 7  
✅ Carter (ORL) o0.5 3pm · 53% → 4  
✅ Silva (ORL) u12.5 pts · 53% → 7  
❌ Mykhailiuk (UTAH) u2.5 ast · 53% → 4  
❌ Joe (DET) u21.5 pra · 53% → 26  
✅ Maxey (PHI) o4.5 ast · 53% → 5  
✅ Herro (MIL) u4.5 ast · 52% → 1  
❌ Holland (DET) o3.5 reb · 52% → 3  
✅ Sarr (WSH) u1.5 3pm · 52% → 0  
✅ George (UTAH) o2.5 3pm · 52% → 3  
✅ James (PHI) u1.5 3pm · 52% → 1  
❌ Durant (HOU) u3.5 ast · 52% → 6  
❌ Embiid (PHI) o3.5 ast · 52% → 1  
❌ Durant (HOU) u1.5 3pm · 52% → 3  
✅ Harper (SA) o19.5 pts · 52% → 21  
❌ Thompson (DET) u23.5 pra · 52% → 30  
❌ Wagler (LAC) u1.5 3pm · 52% → 6  
✅ Marshall (DAL) u3.5 reb · 52% → 3  
❌ Christie (DAL) o2.5 reb · 52% → 2  
❌ James (PHI) u16.5 pts · 52% → 17  
❌ Sanders (LAC) o1.5 3pm · 52% → 0  
✅ Pritchard (BOS) u2.5 3pm · 51% → 2  
❌ Green (MIL) u2.5 3pm · 51% → 3  
❌ Carter (ORL) u19.5 pra · 51% → 29  
❌ Harper (SA) u6.5 ast · 51% → 12  
✅ Robinson (DET) u18.5 pra · 51% → 17  
❌ Harper (SA) u5.5 reb · 51% → 9  
❌ Suggs (ORL) u1.5 3pm · 51% → 2  
❌ Lopez (LAC) o4.5 reb · 51% → 1  
❌ Ingram (LAC) o3.5 ast · 51% → 0  
❌ Aldama (DAL) u15.5 pts · 51% → 23  
✅ Sensabaugh (UTAH) u2.5 3pm · 51% → 1  
❌ Ingram (LAC) o25.5 pra · 51% → 10  
❌ Dybantsa (WSH) u27.5 pra · 50% → 35  
✅ Johnson (DAL) o2.5 ast · 50% → 4  
✅ Ingram (LAC) u17.5 pts · 50% → 8  
✅ Johnson (WSH) o1.5 3pm · 50% → 4  
✅ Robinson (DET) u13.5 pts · 50% → 10  
❌ Huerter (DET) u3.5 ast · 50% → 5  
✅ Simons (PHI) u1.5 3pm · 50% → 0  
❌ Vucevic (ORL) u19.5 pra · 50% → 25  

### NBA game lines
_672 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     324 | 63%              |
| spread |     174 | 55%              |
| total  |     174 | 51%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      208 |     0.6902 |    116 |    10.2 | +8.8%     |
| since it started | shadow    |      208 |     0.6874 |     41 |     3.8 | +9.2%     |
| all logged lines | live      |      348 |     0.6898 |    198 |    12.3 | +6.2%     |
| all logged lines | shadow    |      348 |     0.6859 |     76 |    10.2 | +13.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_defense`:** NBA game lines counting team defense at full weight, adjusted for opponents faced, plus who's playing (live counts defense at half and ignores who's out) · started 2026-12-23

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      192 |     0.6492 |     91 |    -1.5 | -1.6%     |
| since it started | shadow    |      192 |     0.64   |     58 |     3.3 | +5.7%     |
| all logged lines | live      |      192 |     0.6492 |     91 |    -1.5 | -1.6%     |
| all logged lines | shadow    |      192 |     0.64   |     58 |     3.3 | +5.7%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
