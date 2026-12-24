## NBA grading: one page

### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least; old_90 = how it was cut before Dec 22) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   | old_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|:---------|-----------:|
| PTS    |      2764 | 46%           | 81%         | 91%         | 89%      |        5   |
| REB    |      2764 | 48%           | 89%         | 93%         | 96%      |        2   |
| AST    |      2764 | 47%           | 91%         | 94%         | 96%      |        1.5 |
| 3PM    |      2764 | 49%           | 94%         | 96%         | 98%      |        1   |
| PRA    |      2764 | 47%           | 82%         | 91%         | 91%      |        6.4 |

### 📒 NBA paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-23) | 23 | 12–11 | +1.1 | +4.9% |
|   · props | 4 | 2–2 | -0.6 | -14.8% |
|   · game lines | 19 | 10–9 | +1.7 | +9.0% |
| All graded | 759 | 395–364 | -12.3 | -1.6% |
|   · props | 552 | 290–262 | -17.4 | -3.2% |
|   · game lines | 207 | 105–102 | +5.1 | +2.5% |
| ⚠️ EV over +30% (not in totals) | 49 | 25–24 | +9.9 | +20.3% |

### 🧪 Shadow tests
- `nba_star_out`: about even after 205 lines (error 0.683 vs 0.684 live)
- `nba_dvp`: about even after 109 lines (error 0.711 vs 0.710 live)
- `game_market50`: behind live after 142 lines (error 0.683 vs 0.680 live)
- `nba_defense`: ahead of live after 60 lines (error 0.654 vs 0.659 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### Your logged lines (model's side)
_6384 graded · 300 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |    2154 | 50%         | -238.3  |     2153 |
| 🟡 55–60% |    1791 | 53%         | -135.75 |     1789 |
| 🟢 60%+   |    2439 | 59%         | -119.36 |     2345 |

#### Model alone vs. market-adjusted (50/50 mix)
_Market-adjusted = half model, half Underdog's no-vig price, as a fixed yardstick (the line bot now uses the learned mix below). NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   2977 | 53%   | -165.51 | -5.6%     |
| EV > +5%  |   1910 | 54%   |  -62.87 | -3.3%     |
| EV > +10% |   1130 | 52%   |  -62.1  | -5.5%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |   1119 | 55%   |  -16.58 | -1.5%     |
| EV > +5%  |    367 | 56%   |    4.81 | +1.3%     |
| EV > +10% |    129 | 59%   |    7.4  | +5.7%     |

#### How much the % trusts the model vs. Underdog (learned)
_Exponential weights over 6384 graded priced lines, recent lines count more; overall 76% market. Lower log loss = better forecasts._

| stat     |   lines | market   | model   | log loss model / market   |
|:---------|--------:|:---------|:--------|:--------------------------|
| assists  |    1179 | 74%      | 26%     | 0.670 / 0.663             |
| points   |     974 | 78%      | 22%     | 0.699 / 0.688             |
| pra      |    1412 | 80%      | 20%     | 0.702 / 0.685             |
| ra       |      27 | 58%      | 42%     | 0.603 / 0.601             |
| rebounds |    1456 | 59%      | 41%     | 0.684 / 0.682             |
| steals   |      17 | 63%      | 37%     | 0.681 / 0.627             |
| stocks   |       8 | 58%      | 42%     | 0.647 / 0.638             |
| threes   |    1311 | 82%      | 18%     | 0.683 / 0.676             |


**🧪 Shadow `nba_star_out`:** NBA props when a teammate star has no Underdog line: 90% market instead of the learned mix · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      205 |     0.6844 |      3 |    -1.2 | -41.0%    |
| since it started | shadow    |      205 |     0.6834 |      0 |     0   | –         |
| all logged lines | live      |      518 |     0.674  |     11 |     2.2 | +19.9%    |
| all logged lines | shadow    |      518 |     0.6741 |      0 |     0   | –         |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_dvp`:** NBA defense vs. position: guards' assists and centers' points / PRA scaled by what this defense has allowed that position vs. our projections (live: team-wide defense only). Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      109 |     0.7096 |     39 |    -4.8 | -12.3%    |
| since it started | shadow    |      109 |     0.7113 |     41 |    -6.8 | -16.6%    |
| all logged lines | live      |      109 |     0.7096 |     39 |    -4.8 | -12.3%    |
| all logged lines | shadow    |      109 |     0.7113 |     41 |    -6.8 | -16.6%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Wed Dec 23 results:** model 349–273 · 🟢 139–101 · -27.73 units
✅ DeRozan (DEN) u3.5 reb · 94% → 1  
✅ Simons (PHI) u3.5 reb · 88% → 2  
✅ Caldwell-Pope (PHI) u19.5 pra · 87% → 10  
❌ Kalkbrenner (CHA) u19.5 pra · 87% → 22  
✅ Bona (PHI) u6.5 reb · 82% → 5  
✅ Graves (TOR) u19.5 pra · 82% → 12  
✅ Edey (MEM) u9.5 reb · 80% → 5  
✅ Fears (NO) o9.5 pts · 79% → 24  
✅ Dunn (PHX) u1.5 3pm · 78% → 0  
✅ Hartenstein (OKC) o19.5 pra · 78% → 30  
❌ Nembhard (IND) o9.5 pts · 77% → 4  
❌ Achiuwa (SAC) u21.5 pra · 75% → 26  
✅ Mitchell (CLE) u29.5 pts · 75% → 21  
❌ Porter (CLE) u10.5 pra · 74% → 14  
✅ Achiuwa (SAC) u7.5 reb · 74% → 7  
❌ Porter (CLE) u0.5 3pm · 73% → 2  
✅ Murray-Boyles (TOR) u24.5 pra · 73% → 24  
✅ Porter (CLE) u3.5 reb · 73% → 3  
✅ Thybulle (LAL) u1.5 3pm · 72% → 0  
❌ Walsh (BOS) u3.5 reb · 72% → 6  
❌ Achiuwa (SAC) u12.5 pts · 72% → 18  
✅ Booker (PHX) o1.5 3pm · 72% → 2  
✅ LaRavia (LAL) u1.5 3pm · 72% → 1  
✅ Missi (NO) o9.5 pra · 72% → 12  
✅ Collins (DET) u6.5 reb · 72% → 1  
❌ Porter (ORL) o18.5 pra · 72% → 15  
❌ Garland (LAC) o6.5 ast · 71% → 2  
✅ Graves (TOR) u1.5 3pm · 71% → 0  
❌ Vucevic (ORL) u1.5 3pm · 71% → 3  
❌ Porter (ORL) o3.5 ast · 71% → 3  
✅ Suggs (ORL) u17.5 pts · 71% → 15  
✅ Thompson (DET) u26.5 pra · 71% → 17  
✅ Henderson (POR) u20.5 pra · 71% → 15  
✅ Ejiofor (ATL) o3.5 reb · 70% → 9  
✅ Rollins (MIL) o1.5 3pm · 70% → 2  
✅ Eason (HOU) u21.5 pra · 69% → 20  
✅ George (BOS) u26.5 pra · 69% → 25  
❌ Harden (CLE) u7.5 ast · 69% → 11  
❌ Santos (GS) o0.5 3pm · 69% → 0  
✅ Henderson (POR) u14.5 pts · 69% → 7  
❌ Cissoko (POR) u1.5 3pm · 69% → 3  
✅ Sensabaugh (UTAH) o1.5 3pm · 69% → 2  
✅ Murray-Boyles (TOR) u14.5 pts · 69% → 14  
✅ Henderson (POR) u2.5 3pm · 69% → 1  
✅ Murray (PHX) u19.5 pts · 69% → 3  
✅ Lopez (LAC) o10.5 pts · 68% → 18  
✅ Harper (SA) u1.5 3pm · 68% → 1  
✅ Bryant (SA) u4.5 reb · 68% → 1  
❌ Nesmith (IND) u24.5 pra · 68% → 29  
❌ Acuff (SAC) u35.5 pra · 67% → 42  
✅ LaVine (SAC) u3.5 reb · 67% → 2  
✅ Fears (NO) o19.5 pra · 67% → 35  
❌ Towns (NY) o3.5 ast · 67% → 3  
✅ Tatum (BOS) u27.5 pts · 67% → 26  
✅ Nesmith (IND) o1.5 3pm · 67% → 3  
✅ Holiday (POR) u24.5 pra · 67% → 22  
❌ Hachimura (DEN) u5.5 reb · 67% → 6  
❌ Grimes (LAL) o14.5 pra · 67% → 10  
❌ Coward (MEM) u19.5 pts · 67% → 24  
✅ Tatum (BOS) u41.5 pra · 67% → 36  
❌ Avdija (POR) u37.5 pra · 67% → 48  
✅ Clingan (POR) u2.5 ast · 67% → 1  
❌ Camara (POR) u14.5 pts · 67% → 25  
❌ Suggs (ORL) u2.5 3pm · 67% → 3  
✅ Queen (NO) o14.5 pra · 66% → 16  
✅ Watson (CLE) u1.5 3pm · 66% → 1  
❌ Spencer (MEM) u26.5 pra · 66% → 34  
✅ Booker (PHX) o24.5 pts · 66% → 26  
❌ Shead (TOR) u17.5 pra · 66% → 20  
❌ Huerter (DET) u3.5 reb · 66% → 5  
✅ Schroder (CHA) o2.5 ast · 66% → 4  
✅ Braun (DEN) u1.5 3pm · 66% → 1  
❌ Bridges (PHX) o14.5 pts · 66% → 8  
✅ Harper (SA) u5.5 ast · 66% → 2  
❌ George (UTAH) o17.5 pts · 66% → 17  
❌ Avdija (POR) u23.5 pts · 66% → 27  
❌ Murray (DEN) u6.5 ast · 66% → 7  
❌ Garland (LAC) o29.5 pra · 66% → 4  
❌ Acuff (SAC) u24.5 pts · 66% → 28  
❌ Claxton (CHI) u6.5 reb · 66% → 9  
❌ White (BOS) u22.5 pra · 66% → 30  
✅ Brunson (NY) o5.5 ast · 66% → 7  
✅ Mitchell (CLE) u35.5 pra · 66% → 29  
✅ Holiday (POR) u5.5 ast · 65% → 5  
❌ Okoro (CHI) u1.5 3pm · 65% → 2  
❌ Jokic (DEN) u1.5 3pm · 65% → 2  
✅ Dybantsa (WSH) u1.5 3pm · 65% → 1  
✅ Sanders (LAC) u2.5 ast · 65% → 0  
✅ Carter (ORL) u24.5 pra · 65% → 15  
❌ Bey (NO) u14.5 pts · 65% → 16  
❌ Gobert (MIN) u11.5 reb · 65% → 18  
✅ George (WSH) o1.5 3pm · 65% → 3  
✅ White (BOS) u2.5 3pm · 65% → 1  
❌ Williams (LAL) u1.5 3pm · 65% → 2  
✅ Antetokounmpo (MIA) u12.5 reb · 65% → 9  
❌ Queta (BOS) u18.5 pra · 65% → 35  
❌ Podziemski (GS) o3.5 ast · 65% → 1  
❌ George (BOS) u17.5 pts · 65% → 21  
✅ Holiday (POR) u4.5 reb · 65% → 2  
❌ Allen (CLE) u8.5 reb · 65% → 11  
✅ Tatum (BOS) u6.5 ast · 65% → 4  
✅ Collins (DET) u14.5 pts · 65% → 11  
✅ Murray-Boyles (TOR) u6.5 reb · 65% → 6  
✅ Kuzma (MIL) o20.5 pra · 65% → 33  
❌ Gobert (MIN) u24.5 pra · 65% → 44  
✅ Lopez (LAC) o4.5 reb · 65% → 7  
✅ Strus (LAC) o16.5 pra · 64% → 34  
✅ Merrill (CLE) u15.5 pra · 64% → 12  
❌ Mobley (CLE) u8.5 reb · 64% → 10  
✅ Mitchell (CLE) u4.5 reb · 64% → 2  
✅ Sabonis (SAC) u30.5 pra · 64% → 23  
❌ Garland (LAC) o19.5 pts · 64% → 2  
❌ Claxton (CHI) u19.5 pra · 64% → 21  
❌ Avdija (POR) u7.5 reb · 64% → 12  
❌ Jenkins (DET) u3.5 reb · 64% → 4  
❌ Harden (CLE) u30.5 pra · 64% → 39  
✅ Dybantsa (WSH) u28.5 pra · 64% → 27  
✅ Goodwin (PHX) u2.5 3pm · 64% → 2  
✅ Thompson (HOU) u7.5 reb · 64% → 4  
❌ Eason (HOU) u6.5 reb · 64% → 7  
✅ Bailey (UTAH) o1.5 3pm · 64% → 2  
❌ Suggs (ORL) u5.5 reb · 64% → 7  
✅ Coward (MEM) u29.5 pra · 64% → 29  
❌ Allen (CLE) u23.5 pra · 64% → 32  
✅ Bridges (NY) o1.5 3pm · 64% → 7  
✅ Cissoko (POR) u3.5 reb · 64% → 1  
✅ Johnson (DAL) u2.5 ast · 64% → 2  
✅ Antetokounmpo (MIA) u46.5 pra · 64% → 40  
✅ Murray (PHX) u29.5 pra · 64% → 8  
❌ Nurkic (UTAH) o20.5 pra · 64% → 14  
✅ Stewart (MEM) u9.5 pts · 64% → 9  
❌ Camara (POR) u20.5 pra · 64% → 34  
❌ Sarr (WSH) u1.5 3pm · 64% → 3  
✅ Lendeborg (GS) o3.5 ast · 64% → 8  
✅ Pritchard (BOS) u14.5 pts · 64% → 11  
❌ Holiday (POR) u14.5 pts · 64% → 15  
✅ Okongwu (ATL) o1.5 3pm · 64% → 3  
❌ Kalkbrenner (CHA) u6.5 reb · 63% → 9  
❌ Antetokounmpo (MIA) u0.5 3pm · 63% → 2  
❌ Dybantsa (WSH) u3.5 ast · 63% → 4  
✅ Sabonis (SAC) u14.5 pts · 63% → 14  
✅ Wembanyama (SA) u2.5 3pm · 63% → 1  
❌ Allen (CHA) o2.5 ast · 63% → 1  
❌ Porter (ORL) o3.5 reb · 63% → 2  
✅ George (BOS) u3.5 ast · 63% → 1  
✅ Jenkins (DET) u2.5 3pm · 63% → 2  
✅ Pritchard (BOS) u2.5 3pm · 63% → 1  
❌ Murray (DEN) u4.5 reb · 63% → 7  
✅ Jenkins (DET) u24.5 pra · 63% → 18  
❌ Wade (PHI) u1.5 3pm · 63% → 2  
✅ Sarr (WSH) u6.5 reb · 63% → 4  
✅ Ejiofor (ATL) o0.5 3pm · 63% → 2  
❌ Gordon (LAC) u1.5 3pm · 63% → 2  
❌ Johnson (DEN) u2.5 ast · 63% → 4  
❌ Vucevic (ORL) u7.5 reb · 63% → 8  
✅ Adebayo (MIA) u1.5 3pm · 63% → 0  
❌ Avdija (POR) u6.5 ast · 63% → 9  
✅ Mobley (CLE) u28.5 pra · 63% → 28  
❌ Spencer (MEM) u15.5 pts · 63% → 21  
✅ Coward (MEM) u7.5 reb · 63% → 3  
✅ Doncic (LAL) u49.5 pra · 63% → 34  
❌ Dybantsa (WSH) u17.5 pts · 63% → 18  
✅ Shead (TOR) o0.5 3pm · 63% → 1  
❌ Stewart (MEM) u4.5 reb · 63% → 5  
❌ Huerter (DET) u17.5 pra · 62% → 24  
❌ Bridges (NY) u17.5 pts · 62% → 27  
❌ Thompson (DET) u7.5 reb · 62% → 8  
✅ Mobley (CLE) u1.5 3pm · 62% → 0  
❌ LaVine (SAC) u23.5 pra · 62% → 30  
❌ Merrill (CLE) u2.5 ast · 62% → 3  
✅ Sabonis (SAC) u11.5 reb · 62% → 7  
❌ Queen (NO) u2.5 ast · 62% → 3  
❌ Sengun (HOU) u39.5 pra · 62% → 45  
✅ Brown (BKN) u17.5 pts · 62% → 12  
❌ Huerter (DET) u1.5 3pm · 62% → 2  
❌ Reid (CHA) u2.5 3pm · 62% → 6  
✅ Booker (PHX) u44.5 pra · 62% → 29  
❌ Acuff (SAC) u7.5 ast · 62% → 11  
❌ Johnson (DAL) u19.5 pra · 62% → 21  
✅ Acuff (SAC) u3.5 reb · 62% → 3  
✅ Reaves (LAL) u4.5 reb · 62% → 3  
✅ Powell (CHI) u22.5 pts · 62% → 12  
❌ Walter (TOR) o1.5 3pm · 62% → 1  
✅ George (BOS) u4.5 reb · 62% → 3  
❌ Kispert (ATL) u2.5 3pm · 62% → 4  
✅ Reid (CHA) o24.5 pra · 62% → 36  
❌ Murray (DEN) u24.5 pts · 62% → 39  
✅ Simons (PHI) u2.5 3pm · 62% → 2  
✅ Doncic (LAL) u34.5 pts · 61% → 24  
✅ Adebayo (MIA) o2.5 ast · 61% → 7  
❌ White (BOS) u3.5 reb · 61% → 9  
✅ Coward (MEM) u3.5 ast · 61% → 2  
✅ Kuzma (MIL) o2.5 ast · 61% → 4  
❌ Spencer (MEM) u2.5 3pm · 61% → 4  
✅ Strus (LAC) o4.5 reb · 61% → 12  
✅ Brown (BKN) u24.5 pra · 61% → 18  
✅ Sabonis (SAC) u4.5 ast · 61% → 2  
✅ Castle (SA) u5.5 reb · 61% → 1  
✅ Dosunmu (MIN) u27.5 pra · 61% → 22  
✅ Mykhailiuk (UTAH) o1.5 3pm · 61% → 2  
✅ Braun (DEN) u4.5 reb · 61% → 2  
✅ Okongwu (ATL) o25.5 pra · 61% → 28  
✅ Bailey (UTAH) o20.5 pra · 61% → 26  
✅ George (UTAH) o28.5 pra · 61% → 40  
✅ Mobley (CLE) u16.5 pts · 61% → 14  
✅ Bailey (UTAH) o13.5 pts · 61% → 22  
✅ Quickley (TOR) u29.5 pra · 61% → 20  
✅ Strus (LAC) o2.5 ast · 61% → 4  
✅ Thompson (HOU) u28.5 pra · 61% → 27  
✅ Harden (CLE) u4.5 reb · 61% → 2  
❌ Gilgeous-Alexander (OKC) o5.5 ast · 61% → 4  
❌ Mitchell (MIA) u8.5 ast · 61% → 9  
❌ Joe (DET) u19.5 pra · 61% → 20  
✅ Okongwu (ATL) o14.5 pts · 61% → 21  
✅ Spencer (MEM) u3.5 reb · 61% → 2  
❌ Graves (TOR) u5.5 reb · 61% → 8  
✅ Castle (SA) o1.5 3pm · 61% → 3  
✅ Merrill (CLE) u2.5 3pm · 61% → 2  
❌ Dosunmu (MIN) o1.5 3pm · 61% → 0  
✅ Santos (GS) u4.5 reb · 61% → 1  
✅ Podziemski (GS) o14.5 pts · 61% → 24  
✅ Buzelis (CHI) u5.5 reb · 60% → 4  
❌ Murray (DEN) u34.5 pra · 60% → 53  
✅ Gilgeous-Alexander (OKC) o1.5 3pm · 60% → 3  
✅ Powell (CHI) u27.5 pra · 60% → 16  
❌ Sengun (HOU) u9.5 reb · 60% → 11  
❌ Miller (CHA) u19.5 pts · 60% → 35  
✅ Adebayo (MIA) u9.5 reb · 60% → 6  
❌ Fears (NO) u1.5 3pm · 60% → 2  
❌ Thompson (HOU) u17.5 pts · 60% → 20  
✅ Reaves (LAL) u33.5 pra · 60% → 25  
✅ Green (NO) u24.5 pra · 60% → 20  
✅ Curry (GS) o3.5 3pm · 60% → 5  
❌ Mobley (CLE) u3.5 ast · 60% → 4  
✅ Gafford (DAL) o11.5 pts · 60% → 12  
❌ Claxton (CHI) u2.5 ast · 60% → 3  
✅ VanVleet (HOU) u5.5 ast · 60% → 2  
✅ Black (ORL) u4.5 ast · 60% → 3  
❌ Vassell (SA) o1.5 3pm · 60% → 1  
❌ Murray-Boyles (TOR) u2.5 ast · 60% → 4  
❌ Coward (MEM) u2.5 3pm · 60% → 5  
❌ Flagg (DAL) u8.5 ast · 60% → 15  
❌ Antetokounmpo (MIA) u27.5 pts · 60% → 28  
❌ Sengun (HOU) u22.5 pts · 60% → 27  
❌ Suggs (ORL) u5.5 ast · 60% → 9  
✅ Ball (MIN) u22.5 pts · 60% → 11  
✅ Dosunmu (MIN) u4.5 reb · 60% → 2  
✅ Hachimura (DEN) u19.5 pra · 60% → 18  
✅ Merrill (CLE) u2.5 reb · 60% → 1  
✅ Reaves (LAL) u2.5 3pm · 59% → 1  
❌ Nembhard (IND) o1.5 3pm · 59% → 0  
✅ Clingan (POR) u23.5 pra · 59% → 16  
❌ Wembanyama (SA) o2.5 ast · 59% → 0  
❌ LaVine (SAC) u17.5 pts · 59% → 25  
❌ Okongwu (ATL) o7.5 reb · 59% → 5  
✅ VanVleet (HOU) u21.5 pra · 59% → 7  
✅ Ball (MIN) u34.5 pra · 59% → 24  
✅ Reaves (LAL) u23.5 pts · 59% → 18  
✅ Pritchard (BOS) u20.5 pra · 59% → 17  
✅ LaRavia (LAL) u14.5 pra · 59% → 7  
❌ Eason (HOU) u1.5 3pm · 59% → 3  
❌ Okongwu (ATL) o2.5 ast · 59% → 2  
✅ Clingan (POR) u10.5 reb · 59% → 6  
✅ Jokic (DEN) u43.5 pra · 59% → 30  
✅ Jenkins (DET) u15.5 pts · 59% → 10  
❌ Hunter (SAC) o1.5 3pm · 59% → 1  
❌ Queta (BOS) u6.5 reb · 59% → 16  
❌ Harden (CLE) u18.5 pts · 59% → 26  
❌ Scheierman (BOS) u1.5 3pm · 59% → 2  
✅ Maxey (PHI) u2.5 3pm · 59% → 0  
❌ Harper (SA) u28.5 pra · 59% → 31  
✅ Buzelis (CHI) u2.5 3pm · 59% → 2  
✅ Johnson (DAL) u6.5 reb · 59% → 5  
✅ Gordon (LAC) o2.5 ast · 59% → 5  
❌ Powell (CHI) u2.5 ast · 59% → 4  
❌ White (BOS) u4.5 ast · 59% → 6  
✅ Boozer (MEM) u1.5 3pm · 59% → 0  
❌ Martin (DAL) u1.5 3pm · 59% → 4  
✅ Thompson (MIA) u18.5 pra · 59% → 18  
✅ Lopez (LAC) o19.5 pra · 59% → 28  
❌ Bridges (NY) o3.5 reb · 59% → 1  
✅ Holiday (POR) u2.5 3pm · 59% → 2  
❌ Porter (NO) o2.5 3pm · 59% → 1  
✅ Podziemski (GS) u5.5 reb · 59% → 5  
✅ Ware (MIL) o14.5 pts · 59% → 19  
❌ Daniels (ATL) o25.5 pra · 59% → 14  
✅ DeRozan (DEN) u10.5 pra · 59% → 2  
❌ Spencer (MEM) u6.5 ast · 58% → 11  
✅ Kispert (ATL) o17.5 pra · 58% → 21  
✅ Bridges (PHX) u2.5 3pm · 58% → 0  
✅ Jokic (DEN) u23.5 pts · 58% → 14  
❌ Black (ORL) u1.5 3pm · 58% → 3  
✅ Brown (PHI) o3.5 ast · 58% → 6  
❌ Vassell (SA) o17.5 pra · 58% → 10  
❌ Murphy (BKN) o22.5 pra · 58% → 21  
✅ Braun (DEN) u2.5 ast · 58% → 2  
✅ Thompson (DET) u5.5 ast · 58% → 2  
✅ Quickley (TOR) u18.5 pts · 58% → 12  
❌ Harper (SA) u18.5 pts · 58% → 21  
❌ Bane (ORL) u3.5 ast · 58% → 4  
❌ Ball (MIN) u7.5 ast · 58% → 8  
✅ White (CHA) u4.5 ast · 58% → 3  
❌ LaVine (SAC) u2.5 ast · 58% → 3  
✅ Johnson (DEN) o2.5 reb · 58% → 5  
✅ Lopez (LAC) o1.5 3pm · 58% → 5  
✅ Larsson (MIA) u3.5 reb · 58% → 0  
✅ Siakam (IND) o19.5 pts · 58% → 20  
❌ Champagnie (SA) u5.5 reb · 58% → 7  
✅ Ingram (LAC) o3.5 ast · 58% → 6  
✅ Dosunmu (MIN) u18.5 pts · 58% → 14  
❌ Flemings (ATL) o0.5 3pm · 58% → 0  
❌ Towns (NY) o1.5 3pm · 58% → 0  
✅ Caldwell-Pope (PHI) u1.5 3pm · 58% → 1  
❌ Kuzma (MIL) o1.5 3pm · 58% → 1  
✅ Rollins (MIL) o15.5 pts · 58% → 21  
✅ LaRavia (LAL) u4.5 reb · 58% → 3  
✅ Doncic (LAL) u4.5 3pm · 58% → 4  
✅ Mitchell (MIA) u24.5 pra · 58% → 23  
✅ Rollins (MIL) o25.5 pra · 58% → 30  
✅ Ware (MIL) o9.5 reb · 58% → 19  
✅ Podziemski (GS) o24.5 pra · 58% → 30  
❌ Ball (MIN) o3.5 3pm · 57% → 1  
✅ Johnson (DEN) u11.5 pts · 57% → 11  
❌ Bey (NO) u19.5 pra · 57% → 24  
❌ LaVine (SAC) u2.5 3pm · 57% → 3  
❌ Flemings (ATL) o3.5 reb · 57% → 2  
✅ Sarr (WSH) u19.5 pra · 57% → 15  
❌ Gordon (LAC) o5.5 reb · 57% → 4  
✅ Boozer (MEM) o3.5 ast · 57% → 6  
❌ Anunoby (NY) u2.5 ast · 57% → 3  
✅ White (CHA) u27.5 pra · 57% → 12  
✅ Mitchell (MIA) u13.5 pts · 57% → 12  
✅ Dort (ATL) o1.5 3pm · 57% → 4  
❌ Joe (DET) u13.5 pts · 57% → 17  
❌ Hart (NY) o1.5 3pm · 57% → 1  
✅ Fears (NO) o3.5 reb · 57% → 5  
✅ Reaves (LAL) u5.5 ast · 57% → 4  
✅ Antetokounmpo (MIA) u5.5 ast · 57% → 3  
✅ Thompson (MIA) u3.5 3pm · 57% → 3  
❌ Garland (LAC) o2.5 3pm · 57% → 0  
❌ Kuminga (MIN) u15.5 pts · 57% → 23  
❌ Siakam (IND) o1.5 3pm · 57% → 1  
✅ Silva (ORL) o3.5 reb · 57% → 6  
✅ Green (NO) u3.5 ast · 57% → 1  
✅ Robinson (DET) u18.5 pra · 57% → 14  
✅ Vassell (SA) o2.5 ast · 57% → 3  
✅ Hachimura (DEN) o1.5 3pm · 57% → 2  
❌ Robinson (DET) u2.5 ast · 57% → 5  
❌ Murphy (BKN) o2.5 ast · 57% → 1  
✅ Markkanen (UTAH) o18.5 pts · 57% → 30  
✅ Green (NO) o1.5 3pm · 57% → 2  
✅ Collins (DET) u19.5 pra · 56% → 14  
✅ Wembanyama (SA) u30.5 pts · 56% → 25  
✅ White (CHA) u19.5 pts · 56% → 7  
❌ Collins (DET) u1.5 3pm · 56% → 2  
✅ Giddey (CHI) u12.5 pts · 56% → 5  
❌ George (WSH) u24.5 pra · 56% → 33  
❌ Porter (CLE) u2.5 ast · 56% → 3  
✅ Miller (CHA) o2.5 ast · 56% → 3  
✅ Jokic (DEN) u10.5 reb · 56% → 6  
✅ Robinson (DET) u13.5 pts · 56% → 8  
❌ Sharpe (BKN) o20.5 pra · 56% → 16  
✅ Giddey (CHI) u1.5 3pm · 56% → 1  
✅ Wiggins (MIA) u2.5 reb · 56% → 1  
✅ Scheierman (BOS) u12.5 pra · 56% → 11  
❌ Murphy (BKN) o15.5 pts · 56% → 13  
✅ Kessler (LAL) u11.5 reb · 56% → 4  
✅ Wade (PHI) o11.5 pra · 56% → 13  
❌ Durant (HOU) o3.5 ast · 56% → 3  
❌ Camara (POR) u4.5 reb · 56% → 7  
❌ Anderson (CHA) u2.5 ast · 56% → 6  
✅ Gafford (DAL) o21.5 pra · 56% → 24  
✅ Adebayo (MIA) u20.5 pts · 56% → 4  
❌ Curry (GS) u34.5 pra · 56% → 45  
✅ Gordon (LAC) o21.5 pra · 56% → 28  
✅ Hartenstein (OKC) o3.5 ast · 56% → 6  
✅ McDaniels (MIN) u26.5 pra · 56% → 17  
❌ Allen (CHA) o2.5 3pm · 56% → 0  
❌ Martin (DAL) u15.5 pra · 56% → 32  
✅ Markkanen (UTAH) o2.5 3pm · 56% → 7  
✅ Bey (NO) o1.5 3pm · 56% → 2  
✅ Randle (BKN) u1.5 3pm · 56% → 0  
✅ Kessler (LAL) u25.5 pra · 56% → 9  
✅ Barrett (TOR) u20.5 pts · 56% → 19  
❌ Nurkic (UTAH) o8.5 reb · 56% → 2  
❌ Nurkic (UTAH) u5.5 ast · 56% → 6  
✅ Edgecombe (PHI) u15.5 pts · 56% → 7  
❌ Young (WSH) u17.5 pts · 56% → 19  
❌ Wolf (BKN) o15.5 pra · 56% → 11  
❌ Bailey (UTAH) o4.5 reb · 56% → 3  
❌ Sanders (LAC) u1.5 3pm · 55% → 4  
❌ Martin (DAL) o2.5 ast · 55% → 0  
✅ Adebayo (MIA) u32.5 pra · 55% → 17  
✅ Hunter (SAC) u4.5 reb · 55% → 3  
✅ Larsson (MIA) o2.5 ast · 55% → 4  
✅ Kuzma (MIL) o4.5 reb · 55% → 6  
✅ Brunson (NY) o35.5 pra · 55% → 38  
✅ Young (WSH) u2.5 3pm · 55% → 2  
❌ Durant (HOU) u22.5 pts · 55% → 26  
❌ Anunoby (NY) o2.5 3pm · 55% → 2  
❌ Kuminga (MIN) u23.5 pra · 55% → 33  
❌ Durant (HOU) u31.5 pra · 55% → 35  
❌ Grimes (LAL) o2.5 ast · 55% → 2  
❌ Miller (CHA) u26.5 pra · 55% → 41  
✅ Hart (NY) o22.5 pra · 55% → 27  
✅ Wembanyama (SA) u45.5 pra · 55% → 41  
❌ Randle (BKN) u30.5 pra · 55% → 38  
✅ Doncic (LAL) u6.5 reb · 55% → 2  
❌ George (WSH) u15.5 pts · 55% → 26  
✅ Durant (HOU) o1.5 3pm · 55% → 3  
✅ Maxey (PHI) u35.5 pra · 55% → 25  
❌ Suggs (ORL) u24.5 pra · 55% → 31  
✅ Gilgeous-Alexander (OKC) u34.5 pts · 55% → 20  
❌ Siakam (IND) u5.5 reb · 55% → 8  
❌ Sensabaugh (UTAH) o3.5 reb · 55% → 2  
❌ Garland (LAC) o2.5 reb · 55% → 0  
✅ McDaniels (MIN) u1.5 3pm · 55% → 0  
✅ Carter (ORL) o0.5 3pm · 55% → 1  
❌ Daniels (ATL) o8.5 reb · 55% → 6  
❌ Curry (GS) u25.5 pts · 55% → 32  
✅ McDaniels (MIN) u3.5 ast · 55% → 2  
❌ Vassell (SA) o11.5 pts · 55% → 5  
❌ Ingram (LAC) o28.5 pra · 55% → 20  
❌ Okoro (CHI) o2.5 reb · 55% → 1  
❌ Randle (BKN) u6.5 reb · 55% → 14  
❌ Sanders (LAC) u13.5 pra · 55% → 20  
✅ Hachimura (DEN) u12.5 pts · 55% → 12  
❌ Allen (CHA) o20.5 pra · 55% → 2  
✅ Braun (DEN) u17.5 pra · 55% → 13  
✅ Brown (BKN) o3.5 ast · 55% → 5  
✅ Markkanen (UTAH) u6.5 reb · 55% → 5  
✅ Porter (NO) u19.5 pts · 55% → 11  
❌ Reid (CHA) u16.5 pts · 54% → 23  
✅ Quickley (TOR) u2.5 3pm · 54% → 2  
✅ Hunter (SAC) u21.5 pra · 54% → 9  
❌ Johnson (DEN) u16.5 pra · 54% → 20  
✅ Flagg (DAL) o6.5 reb · 54% → 7  
❌ Risacher (DAL) u4.5 reb · 54% → 7  
✅ Lendeborg (GS) u29.5 pra · 54% → 27  
❌ Hartenstein (OKC) o11.5 reb · 54% → 11  
❌ Brown (PHI) o22.5 pts · 54% → 20  
✅ Black (ORL) u4.5 reb · 54% → 3  
❌ Brown (PHI) o32.5 pra · 54% → 31  
❌ Harden (CLE) u2.5 3pm · 54% → 5  
❌ Maxey (PHI) u3.5 reb · 54% → 6  
❌ Hart (NY) u5.5 ast · 54% → 9  
✅ Young (WSH) u28.5 pra · 54% → 28  
✅ Kessler (LAL) u11.5 pts · 54% → 5  
✅ Risacher (DAL) u1.5 3pm · 54% → 0  
❌ Curry (GS) u3.5 reb · 54% → 10  
✅ Kispert (ATL) o3.5 reb · 54% → 5  
✅ Maxey (PHI) u25.5 pts · 54% → 17  
✅ McDaniels (MIN) u16.5 pts · 54% → 9  
❌ Edgecombe (PHI) o4.5 ast · 54% → 3  
✅ Markkanen (UTAH) o27.5 pra · 54% → 36  
✅ VanVleet (HOU) u12.5 pts · 54% → 2  
✅ Murray (PHX) u1.5 3pm · 54% → 1  
❌ Bane (ORL) u3.5 3pm · 54% → 4  
❌ Avdija (POR) o1.5 3pm · 54% → 1  
✅ Brown (PHI) o1.5 3pm · 54% → 2  
❌ Boozer (MEM) o6.5 reb · 54% → 5  
❌ Acuff (SAC) u2.5 3pm · 54% → 6  
✅ Ware (MIL) u1.5 3pm · 54% → 1  
❌ Carter (ORL) o7.5 reb · 54% → 3  
❌ George (BOS) u2.5 3pm · 54% → 3  
✅ Larsson (MIA) u17.5 pra · 54% → 15  
✅ Mitchell (CLE) u2.5 3pm · 54% → 2  
❌ Brown (BKN) o2.5 3pm · 54% → 2  
✅ Simons (PHI) o13.5 pra · 54% → 16  
❌ Boozer (MEM) o23.5 pra · 53% → 20  
✅ Randle (BKN) u19.5 pts · 53% → 19  
❌ Sengun (HOU) u6.5 ast · 53% → 7  
✅ Tatum (BOS) u7.5 reb · 53% → 6  
❌ Vassell (SA) o3.5 reb · 53% → 2  
✅ Towns (NY) u23.5 pts · 53% → 22  
✅ Castle (SA) u7.5 ast · 53% → 7  
❌ Doncic (LAL) u7.5 ast · 53% → 8  
✅ Champagnie (SA) u2.5 3pm · 53% → 2  
❌ Wembanyama (SA) u11.5 reb · 53% → 16  
❌ Anunoby (NY) o5.5 reb · 53% → 4  
✅ Barrett (TOR) u29.5 pra · 53% → 25  
❌ Barrett (TOR) u1.5 3pm · 53% → 2  
❌ Kuminga (MIN) u5.5 reb · 53% → 8  
✅ Camara (POR) o2.5 3pm · 53% → 6  
✅ Dosunmu (MIN) o3.5 ast · 53% → 6  
✅ Bridges (NY) o3.5 ast · 53% → 4  
❌ Edgecombe (PHI) o1.5 3pm · 53% → 1  
✅ Allen (CHA) u3.5 reb · 53% → 1  
✅ Kuminga (MIN) u2.5 ast · 53% → 2  
✅ Flemings (ATL) u12.5 pts · 53% → 11  
❌ Alexander-Walker (ATL) o3.5 reb · 53% → 2  
✅ Lendeborg (GS) u17.5 pts · 53% → 9  
✅ Reid (CHA) o8.5 reb · 53% → 9  
✅ Buzelis (CHI) u15.5 pts · 53% → 12  
❌ Reid (CHA) u2.5 ast · 53% → 4  
❌ Henderson (POR) u2.5 ast · 53% → 4  
❌ Kuminga (MIN) u1.5 3pm · 53% → 2  
✅ George (UTAH) o6.5 ast · 53% → 17  
❌ Watson (CLE) u3.5 reb · 53% → 5  
✅ Flagg (DAL) o1.5 3pm · 53% → 2  
❌ Walter (TOR) o10.5 pts · 53% → 5  
❌ Sanders (LAC) u2.5 reb · 53% → 4  
✅ Conwell (MIA) o1.5 3pm · 53% → 2  
✅ Hunter (SAC) u14.5 pts · 53% → 5  
✅ George (WSH) o3.5 ast · 53% → 5  
✅ Gafford (DAL) u7.5 reb · 53% → 7  
❌ Barrett (TOR) o3.5 ast · 53% → 3  
✅ Giddey (CHI) u27.5 pra · 53% → 19  
✅ Castle (SA) u30.5 pra · 53% → 22  
✅ Powell (CHI) u2.5 3pm · 53% → 2  
✅ Silva (ORL) u13.5 pts · 53% → 10  
✅ Scheierman (BOS) o3.5 reb · 53% → 4  
✅ Walter (TOR) u3.5 reb · 53% → 0  
✅ Dort (ATL) o3.5 reb · 53% → 9  
✅ Silva (ORL) o18.5 pra · 53% → 19  
✅ Buzelis (CHI) u22.5 pra · 53% → 18  
❌ Joe (DET) o2.5 ast · 53% → 2  
❌ Thompson (MIA) u13.5 pts · 53% → 14  
❌ Grimes (LAL) o1.5 3pm · 53% → 0  
❌ Bane (ORL) u26.5 pra · 53% → 35  
❌ Ball (MIN) u4.5 reb · 53% → 5  
✅ Murphy (BKN) o2.5 3pm · 52% → 3  
✅ George (WSH) u4.5 reb · 52% → 2  
✅ Alexander-Walker (ATL) u3.5 3pm · 52% → 1  
✅ Randle (BKN) o3.5 ast · 52% → 5  
✅ Siakam (IND) u3.5 ast · 52% → 1  
✅ Queen (NO) u9.5 pts · 52% → 7  
❌ Anunoby (NY) o26.5 pra · 52% → 19  
❌ Murray (DEN) u2.5 3pm · 52% → 8  
✅ Boozer (MEM) u13.5 pts · 52% → 9  
❌ Santos (GS) o2.5 ast · 52% → 2  
✅ Barrett (TOR) u5.5 reb · 52% → 3  
❌ Nesmith (IND) u14.5 pts · 52% → 24  
✅ Sharpe (BKN) u8.5 reb · 52% → 7  
✅ Wolf (BKN) u5.5 reb · 52% → 4  
❌ Pritchard (BOS) o3.5 ast · 52% → 2  
❌ Gilgeous-Alexander (OKC) o42.5 pra · 52% → 28  
❌ Black (ORL) u21.5 pra · 52% → 25  
❌ Towns (NY) o40.5 pra · 52% → 40  
✅ Flemings (ATL) u23.5 pra · 52% → 18  
❌ Miller (CHA) o4.5 reb · 52% → 3  
❌ Flagg (DAL) u44.5 pra · 52% → 61  
❌ Brown (PHI) o5.5 reb · 52% → 5  
❌ Tatum (BOS) o2.5 3pm · 52% → 2  
✅ Brunson (NY) o26.5 pts · 52% → 29  
❌ Risacher (DAL) u17.5 pra · 52% → 21  
✅ Bridges (NY) o22.5 pra · 52% → 32  
❌ Hauser (BOS) o1.5 3pm · 52% → 0  
✅ White (CHA) u2.5 3pm · 52% → 0  
❌ Mitchell (CLE) u4.5 ast · 52% → 6  
✅ Sengun (HOU) o0.5 3pm · 52% → 1  
✅ Green (NO) o14.5 pts · 52% → 19  
✅ Hayes (UTAH) o5.5 reb · 52% → 6  
✅ Lendeborg (GS) u1.5 3pm · 52% → 1  
❌ Daniels (ATL) o6.5 ast · 52% → 6  
❌ Brunson (NY) o2.5 3pm · 52% → 2  
✅ Porter (NO) u27.5 pra · 52% → 21  
✅ Bane (ORL) o18.5 pts · 52% → 28  
❌ Harper (SA) u4.5 reb · 52% → 8  
✅ Bey (NO) o3.5 reb · 52% → 6  
❌ Ingram (LAC) o19.5 pts · 52% → 11  
❌ Alexander-Walker (ATL) o30.5 pra · 52% → 26  
❌ Rollins (MIL) u4.5 reb · 52% → 5  
❌ Curry (GS) o4.5 ast · 52% → 3  
✅ Young (WSH) u8.5 ast · 52% → 6  
✅ Alexander-Walker (ATL) u23.5 pts · 52% → 19  
❌ Jenkins (DET) o4.5 ast · 52% → 4  
✅ Edgecombe (PHI) u25.5 pra · 51% → 11  
❌ Strus (LAC) u2.5 3pm · 51% → 4  
✅ Champagnie (SA) o17.5 pra · 51% → 20  
❌ Robinson (DET) o2.5 3pm · 51% → 2  
❌ Santos (GS) o16.5 pra · 51% → 5  
❌ Martin (DAL) u3.5 reb · 51% → 6  
✅ Mitchell (MIA) u2.5 reb · 51% → 2  
✅ Ingram (LAC) u5.5 reb · 51% → 3  
❌ Miller (CHA) u2.5 3pm · 51% → 4  
✅ Dybantsa (WSH) u6.5 reb · 51% → 5  
❌ Flemings (ATL) o6.5 ast · 51% → 5  
❌ Murphy (BKN) u4.5 reb · 51% → 7  
✅ VanVleet (HOU) u2.5 3pm · 51% → 0  
❌ Ingram (LAC) o1.5 3pm · 51% → 1  
✅ Giddey (CHI) o6.5 reb · 51% → 7  
✅ McDaniels (MIN) o5.5 reb · 51% → 6  
✅ Towns (NY) o13.5 reb · 51% → 15  
✅ Shead (TOR) u5.5 ast · 51% → 4  
✅ Sharpe (BKN) u3.5 ast · 51% → 2  
❌ Green (NO) o3.5 reb · 51% → 0  
✅ Thompson (HOU) u3.5 ast · 51% → 3  
❌ Anunoby (NY) o18.5 pts · 51% → 12  
✅ Jones (DEN) o3.5 reb · 51% → 4  
❌ Jokic (DEN) u8.5 ast · 51% → 10  
✅ Flagg (DAL) o28.5 pts · 51% → 39  
✅ Lendeborg (GS) o6.5 reb · 51% → 10  
✅ Giddey (CHI) u8.5 ast · 51% → 7  
❌ Maxey (PHI) o5.5 ast · 51% → 2  
❌ Bane (ORL) o3.5 reb · 51% → 3  
❌ Silva (ORL) o2.5 3pm · 51% → 2  
❌ Anderson (CHA) o1.5 3pm · 51% → 0  
✅ Wade (PHI) o4.5 reb · 51% → 5  
✅ Quickley (TOR) u6.5 ast · 51% → 4  
❌ Gordon (LAC) u13.5 pts · 51% → 19  
✅ Podziemski (GS) o2.5 3pm · 51% → 5  
❌ Booker (PHX) o3.5 reb · 51% → 2  
✅ Murray (MEM) u3.5 reb · 51% → 1  
❌ Durant (HOU) u4.5 reb · 50% → 6  
✅ Walter (TOR) u16.5 pra · 50% → 5  
✅ Jones (CHI) o4.5 ast · 50% → 6  
❌ Wolf (BKN) o1.5 3pm · 50% → 1  
✅ VanVleet (HOU) o2.5 reb · 50% → 3  
✅ Simons (PHI) o1.5 ast · 50% → 2  
✅ Hart (NY) u7.5 reb · 50% → 7  
❌ George (UTAH) u3.5 reb · 50% → 6  
❌ Allen (CHA) o14.5 pts · 50% → 0  
✅ Mitchell (MIA) u1.5 3pm · 50% → 1  
❌ Johnson (DEN) o1.5 3pm · 50% → 1  
✅ Joe (DET) u2.5 3pm · 50% → 2  
✅ Jones (CHI) o19.5 pra · 50% → 23  
✅ Rollins (MIL) u5.5 ast · 50% → 4  
❌ Alexander-Walker (ATL) u3.5 ast · 50% → 5  
✅ George (UTAH) u2.5 3pm · 50% → 1  
❌ Edgecombe (PHI) o5.5 reb · 50% → 1  
✅ Castle (SA) u17.5 pts · 50% → 14  

### NBA game lines
_540 graded · model's side on every line; edges are paper-traded below_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     258 | 60%              |
| spread |     141 | 57%              |
| total  |     141 | 51%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      142 |     0.6804 |     72 |     9.3 | +12.9%    |
| since it started | shadow    |      142 |     0.6832 |     22 |     4.1 | +18.5%    |
| all logged lines | live      |      282 |     0.6848 |    154 |    11.4 | +7.4%     |
| all logged lines | shadow    |      282 |     0.6835 |     57 |    10.5 | +18.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nba_defense`:** NBA game lines counting team defense at full weight, adjusted for opponents faced, plus who's playing (live counts defense at half and ignores who's out) · started 2026-12-23

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       60 |     0.6592 |     21 |     1.6 | +7.7%     |
| since it started | shadow    |       60 |     0.6538 |     17 |     5.2 | +30.3%    |
| all logged lines | live      |       60 |     0.6592 |     21 |     1.6 | +7.7%     |
| all logged lines | shadow    |       60 |     0.6538 |     17 |     5.2 | +30.3%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
