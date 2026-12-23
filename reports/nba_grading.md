## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      2549 | 46%           | 81%         | 91%         | 89%      |        5   |
| REB    |      2549 | 49%           | 89%         | 93%         | 96%      |        2   |
| AST    |      2549 | 47%           | 91%         | 94%         | 96%      |        1.5 |
| 3PM    |      2549 | 49%           | 95%         | 96%         | 98%      |        1   |
| PRA    |      2549 | 47%           | 82%         | 91%         | 91%      |        6.3 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-22) | 6 | 4–2 | +2.0 | +34.0% |
|   · props | 1 | 1–0 | +1.1 | +115.0% |
|   · game lines | 5 | 3–2 | +0.9 | +17.8% |
| All graded | 736 | 383–353 | -13.4 | -1.8% |
|   · props | 548 | 288–260 | -16.8 | -3.1% |
|   · game lines | 188 | 95–93 | +3.4 | +1.8% |
| ⚠️ EV over +30% (not in totals) | 47 | 24–23 | +10.0 | +21.3% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 164 lines (error 0.686 vs 0.688 live)
- `nba_dvp`: behind live after 15 lines (error 0.680 vs 0.665 live)
- `game_market50`: about even after 112 lines (error 0.686 vs 0.684 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_5762 graded · 287 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    1940 | 50%         | -226.86 |     1939 |
| 🟡 55–60% |    1623 | 53%         | -135.21 |     1621 |
| 🟢 60%+   |    2199 | 60%         | -103.61 |     2107 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   2683 | 53%   | -167.03 | -6.2%     |
| EV > +5%  |   1727 | 54%   |  -53.74 | -3.1%     |
| EV > +10% |   1023 | 53%   |  -46.17 | -4.5%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1013 | 55%   |  -10.61 | -1.0%     |
| EV > +5%  |    341 | 57%   |    9.16 | +2.7%     |
| EV > +10% |    119 | 61%   |   10.26 | +8.6%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 5762 graded priced lines, recent lines count more; overall 77% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1074 | 68%      | 32%     | 0.664 / 0.658             |
| points   |     872 | 80%      | 20%     | 0.700 / 0.688             |
| pra      |    1271 | 83%      | 17%     | 0.705 / 0.686             |
| ra       |      27 | 58%      | 42%     | 0.603 / 0.601             |
| rebounds |    1318 | 59%      | 41%     | 0.685 / 0.683             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |    1175 | 81%      | 19%     | 0.683 / 0.676             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      164 |     0.6875 |      3 |    -1.2 | -41.0%    |
| since it started | shadow    |      164 |     0.6859 |      0 |     0   | –         |
| all logged lines | live      |      477 |     0.6742 |     11 |     2.2 | +19.9%    |
| all logged lines | shadow    |      477 |     0.6742 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_dvp`:** NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       15 |     0.6651 |      5 |     0.3 | +5.8%     |
| since it started | shadow    |       15 |     0.6798 |      7 |    -1.7 | -24.4%    |
| all logged lines | live      |       15 |     0.6651 |      5 |     0.3 | +5.8%     |
| all logged lines | shadow    |       15 |     0.6798 |      7 |    -1.7 | -24.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Tue Dec 22 results:** model 65–68 · 🟢 25–24 · -23.38 units
✅ Riley (WSH) u1.5 3pm · 78% → 1  
❌ Stirtz (OKC) o1.5 3pm · 73% → 1  
✅ Topic (OKC) u3.5 ast · 72% → 3  
✅ Reed (DET) u0.5 3pm · 69% → 0  
❌ Santos (GS) u1.5 3pm · 68% → 4  
✅ Graves (TOR) u1.5 3pm · 68% → 0  
❌ Murray-Boyles (TOR) u22.5 pra · 67% → 37  
✅ Thompson (DET) u8.5 reb · 67% → 5  
✅ Dybantsa (WSH) u1.5 3pm · 67% → 1  
❌ Thompson (DET) u25.5 pra · 67% → 30  
❌ Shead (TOR) o0.5 3pm · 66% → 0  
✅ Sarr (WSH) o0.5 3pm · 66% → 2  
✅ Santos (GS) u4.5 reb · 66% → 3  
❌ Gafford (DAL) u0.5 3pm · 66% → 1  
❌ Joe (DET) u20.5 pra · 66% → 22  
❌ Murray-Boyles (TOR) u13.5 pts · 65% → 22  
❌ Topic (OKC) u0.5 3pm · 65% → 1  
❌ Murray-Boyles (TOR) u6.5 reb · 65% → 11  
❌ Dybantsa (WSH) u17.5 pts · 65% → 23  
✅ Shead (TOR) u18.5 pra · 65% → 17  
❌ Johnson (DAL) u6.5 reb · 65% → 13  
✅ Battle (TOR) o1.5 3pm · 65% → 3  
❌ Walter (TOR) u4.5 reb · 64% → 5  
❌ Santos (GS) u17.5 pra · 64% → 24  
✅ Gafford (DAL) o19.5 pra · 64% → 32  
✅ Huerter (DET) u3.5 reb · 64% → 3  
❌ Thompson (DET) u5.5 ast · 64% → 13  
✅ Lendeborg (GS) u30.5 pra · 63% → 23  
✅ Joe (DET) u14.5 pts · 63% → 14  
✅ Podziemski (GS) u5.5 reb · 63% → 4  
❌ Dybantsa (WSH) u27.5 pra · 63% → 34  
✅ Aldama (DAL) u5.5 reb · 63% → 3  
❌ Jenkins (DET) u3.5 reb · 63% → 5  
❌ Johnson (DAL) u18.5 pra · 62% → 31  
✅ Barrett (TOR) u34.5 pra · 62% → 17  
✅ George (WSH) o1.5 3pm · 62% → 2  
✅ Marshall (DAL) o0.5 3pm · 62% → 1  
❌ Lendeborg (GS) u4.5 ast · 62% → 6  
❌ Collins (DET) u20.5 pra · 61% → 22  
❌ Martin (DAL) u1.5 3pm · 61% → 4  
❌ Collins (DET) u13.5 pts · 61% → 17  
✅ Mara (OKC) o22.5 pra · 61% → 29  
❌ Quickley (TOR) u30.5 pra · 61% → 49  
❌ Quickley (TOR) u18.5 pts · 61% → 40  
✅ McCain (OKC) o20.5 pra · 61% → 21  
✅ McCain (OKC) o2.5 reb · 60% → 4  
✅ Davis (WSH) u23.5 pts · 60% → 15  
✅ Mara (OKC) o11.5 pts · 60% → 16  
✅ Lendeborg (GS) u18.5 pts · 60% → 13  
❌ Jenkins (DET) u15.5 pts · 60% → 21  
❌ Marshall (DAL) o2.5 ast · 60% → 1  
❌ Jenkins (DET) u23.5 pra · 60% → 32  
✅ Barrett (TOR) u22.5 pts · 60% → 9  
❌ Gilgeous-Alexander (OKC) o1.5 3pm · 60% → 1  
❌ McCain (OKC) o15.5 pts · 60% → 15  
✅ Barrett (TOR) u6.5 reb · 60% → 5  
✅ Davis (WSH) u37.5 pra · 59% → 32  
❌ Jenkins (DET) u2.5 3pm · 59% → 5  
❌ Gilgeous-Alexander (OKC) o5.5 ast · 59% → 4  
✅ Martin (DAL) o2.5 ast · 59% → 4  
❌ Williams (OKC) o16.5 pra · 59% → 16  
✅ Huerter (DET) u3.5 ast · 59% → 2  
❌ George (WSH) u24.5 pra · 58% → 31  
✅ Collins (DET) u5.5 reb · 58% → 5  
❌ Robinson (DET) u18.5 pra · 58% → 29  
❌ Robinson (DET) u13.5 pts · 58% → 22  
❌ George (WSH) u15.5 pts · 58% → 23  
✅ Robinson (DET) u2.5 ast · 58% → 2  
✅ Young (WSH) u2.5 3pm · 57% → 1  
✅ Graves (TOR) u5.5 reb · 57% → 4  
❌ Stirtz (OKC) u2.5 ast · 57% → 3  
❌ Williams (OKC) o4.5 reb · 57% → 2  
✅ Hartenstein (OKC) o24.5 pra · 57% → 33  
✅ Gafford (DAL) o6.5 reb · 57% → 13  
✅ Robinson (DET) o2.5 3pm · 57% → 5  
❌ Mara (OKC) o8.5 reb · 56% → 7  
✅ Barrett (TOR) u4.5 ast · 56% → 3  
❌ Marshall (DAL) o17.5 pra · 56% → 4  
✅ Williams (OKC) o1.5 3pm · 56% → 2  
❌ McCain (OKC) o2.5 3pm · 56% → 2  
❌ Young (WSH) u8.5 ast · 56% → 11  
✅ Reed (DET) o16.5 pra · 55% → 22  
✅ Hartenstein (OKC) o11.5 reb · 55% → 12  
✅ Huerter (DET) u1.5 3pm · 55% → 0  
✅ Walter (TOR) u18.5 pra · 55% → 12  
❌ Santos (GS) u2.5 ast · 55% → 3  
❌ Marshall (DAL) o11.5 pts · 55% → 3  
✅ Quickley (TOR) u7.5 ast · 55% → 6  
✅ Aldama (DAL) u11.5 pts · 55% → 6  
✅ Young (WSH) u17.5 pts · 55% → 12  
✅ Gilgeous-Alexander (OKC) u4.5 reb · 55% → 2  
✅ Lendeborg (GS) u6.5 reb · 55% → 4  
✅ Joe (DET) o2.5 3pm · 54% → 4  
❌ Flagg (DAL) u7.5 reb · 54% → 8  
✅ Flagg (DAL) o1.5 3pm · 54% → 3  
❌ Hartenstein (OKC) o3.5 ast · 54% → 2  
✅ Podziemski (GS) o3.5 ast · 54% → 11  
❌ Collins (DET) u1.5 3pm · 54% → 3  
✅ Shead (TOR) u6.5 ast · 54% → 4  
❌ Joe (DET) u2.5 ast · 53% → 8  
✅ Dybantsa (WSH) o2.5 ast · 53% → 5  
❌ Gilgeous-Alexander (OKC) o41.5 pra · 53% → 37  
❌ Risacher (DAL) u11.5 pts · 53% → 20  
❌ Battle (TOR) o3.5 reb · 53% → 3  
❌ Risacher (DAL) u1.5 3pm · 53% → 2  
❌ Martin (DAL) o3.5 reb · 53% → 1  
❌ Risacher (DAL) u17.5 pra · 53% → 24  
✅ Risacher (DAL) u4.5 reb · 52% → 2  
✅ Flagg (DAL) o28.5 pts · 52% → 29  
✅ Flagg (DAL) u8.5 ast · 52% → 7  
✅ Aldama (DAL) u18.5 pra · 52% → 12  
❌ Podziemski (GS) u2.5 3pm · 52% → 7  
❌ Podziemski (GS) u24.5 pra · 52% → 44  
✅ Joe (DET) u2.5 reb · 52% → 0  
❌ Flagg (DAL) o44.5 pra · 52% → 44  
❌ Quickley (TOR) u2.5 3pm · 52% → 4  
✅ Young (WSH) u27.5 pra · 52% → 27  
❌ George (WSH) u4.5 reb · 52% → 5  
✅ Sarr (WSH) o17.5 pra · 52% → 18  
✅ Aldama (DAL) u1.5 3pm · 52% → 0  
❌ Podziemski (GS) u15.5 pts · 51% → 29  
❌ Jenkins (DET) u4.5 ast · 51% → 6  
❌ Dybantsa (WSH) o6.5 reb · 51% → 6  
❌ Quickley (TOR) o3.5 reb · 51% → 3  
❌ Barrett (TOR) o1.5 3pm · 51% → 1  
❌ Davis (WSH) u10.5 reb · 51% → 16  
✅ Reed (DET) o5.5 reb · 51% → 8  
✅ Davis (WSH) u2.5 ast · 51% → 1  
❌ Gilgeous-Alexander (OKC) o31.5 pts · 51% → 31  
✅ Coulibaly (WSH) o0.5 3pm · 51% → 1  
✅ Lendeborg (GS) u1.5 3pm · 50% → 1  
❌ Sarr (WSH) o5.5 reb · 50% → 5  
❌ George (WSH) o3.5 ast · 50% → 3  

### NBA game lines
_480 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     228 | 59%              |
| spread |     126 | 57%              |
| total  |     126 | 52%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      112 |     0.6841 |     59 |     7.4 | +12.6%    |
| since it started | shadow    |      112 |     0.6856 |     17 |     1.6 | +9.4%     |
| all logged lines | live      |      252 |     0.687  |    141 |     9.6 | +6.8%     |
| all logged lines | shadow    |      252 |     0.6846 |     52 |     8   | +15.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
