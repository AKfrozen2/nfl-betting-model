## NHL grading: one page

### Projections vs. box scores
_Skaters who played, goalies who started. avg miss: lower is better. Goals, assists and points are small whole numbers, so their ranges can't land right on 80% / 90%._

| stat          |   players |   avg_projected |   avg_actual |   avg_miss | inside_80   | inside_90   |
|:--------------|----------:|----------------:|-------------:|-----------:|:------------|:------------|
| Shots on goal |      1848 |            1.55 |         1.61 |       1.01 | 93%         | 97%         |
| Goals         |      1848 |            0.18 |         0.17 |       0.28 | 97%         | 98%         |
| Assists       |      1848 |            0.3  |         0.29 |       0.41 | 97%         | 98%         |
| Points        |      1848 |            0.48 |         0.46 |       0.53 | 96%         | 98%         |
| Saves         |       102 |           23.61 |        24.55 |       5.91 | 79%         | 88%         |

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-21) | 6 | 4–2 | +2.7 | +45.3% |
|   · props | 0 | – | – | – |
|   · game lines | 6 | 4–2 | +2.7 | +45.3% |
| All graded | 68 | 35–33 | +0.3 | +0.4% |
|   · props | 17 | 8–9 | -3.1 | -18.0% |
|   · game lines | 51 | 27–24 | +3.4 | +6.6% |
| ⚠️ EV over +30% (not in totals) | 2 | 1–1 | +0.1 | +5.5% |

### 🧪 Shadow tests
- `game_market50`: about even after 76 lines (error 0.642 vs 0.642 live)
- `nhl_goalie`: behind live after 76 lines (error 0.689 vs 0.672 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### NHL props
_1506 graded · 19 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      59 | 39%        |
| ('assists', '55–60%') |      74 | 61%        |
| ('assists', '60%+')   |     240 | 69%        |
| ('goals', '<55%')     |       4 | 25%        |
| ('goals', '55–60%')   |       7 | 57%        |
| ('goals', '60%+')     |     355 | 71%        |
| ('points', '<55%')    |     196 | 52%        |
| ('points', '55–60%')  |     103 | 64%        |
| ('points', '60%+')    |      72 | 76%        |
| ('saves', '<55%')     |      21 | 67%        |
| ('saves', '55–60%')   |      12 | 58%        |
| ('saves', '60%+')     |       7 | 29%        |
| ('sog', '<55%')       |     108 | 62%        |
| ('sog', '55–60%')     |     170 | 58%        |
| ('sog', '60%+')       |      78 | 59%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     17 | 47%   |    -3.1 | -18.0%    |
| Model alone             |    212 | 58%   |     5   | +2.4%     |

**Mon Dec 21 props:** model 117–78
✅ Nichushkin (CBJ) no goal · 79% → 0  
✅ Lee (UTA) no goal · 79% → 0  
✅ Crouse (UTA) no goal · 78% → 0  
✅ Dubois (WSH) no goal · 78% → 0  
✅ Wilson (WSH) no goal · 78% → 0  
❌ Lekkerimäki (VAN) no goal · 78% → 1  
✅ Werenski (CBJ) no goal · 77% → 0  
✅ Kyrou (WSH) no goal · 77% → 0  
❌ Neighbours (STL) no goal · 77% → 1  
✅ Zegras (PHI) no goal · 77% → 0  
❌ Johnson (CBJ) no goal · 77% → 1  
❌ Rossi (VAN) no goal · 77% → 1  
✅ Connelly (VGK) no goal · 76% → 0  
✅ McTavish (STL) no goal · 75% → 0  
❌ Jarvis (CAR) no goal · 75% → 1  
✅ Trocheck (UTA) no goal · 75% → 0  
❌ Konecny (PHI) no goal · 75% → 1  
✅ Ehlers (CAR) no goal · 75% → 0  
✅ Tavares (TOR) no goal · 75% → 0  
❌ Barkov (FLA) no goal · 75% → 1  
❌ Marner (VGK) no goal · 75% → 2  
❌ Boeser (VAN) no goal · 75% → 1  
✅ Hertl (VGK) no goal · 75% → 0  
✅ Foerster (PHI) no goal · 74% → 0  
❌ Holloway (STL) no goal · 74% → 1  
✅ Marchenko (TOR) no goal · 74% → 0  
✅ Coyle (CBJ) no goal · 74% → 0  
❌ Fantilli (CBJ) no goal · 73% → 2  
✅ Hutson (WSH) no goal · 73% → 0  
✅ Lekkerimäki (VAN) u0.5 ast · 73% → 0  
✅ Nylander (TOR) no goal · 72% → 0  
✅ Keller (UTA) no goal · 72% → 0  
❌ Leonard (WSH) no goal · 72% → 1  
✅ Knies (CBJ) no goal · 72% → 0  
❌ Verhaeghe (FLA) no goal · 72% → 1  
✅ Fantilli (CBJ) u0.5 ast · 72% → 0  
❌ Tkachuk (FLA) no goal · 71% → 1  
✅ Blake (CAR) no goal · 71% → 0  
✅ Bennett (FLA) no goal · 71% → 0  
❌ Stone (VGK) no goal · 71% → 1  
✅ Eichel (VGK) no goal · 70% → 0  
✅ Svechnikov (CAR) no goal · 70% → 0  
✅ Keller (UTA) u1.5 pts · 69% → 0  
✅ Schmaltz (UTA) no goal · 69% → 0  
❌ Zegras (PHI) u0.5 ast · 68% → 1  
✅ Barkey (PHI) u0.5 ast · 68% → 0  
❌ Snuggerud (STL) u0.5 ast · 68% → 2  
✅ Hall (CAR) u0.5 ast · 67% → 0  
✅ Leonard (WSH) u0.5 ast · 67% → 0  
❌ Rossi (VAN) u0.5 ast · 67% → 1  
✅ Aho (CAR) no goal · 67% → 0  
✅ Coyle (CBJ) u0.5 ast · 67% → 0  
✅ Neighbours (STL) u0.5 ast · 67% → 0  
❌ Guenther (UTA) no goal · 67% → 1  
❌ Tuch (WSH) u0.5 ast · 67% → 1  
✅ Verhaeghe (FLA) u0.5 ast · 66% → 0  
✅ Protas (WSH) u0.5 ast · 66% → 0  
❌ Konecny (PHI) u0.5 ast · 66% → 1  
✅ Dubois (WSH) u0.5 ast · 66% → 0  
✅ Tuch (WSH) no goal · 66% → 0  
❌ Snuggerud (STL) no goal · 66% → 1  
❌ Knies (CBJ) u0.5 ast · 66% → 1  
✅ Strome (WSH) u0.5 ast · 66% → 0  
✅ Svechnikov (CAR) u0.5 ast · 66% → 0  
✅ Tkachuk (FLA) no goal · 66% → 0  
✅ Jarvis (CAR) u0.5 ast · 66% → 0  
✅ Drysdale (PHI) u0.5 ast · 65% → 0  
✅ Trocheck (UTA) u0.5 ast · 65% → 0  
✅ Matthews (TOR) no goal · 65% → 0  
❌ Reinhart (FLA) no goal · 65% → 1  
❌ Broberg (STL) u0.5 ast · 64% → 2  
✅ Eichel (VGK) o0.5 pts · 64% → 1  
✅ Nylander (TOR) u0.5 ast · 64% → 0  
✅ Johnson (CBJ) u0.5 ast · 64% → 0  
✅ Marchenko (TOR) u0.5 ast · 64% → 0  
✅ Connelly (VGK) u2.5 SOG · 63% → 0  
❌ Blake (CAR) u0.5 ast · 62% → 1  
❌ Tkachuk (FLA) u0.5 ast · 62% → 1  
✅ Marner (VGK) o0.5 pts · 62% → 2  
✅ Gostisbehere (CAR) u0.5 ast · 62% → 0  
✅ Tkachuk (FLA) o0.5 pts · 62% → 2  
✅ Guenther (UTA) u0.5 ast · 62% → 0  
❌ Blake (CAR) o1.5 SOG · 61% → 0  
✅ Ehlers (CAR) u2.5 SOG · 61% → 0  
✅ Nylander (TOR) u2.5 SOG · 61% → 1  
✅ Holloway (STL) o1.5 SOG · 61% → 4  
✅ Ehlers (CAR) u0.5 ast · 61% → 0  
✅ Boeser (VAN) u0.5 ast · 61% → 0  
✅ Aho (CAR) o0.5 pts · 61% → 1  
❌ Marner (VGK) u2.5 SOG · 61% → 3  
✅ Schmaltz (UTA) u0.5 ast · 61% → 0  
✅ Reinhart (FLA) u0.5 ast · 60% → 0  
❌ Matthews (TOR) o0.5 pts · 60% → 0  
❌ Svechnikov (CAR) u2.5 SOG · 60% → 11  
✅ Marchenko (TOR) u2.5 SOG · 60% → 2  
✅ Reinhart (FLA) o0.5 pts · 60% → 1  
✅ Stankoven (CAR) u2.5 SOG · 60% → 1  
✅ Talbot (CBJ) u23.5 saves · 60% → 17  
❌ Aho (CAR) u2.5 SOG · 60% → 6  
✅ Schmaltz (UTA) u2.5 SOG · 59% → 1  
✅ Thomas (STL) o0.5 pts · 59% → 2  
✅ Barkov (FLA) o0.5 pts · 59% → 1  
✅ Jones (FLA) o1.5 SOG · 59% → 3  
✅ Jarvis (CAR) o1.5 SOG · 59% → 3  
✅ Stone (VGK) u0.5 ast · 59% → 0  
✅ Raddysh (TOR) u0.5 ast · 59% → 0  
❌ Bennett (FLA) u2.5 SOG · 59% → 6  
✅ Barkov (FLA) o1.5 SOG · 59% → 3  
✅ Stone (VGK) o0.5 pts · 58% → 1  
❌ Snuggerud (STL) u2.5 SOG · 58% → 7  
❌ Lekkerimäki (VAN) u0.5 pts · 58% → 1  
✅ Werenski (CBJ) o0.5 pts · 58% → 1  
✅ Tkachuk (FLA) u3.5 SOG · 58% → 2  
✅ Matthews (TOR) u0.5 ast · 58% → 0  
✅ Matthews (TOR) o2.5 SOG · 58% → 3  
❌ Foerster (PHI) o1.5 SOG · 58% → 1  
✅ Ovechkin (WSH) o1.5 SOG · 58% → 3  
✅ Keller (UTA) u2.5 SOG · 57% → 2  
✅ Guenther (UTA) o0.5 pts · 57% → 1  
❌ Hutson (WSH) u2.5 SOG · 57% → 5  
✅ Tkachuk (FLA) o0.5 pts · 57% → 1  
❌ Hutson (WSH) o0.5 pts · 57% → 0  
❌ Konecny (PHI) o1.5 SOG · 57% → 1  
❌ Boeser (VAN) o1.5 SOG · 57% → 1  
✅ Hutson (WSH) u0.5 ast · 57% → 0  
✅ Hronek (VAN) u0.5 ast · 57% → 0  
❌ Verhaeghe (FLA) u2.5 SOG · 57% → 4  
❌ Schmaltz (UTA) o0.5 pts · 57% → 0  
❌ Hertl (VGK) o1.5 SOG · 57% → 0  
❌ Aho (CAR) u0.5 ast · 57% → 1  
❌ Johnson (CBJ) o1.5 SOG · 57% → 1  
❌ McTavish (STL) o1.5 SOG · 57% → 1  
❌ Coyle (CBJ) o1.5 SOG · 56% → 1  
✅ Foerster (PHI) u0.5 pts · 56% → 0  
✅ Sergachev (UTA) o1.5 SOG · 56% → 2  
❌ Jones (FLA) u0.5 ast · 56% → 1  
✅ Lee (UTA) o1.5 SOG · 56% → 3  
❌ Fantilli (CBJ) u2.5 SOG · 56% → 3  
❌ Trocheck (UTA) o1.5 SOG · 55% → 1  
✅ Werenski (CBJ) o2.5 SOG · 55% → 4  
✅ Blake (CAR) o0.5 pts · 55% → 1  
✅ Barkey (PHI) u0.5 pts · 55% → 0  
✅ Kyrou (WSH) o1.5 SOG · 55% → 2  
✅ Tuch (WSH) o0.5 pts · 55% → 1  
❌ Tkachuk (FLA) u2.5 SOG · 55% → 5  
❌ Nichushkin (CBJ) o1.5 SOG · 55% → 1  
✅ Raddysh (TOR) u2.5 SOG · 55% → 2  
❌ Ohgren (VAN) o1.5 SOG · 54% → 1  
❌ Fantilli (CBJ) u0.5 pts · 54% → 2  
✅ Protas (WSH) o1.5 SOG · 54% → 4  
❌ Sergachev (UTA) o0.5 pts · 54% → 0  
✅ Snuggerud (STL) o0.5 pts · 54% → 3  
✅ Hertl (VGK) u0.5 pts · 54% → 0  
✅ Gostisbehere (CAR) u0.5 pts · 54% → 0  
❌ Ehlers (CAR) o0.5 pts · 54% → 0  
❌ Nylander (TOR) o0.5 pts · 54% → 0  
✅ Tuch (WSH) u2.5 SOG · 54% → 0  
✅ Boeser (VAN) o0.5 pts · 54% → 1  
✅ Protas (WSH) u0.5 pts · 53% → 0  
❌ Zegras (PHI) u0.5 pts · 53% → 1  
✅ Sergachev (UTA) u0.5 ast · 53% → 0  
✅ Barkov (FLA) u0.5 ast · 53% → 0  
❌ Martone (PHI) o1.5 SOG · 53% → 0  
❌ Werenski (CBJ) u0.5 ast · 53% → 1  
❌ Zegras (PHI) o1.5 SOG · 53% → 1  
❌ Leonard (WSH) u2.5 SOG · 53% → 5  
✅ Hronek (VAN) u0.5 pts · 53% → 0  
❌ Svechnikov (CAR) o0.5 pts · 53% → 0  
✅ Strome (WSH) u0.5 pts · 52% → 0  
❌ Keller (UTA) o0.5 ast · 52% → 0  
❌ Rossi (VAN) u0.5 pts · 52% → 2  
❌ Marchenko (TOR) o0.5 pts · 52% → 0  
❌ Bennett (FLA) u0.5 pts · 52% → 2  
✅ Dubois (WSH) u0.5 pts · 52% → 0  
❌ Eichel (VGK) o2.5 SOG · 52% → 2  
✅ Jones (FLA) o0.5 pts · 52% → 1  
❌ Guenther (UTA) u2.5 SOG · 52% → 5  
✅ Knies (CBJ) o0.5 pts · 52% → 1  
❌ Thomas (STL) u0.5 ast · 52% → 1  
❌ Neighbours (STL) u0.5 pts · 52% → 1  
✅ Eichel (VGK) o0.5 ast · 51% → 1  
✅ Trocheck (UTA) u0.5 pts · 51% → 0  
❌ Konecny (PHI) u0.5 pts · 51% → 2  
❌ Tkachuk (FLA) u0.5 ast · 51% → 1  
✅ Verhaeghe (FLA) o0.5 pts · 51% → 1  
✅ Rossi (VAN) o1.5 SOG · 50% → 2  
✅ Leonard (WSH) o0.5 pts · 50% → 1  
✅ Jarvis (CAR) o0.5 pts · 50% → 1  
✅ Raddysh (TOR) u0.5 pts · 50% → 0  
❌ Reinhart (FLA) o2.5 SOG · 50% → 1  
❌ Woll (PHI) u23.5 saves · 50% → 25  
✅ Marner (VGK) u0.5 ast · 50% → 0  
❌ Coyle (CBJ) o0.5 pts · 50% → 0  
❌ Johnson (CBJ) u0.5 pts · 50% → 1  
❌ Markstrom (FLA) o22.5 saves · 50% → 21  

### NHL game lines
_153 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      77 | 52%              |
| spread |      38 | 68%              |
| total  |      38 | 63%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       76 |     0.6416 |     30 |     1.3 | +4.3%     |
| since it started | shadow    |       76 |     0.6417 |      6 |     0.6 | +9.2%     |
| all logged lines | live      |       76 |     0.6416 |     30 |     1.3 | +4.3%     |
| all logged lines | shadow    |       76 |     0.6417 |      6 |     0.6 | +9.2%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_goalie`:** NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, and each team's goals scale by the opposing goalie's save rate (live ignores goalies) · started 2026-12-18

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       76 |     0.6716 |     22 |      -3 | -13.8%    |
| since it started | shadow    |       76 |     0.6888 |     18 |      -6 | -33.4%    |
| all logged lines | live      |       76 |     0.6716 |     22 |      -3 | -13.8%    |
| all logged lines | shadow    |       76 |     0.6888 |     18 |      -6 | -33.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
