## NHL grading: one page

### Projections vs. box scores
_Skaters who played, goalies who started. avg miss: lower is better. Goals, assists and points are small whole numbers, so their ranges can't land right on 80% / 90%._

| stat          |   players |   avg_projected |   avg_actual |   avg_miss | inside_80   | inside_90   |
|:--------------|----------:|----------------:|-------------:|-----------:|:------------|:------------|
| Shots on goal |      3475 |            1.55 |         1.58 |       1    | 94%         | 97%         |
| Goals         |      3475 |            0.18 |         0.17 |       0.27 | 97%         | 98%         |
| Assists       |      3475 |            0.3  |         0.29 |       0.41 | 97%         | 98%         |
| Points        |      3475 |            0.48 |         0.46 |       0.53 | 96%         | 98%         |
| Saves         |       196 |           23.77 |        24.3  |       5.44 | 84%         | 91%         |

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2027-01-01) | 5 | 4–1 | +2.9 | +58.6% |
|   · props | 2 | 2–0 | +1.9 | +97.0% |
|   · game lines | 3 | 2–1 | +1.0 | +33.0% |
| All graded | 117 | 63–54 | +8.4 | +7.2% |
|   · props | 24 | 12–12 | -2.0 | -8.2% |
|   · game lines | 93 | 51–42 | +10.4 | +11.1% |
| ⚠️ EV over +30% (not in totals) | 4 | 2–2 | +1.0 | +26.0% |

### 🧪 Shadow tests
- `game_market50`: ahead of live after 146 lines (error 0.661 vs 0.665 live)
- `nhl_defense`: behind live after 128 lines (error 0.680 vs 0.678 live)
- `nhl_xg`: about even after 128 lines (error 0.677 vs 0.678 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### NHL props
_2895 graded · 47 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |     127 | 47%        |
| ('assists', '55–60%') |     136 | 62%        |
| ('assists', '60%+')   |     451 | 65%        |
| ('goals', '<55%')     |       6 | 33%        |
| ('goals', '55–60%')   |      15 | 60%        |
| ('goals', '60%+')     |     677 | 73%        |
| ('points', '<55%')    |     356 | 51%        |
| ('points', '55–60%')  |     202 | 59%        |
| ('points', '60%+')    |     141 | 76%        |
| ('saves', '<55%')     |      64 | 55%        |
| ('saves', '55–60%')   |      16 | 56%        |
| ('saves', '60%+')     |       8 | 25%        |
| ('sog', '<55%')       |     215 | 56%        |
| ('sog', '55–60%')     |     324 | 57%        |
| ('sog', '60%+')       |     157 | 62%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     24 | 50%   |    -2   | -8.2%     |
| Model alone             |    439 | 56%   |     6.6 | +1.5%     |

**Fri Jan 1 props:** model 131–53 · edges 2–0, +1.9 units
✅ Hughes (NJD) no goal · 80% → 0  
✅ Gaudette (SJS) no goal · 80% → 0  
✅ Zegras (PHI) no goal · 79% → 0  
✅ Frondell (CHI) no goal · 78% → 0  
✅ Hartman (MIN) no goal · 78% → 0  
✅ Minten (BOS) no goal · 78% → 0  
✅ Toffoli (SJS) no goal · 78% → 0  
✅ Novak (PIT) no goal · 76% → 0  
✅ Granlund (ANA) no goal · 76% → 0  
✅ Marchessault (NSH) no goal · 76% → 0  
✅ Shabanov (MIN) no goal · 76% → 0  
✅ Konecny (PHI) no goal · 75% → 0  
❌ Foerster (PHI) no goal · 75% → 1  
✅ Rust (PIT) no goal · 74% → 0  
✅ Coleman (MIN) no goal · 74% → 0  
✅ Barkov (FLA) no goal · 74% → 0  
✅ Bennett (FLA) no goal · 74% → 0  
✅ Brown (NJD) no goal · 73% → 0  
✅ Michkov (PHI) no goal · 73% → 0  
✅ Crosby (PIT) no goal · 73% → 0  
✅ Kantserov (CHI) no goal · 73% → 0  
✅ Gritsyuk (NJD) no goal · 73% → 0  
✅ Peterka (BOS) no goal · 72% → 0  
✅ Novak (PIT) u0.5 ast · 72% → 0  
✅ Zacha (BOS) no goal · 72% → 0  
✅ Gauthier (ANA) u1.5 pts · 72% → 1  
❌ Verhaeghe (FLA) no goal · 72% → 1  
✅ Cagnoni (SJS) u0.5 ast · 72% → 0  
✅ Bertuzzi (CHI) no goal · 72% → 0  
❌ Tkachuk (FLA) no goal · 71% → 1  
✅ Geekie (BOS) no goal · 71% → 0  
✅ Marchessault (NSH) u0.5 ast · 71% → 0  
❌ Meier (NJD) no goal · 71% → 1  
✅ Stenberg (SJS) no goal · 70% → 0  
❌ Carlsson (ANA) no goal · 70% → 1  
✅ Ek (MIN) no goal · 70% → 0  
✅ Shabanov (MIN) u0.5 ast · 70% → 0  
✅ Bertuzzi (CHI) u0.5 ast · 70% → 0  
❌ Hughes (MIN) u1.5 pts · 69% → 3  
✅ Nazar (CHI) no goal · 69% → 0  
✅ Sennecke (ANA) no goal · 69% → 0  
✅ Orlov (SJS) u0.5 ast · 69% → 0  
✅ Pastrnak (BOS) u1.5 pts · 68% → 1  
✅ Boldy (MIN) u1.5 pts · 68% → 0  
✅ Smith (SJS) no goal · 68% → 0  
✅ Hughes (NJD) u1.5 pts · 68% → 1  
✅ Tkachuk (FLA) no goal · 68% → 0  
❌ Nazar (CHI) u0.5 ast · 68% → 2  
✅ Hischier (NJD) no goal · 67% → 0  
✅ Zegras (PHI) u0.5 ast · 67% → 0  
✅ Pastrnak (BOS) no goal · 67% → 0  
✅ Kantserov (CHI) u0.5 ast · 67% → 0  
❌ Michkov (PHI) u0.5 ast · 67% → 1  
✅ Drysdale (PHI) u0.5 ast · 67% → 0  
✅ Hamilton (NJD) u0.5 ast · 67% → 0  
✅ Rinzel (CHI) u0.5 ast · 66% → 0  
❌ Peterka (BOS) u0.5 ast · 66% → 1  
✅ Konecny (PHI) u0.5 ast · 66% → 0  
✅ Faber (MIN) u0.5 ast · 66% → 0  
✅ Konecny (PHI) u2.5 SOG · 65% → 1  
✅ Wennberg (SJS) u0.5 ast · 65% → 0  
✅ Hughes (NJD) no goal · 65% → 0  
✅ Crosby (PIT) u0.5 ast · 64% → 0  
✅ Forsberg (NSH) no goal · 64% → 0  
✅ Celebrini (SJS) u1.5 pts · 64% → 0  
✅ Geekie (BOS) u2.5 SOG · 64% → 2  
✅ Gritsyuk (NJD) u0.5 ast · 64% → 0  
❌ Kaprizov (MIN) u1.5 pts · 64% → 2  
✅ Forsberg (NSH) o0.5 pts · 64% → 1  
✅ Celebrini (SJS) no goal · 63% → 0  
✅ Smith (SJS) u0.5 ast · 63% → 0  
✅ Geekie (BOS) u0.5 ast · 63% → 0  
✅ Stamkos (NSH) u0.5 ast · 63% → 0  
❌ Hughes (NJD) u0.5 ast · 63% → 1  
✅ Reinhart (FLA) no goal · 63% → 0  
✅ Tkachuk (FLA) u0.5 ast · 63% → 0  
✅ Stamkos (NSH) no goal · 63% → 0  
✅ Coleman (MIN) u2.5 SOG · 63% → 0  
✅ Stenberg (SJS) u0.5 ast · 63% → 0  
✅ Tkachuk (FLA) o0.5 pts · 62% → 2  
✅ Evangelista (NJD) u0.5 ast · 62% → 0  
✅ Reinhart (FLA) u0.5 ast · 62% → 0  
✅ Hughes (NJD) o1.5 SOG · 62% → 4  
✅ Boldy (MIN) no goal · 62% → 0  
✅ Frondell (CHI) o1.5 SOG · 62% → 2  
✅ Carlsson (ANA) o1.5 SOG · 62% → 3  
✅ Peterka (BOS) u2.5 SOG · 61% → 2  
✅ Nazar (CHI) u2.5 SOG · 61% → 1  
❌ Barkov (FLA) o0.5 pts · 61% → 0  
✅ Bratt (NJD) u0.5 ast · 61% → 0  
✅ Gritsyuk (NJD) u2.5 SOG · 61% → 2  
❌ Faber (MIN) o1.5 SOG · 61% → 1  
✅ Ek (MIN) u0.5 ast · 61% → 0  
✅ Forsberg (NSH) u3.5 SOG · 60% → 1  
✅ Smith (SJS) u2.5 SOG · 60% → 1  
✅ Barkov (FLA) o1.5 SOG · 60% → 5  
✅ Hughes (NJD) u3.5 SOG · 60% → 2  
✅ Kindel (PIT) o1.5 SOG · 60% → 6  
✅ Karlsson (PIT) u0.5 ast · 60% → 0  
✅ Sennecke (ANA) u0.5 ast · 60% → 0  
✅ Zacha (BOS) u0.5 ast · 60% → 0  
✅ Carlsson (ANA) o0.5 pts · 60% → 1  
❌ Reinhart (FLA) o0.5 pts · 60% → 0  
✅ Hischier (NJD) o1.5 SOG · 59% → 3  
❌ Tkachuk (FLA) u3.5 SOG · 59% → 6  
❌ Stamkos (NSH) o0.5 pts · 59% → 0  
❌ Pastrnak (BOS) u3.5 SOG · 59% → 7  
❌ Marchessault (NSH) u2.5 SOG · 59% → 5  
✅ Hughes (MIN) o0.5 ast · 59% → 1  
❌ Granlund (ANA) u0.5 ast · 59% → 2  
❌ Sennecke (ANA) o0.5 pts · 59% → 0  
✅ Karlsson (PIT) o1.5 SOG · 58% → 2  
✅ Bennett (FLA) u2.5 SOG · 58% → 1  
❌ Verhaeghe (FLA) u2.5 SOG · 58% → 6  
✅ Kaprizov (MIN) no goal · 58% → 0  
❌ Boldy (MIN) u3.5 SOG · 57% → 4  
✅ Hamilton (NJD) u2.5 SOG · 57% → 1  
❌ Hartman (MIN) o1.5 SOG · 57% → 1  
❌ Ek (MIN) o0.5 pts · 57% → 0  
✅ Jones (FLA) u0.5 ast · 57% → 0  
✅ Stamkos (NSH) u2.5 SOG · 57% → 1  
✅ Foerster (PHI) o1.5 SOG · 57% → 3  
❌ Rinzel (CHI) o1.5 SOG · 56% → 1  
✅ Celebrini (SJS) u3.5 SOG · 56% → 2  
❌ Zacha (BOS) o0.5 pts · 56% → 0  
❌ Bertuzzi (CHI) o1.5 SOG · 56% → 0  
❌ Tkachuk (FLA) o0.5 pts · 56% → 0  
✅ Evangelista (NJD) o1.5 SOG · 56% → 3  
❌ Forsberg (NSH) u0.5 ast · 56% → 1  
❌ Hischier (NJD) o0.5 pts · 56% → 0  
❌ Celebrini (SJS) o0.5 ast · 56% → 0  
✅ Josi (NSH) o0.5 pts · 56% → 1  
✅ McAvoy (BOS) u0.5 ast · 55% → 0  
❌ Michkov (PHI) o1.5 SOG · 55% → 0  
✅ Kantserov (CHI) o1.5 SOG · 55% → 3  
❌ Smith (SJS) o0.5 pts · 55% → 0  
✅ Carlsson (ANA) u0.5 ast · 55% → 0  
✅ Tkachuk (FLA) u2.5 SOG · 55% → 2  
❌ Hughes (MIN) u2.5 SOG · 55% → 5  
✅ Schmid (FLA) o22.5 saves · 55% → 23  
❌ Stenberg (SJS) o0.5 pts · 55% → 0  
❌ Stenberg (SJS) o1.5 SOG · 55% → 1  
❌ LaCombe (ANA) o0.5 pts · 55% → 0  
✅ Gauthier (ANA) no goal · 54% → 0  
❌ Geekie (BOS) o0.5 pts · 54% → 0  
✅ Zegras (PHI) u0.5 pts · 54% → 0  
✅ Barkov (FLA) u0.5 ast · 54% → 0  
❌ Murashov (PIT) u25.5 saves · 54% → 27  
❌ Nedeljkovic (SJS) u22.5 saves · 53% → 23  
❌ Josi (NSH) u0.5 ast · 53% → 1  
✅ Toffoli (SJS) o1.5 SOG · 53% → 3  
❌ Brossoit (ANA) u24.5 saves · 53% → 31  
❌ Josi (NSH) o2.5 SOG · 53% → 2  
❌ Gritsyuk (NJD) o0.5 pts · 53% → 0  
❌ Crosby (PIT) o0.5 pts · 53% → 0  
✅ Wallstedt (MIN) o22.5 saves · 53% → 26  
✅ Ek (MIN) o2.5 SOG · 52% → 4  
✅ Wennberg (SJS) u0.5 pts · 52% → 0  
✅ Pastrnak (BOS) o0.5 ast · 52% → 1  
✅ Zegras (PHI) o1.5 SOG · 52% → 2  
✅ Martone (PHI) o1.5 SOG · 52% → 4  
✅ Nazar (CHI) o0.5 pts · 52% → 2  
✅ Karlsson (PIT) u0.5 pts · 52% → 0  
✅ Michkov (PHI) o0.5 pts · 51% → 1  
✅ Sennecke (ANA) u2.5 SOG · 51% → 0  
❌ Hagens (BOS) o1.5 SOG · 51% → 1  
✅ LaCombe (ANA) u0.5 ast · 51% → 0  
❌ Swayman (BOS) u22.5 saves · 51% → 25  
✅ Boldy (MIN) u0.5 ast · 51% → 0  
✅ Bertuzzi (CHI) u0.5 pts · 51% → 0  
✅ Peterka (BOS) o0.5 pts · 51% → 1  
❌ Gauthier (ANA) o3.5 SOG · 51% → 1  
✅ Hughes (NJD) o0.5 ast · 51% → 1  
❌ Dvorak (PHI) o1.5 SOG · 51% → 1  
✅ Annunen (NSH) o25.5 saves · 51% → 35  
✅ Kaprizov (MIN) o0.5 ast · 51% → 2  
❌ Jones (FLA) o0.5 pts · 51% → 0  
✅ Kaprizov (MIN) o2.5 SOG · 51% → 3  
✅ Verhaeghe (FLA) o0.5 pts · 50% → 2  
❌ Meier (NJD) u2.5 SOG · 50% → 5  
❌ Hellebuyck (NJD) o24.5 saves · 50% → 18  
❌ Tkachuk (FLA) u0.5 ast · 50% → 1  
✅ Reinhart (FLA) u2.5 SOG · 50% → 1  
✅ Konecny (PHI) u0.5 pts · 50% → 0  

### NHL game lines
_293 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     147 | 53%              |
| spread |      73 | 64%              |
| total  |      73 | 52%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      146 |     0.6653 |     53 |     0.3 | +0.6%     |
| since it started | shadow    |      146 |     0.661  |     10 |     0.1 | +1.0%     |
| all logged lines | live      |      146 |     0.6653 |     53 |     0.3 | +0.6%     |
| all logged lines | shadow    |      146 |     0.661  |     10 |     0.1 | +1.0%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_defense`:** NHL game lines counting team defense: expected goals from our skaters, the team's recent scoring and the goals its opponent has been allowing (live barely sees defense) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      128 |     0.6779 |     37 |     4.2 | +11.2%    |
| since it started | shadow    |      128 |     0.6803 |     16 |     4   | +24.9%    |
| all logged lines | live      |      128 |     0.6779 |     37 |     4.2 | +11.2%    |
| all logged lines | shadow    |      128 |     0.6803 |     16 |     4   | +24.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_xg`:** NHL game lines counting team defense AND shot quality: how good the 5-on-5 chances each team creates and allows have been (built from MoneyPuck.com data) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      128 |     0.6779 |     37 |     4.2 | +11.2%    |
| since it started | shadow    |      128 |     0.6765 |      9 |     2.2 | +24.4%    |
| all logged lines | live      |      128 |     0.6779 |     37 |     4.2 | +11.2%    |
| all logged lines | shadow    |      128 |     0.6765 |      9 |     2.2 | +24.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
