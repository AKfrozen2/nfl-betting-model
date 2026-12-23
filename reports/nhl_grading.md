## NHL grading: one page

### Projections vs. box scores
_Skaters who played, goalies who started. avg miss: lower is better. Goals, assists and points are small whole numbers, so their ranges can't land right on 80% / 90%._

| stat          |   players |   avg_projected |   avg_actual |   avg_miss | inside_80   | inside_90   |
|:--------------|----------:|----------------:|-------------:|-----------:|:------------|:------------|
| Shots on goal |      2228 |            1.56 |         1.6  |       1    | 93%         | 97%         |
| Goals         |      2228 |            0.18 |         0.17 |       0.28 | 97%         | 98%         |
| Assists       |      2228 |            0.3  |         0.29 |       0.41 | 97%         | 98%         |
| Points        |      2228 |            0.48 |         0.46 |       0.53 | 96%         | 98%         |
| Saves         |       124 |           23.71 |        24.42 |       5.8  | 81%         | 89%         |

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-22) | 17 | 11–6 | +5.1 | +29.9% |
|   · props | 2 | 2–0 | +2.2 | +108.0% |
|   · game lines | 15 | 9–6 | +2.9 | +19.5% |
| All graded | 85 | 46–39 | +5.4 | +6.3% |
|   · props | 19 | 10–9 | -0.9 | -4.7% |
|   · game lines | 66 | 36–30 | +6.3 | +9.5% |
| ⚠️ EV over +30% (not in totals) | 3 | 2–1 | +2.0 | +68.0% |

### 🧪 Shadow tests
- `game_market50`: ahead of live after 98 lines (error 0.652 vs 0.655 live)
- `nhl_goalie`: behind live after 120 lines (error 0.698 vs 0.680 live)
- `nhl_defense`: ahead of live after 32 lines (error 0.689 vs 0.702 live)
- `nhl_xg`: ahead of live after 32 lines (error 0.676 vs 0.702 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### NHL props
_1953 graded · 29 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |      85 | 45%        |
| ('assists', '55–60%') |      91 | 63%        |
| ('assists', '60%+')   |     305 | 67%        |
| ('goals', '<55%')     |       5 | 20%        |
| ('goals', '55–60%')   |      11 | 55%        |
| ('goals', '60%+')     |     455 | 71%        |
| ('points', '<55%')    |     244 | 52%        |
| ('points', '55–60%')  |     136 | 60%        |
| ('points', '60%+')    |      98 | 76%        |
| ('saves', '<55%')     |      36 | 58%        |
| ('saves', '55–60%')   |      15 | 53%        |
| ('saves', '60%+')     |       8 | 25%        |
| ('sog', '<55%')       |     148 | 59%        |
| ('sog', '55–60%')     |     221 | 58%        |
| ('sog', '60%+')       |      95 | 60%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     19 | 53%   |    -0.9 | -4.7%     |
| Model alone             |    301 | 55%   |    -2.1 | -0.7%     |

**Tue Dec 22 props:** model 264–183 · edges 2–0, +2.2 units
✅ Shabanov (MIN) u3.5 SOG · 87% → 2  
✅ Brandsegg-Nygård (DET) no goal · 82% → 0  
✅ Hryckowian (DAL) no goal · 81% → 0  
❌ Gridin (CGY) no goal · 81% → 1  
✅ Frost (CGY) no goal · 81% → 0  
✅ Josi (NSH) no goal · 81% → 0  
✅ Nichushkin (CBJ) no goal · 80% → 0  
✅ Goncalves (TBL) no goal · 80% → 0  
✅ Heineman (NYI) no goal · 80% → 0  
✅ Hyry (DAL) no goal · 79% → 0  
✅ Kakko (SEA) no goal · 79% → 0  
✅ Bourque (NSH) no goal · 79% → 0  
❌ Tavares (TOR) no goal · 78% → 1  
✅ Schenn (NYI) no goal · 78% → 0  
✅ Eklund (NYI) no goal · 78% → 0  
✅ Werenski (CBJ) no goal · 78% → 0  
✅ Neighbours (STL) no goal · 78% → 0  
✅ O'Reilly (TBL) no goal · 78% → 0  
❌ Roslovic (TOR) no goal · 78% → 1  
✅ Toffoli (SJS) no goal · 78% → 0  
✅ Coronato (CGY) no goal · 78% → 0  
✅ Dahlin (BUF) no goal · 77% → 0  
✅ Johnson (CBJ) no goal · 77% → 0  
✅ Kindel (PIT) no goal · 77% → 0  
✅ Marchment (SJS) no goal · 77% → 0  
✅ Hartman (MIN) no goal · 77% → 0  
❌ Benn (DAL) no goal · 77% → 1  
✅ Karlsson (VGK) no goal · 76% → 0  
✅ McMann (SEA) no goal · 76% → 0  
✅ Barzal (NYI) no goal · 76% → 0  
✅ Perfetti (WPG) no goal · 76% → 0  
✅ Marchessault (NSH) no goal · 76% → 0  
✅ Marchenko (TOR) no goal · 76% → 0  
✅ Connelly (VGK) no goal · 76% → 0  
✅ Perreault (NYR) no goal · 76% → 0  
✅ Vilardi (WPG) no goal · 75% → 0  
✅ Cirelli (TBL) no goal · 75% → 0  
✅ Gritsyuk (NJD) no goal · 75% → 0  
✅ Miller (NYR) no goal · 75% → 0  
✅ Nylander (TOR) no goal · 75% → 0  
❌ Hertl (VGK) no goal · 75% → 1  
❌ Doan (BUF) no goal · 75% → 1  
❌ Coyle (CBJ) no goal · 74% → 1  
✅ Holloway (STL) no goal · 74% → 0  
✅ Coleman (MIN) no goal · 74% → 0  
✅ Farabee (CGY) no goal · 74% → 0  
❌ Zacha (BOS) no goal · 74% → 1  
❌ Schaefer (NYI) no goal · 74% → 2  
❌ Knies (CBJ) no goal · 74% → 1  
✅ Slafkovský (MTL) no goal · 74% → 0  
✅ Finnie (DET) no goal · 74% → 0  
✅ Granlund (ANA) no goal · 74% → 0  
❌ Dorofeyev (NYR) no goal · 73% → 1  
✅ Marner (VGK) no goal · 73% → 0  
❌ Byfield (LAK) no goal · 73% → 1  
❌ Holmstrom (NYI) no goal · 73% → 1  
✅ Dobson (MTL) u0.5 ast · 73% → 0  
✅ McCann (SEA) no goal · 73% → 0  
❌ Peterka (BOS) no goal · 73% → 1  
✅ Brown (NJD) no goal · 73% → 0  
✅ Marchessault (NSH) u0.5 ast · 73% → 0  
❌ O'Reilly (NSH) no goal · 73% → 1  
✅ Novak (PIT) no goal · 72% → 0  
✅ Beniers (SEA) no goal · 72% → 0  
✅ Byfield (LAK) u0.5 ast · 72% → 0  
✅ Marner (VGK) u1.5 pts · 72% → 1  
✅ Hintz (DAL) no goal · 71% → 0  
✅ Nemec (CGY) u0.5 ast · 71% → 0  
✅ Farabee (CGY) u0.5 ast · 71% → 0  
✅ Point (TBL) no goal · 71% → 0  
✅ Crosby (PIT) no goal · 71% → 0  
❌ Coronato (CGY) u0.5 ast · 71% → 1  
❌ Kempe (LAK) no goal · 71% → 3  
✅ Geekie (BOS) no goal · 71% → 0  
❌ Laferriere (LAK) no goal · 71% → 1  
✅ Lafrenière (NYR) no goal · 71% → 0  
✅ Arvidsson (DET) no goal · 71% → 0  
✅ D'Astous (TBL) u0.5 ast · 71% → 0  
❌ Carlsson (ANA) no goal · 71% → 1  
✅ Copp (DET) u2.5 SOG · 71% → 2  
❌ Doan (BUF) u0.5 ast · 71% → 1  
❌ Johnston (DAL) u1.5 pts · 71% → 2  
❌ Panarin (LAK) no goal · 70% → 1  
❌ Benson (BUF) no goal · 70% → 1  
❌ Schenn (NYI) u0.5 ast · 70% → 1  
✅ Rust (PIT) no goal · 70% → 0  
❌ Zibanejad (NYR) no goal · 70% → 1  
❌ Eberle (SEA) no goal · 70% → 1  
✅ Thompson (BUF) u1.5 pts · 70% → 0  
✅ Scheifele (WPG) no goal · 70% → 0  
✅ Ek (MIN) no goal · 70% → 0  
✅ Eichel (VGK) no goal · 70% → 0  
✅ Pastrnak (BOS) u1.5 pts · 70% → 1  
✅ Hughes (MIN) u1.5 pts · 70% → 1  
✅ Finnie (DET) u0.5 ast · 70% → 0  
✅ Gridin (CGY) u0.5 ast · 69% → 0  
✅ Mittelstadt (BOS) u0.5 ast · 69% → 0  
❌ Raymond (DET) no goal · 69% → 1  
✅ Eichel (VGK) u1.5 pts · 69% → 0  
❌ Smith (SJS) no goal · 69% → 1  
❌ Perfetti (WPG) u0.5 ast · 69% → 1  
✅ Hertl (VGK) u0.5 ast · 69% → 0  
✅ Connelly (VGK) u0.5 ast · 69% → 0  
✅ Maccelli (NYI) u0.5 ast · 69% → 0  
❌ Larkin (MTL) no goal · 69% → 1  
✅ Novak (PIT) u0.5 ast · 69% → 0  
✅ Stone (VGK) no goal · 69% → 0  
✅ Cirelli (TBL) u0.5 ast · 68% → 0  
❌ Matthews (TOR) no goal · 68% → 1  
✅ Neighbours (STL) u0.5 ast · 68% → 0  
✅ Snuggerud (STL) u0.5 ast · 68% → 0  
✅ Snuggerud (STL) no goal · 68% → 0  
✅ Suzuki (MTL) no goal · 68% → 0  
❌ Coyle (CBJ) u0.5 ast · 68% → 1  
✅ Meier (NJD) no goal · 68% → 0  
✅ Meier (NJD) u0.5 ast · 68% → 0  
❌ Holmstrom (NYI) u0.5 ast · 67% → 1  
✅ Benn (DAL) u0.5 ast · 67% → 0  
✅ Pastrnak (BOS) no goal · 67% → 0  
❌ Clarke (LAK) u0.5 ast · 67% → 1  
✅ Hischier (NJD) no goal · 67% → 0  
✅ Dobson (MTL) u2.5 SOG · 67% → 2  
❌ Dunn (SEA) u0.5 ast · 67% → 1  
✅ Quinn (BUF) no goal · 66% → 0  
✅ Knies (CBJ) u0.5 ast · 66% → 0  
❌ Nylander (TOR) u0.5 ast · 66% → 1  
✅ Hughes (NJD) u1.5 pts · 66% → 1  
✅ Wennberg (SJS) u0.5 ast · 66% → 0  
✅ Faber (MIN) u0.5 ast · 66% → 0  
❌ Vilardi (WPG) u0.5 ast · 66% → 1  
✅ Robertson (DAL) u1.5 pts · 66% → 1  
✅ Sennecke (ANA) no goal · 66% → 0  
✅ Kaprizov (MIN) u1.5 pts · 66% → 1  
❌ Laferriere (LAK) u0.5 ast · 66% → 3  
✅ Marchenko (TOR) u0.5 ast · 66% → 0  
❌ Gauthier (ANA) u0.5 ast · 66% → 1  
✅ Geekie (BOS) u0.5 ast · 65% → 0  
✅ Caufield (MTL) u0.5 ast · 65% → 0  
✅ Copp (DET) u0.5 ast · 65% → 0  
❌ McCann (SEA) u0.5 ast · 65% → 1  
❌ DeBrincat (DET) no goal · 65% → 1  
✅ Forsberg (NSH) no goal · 65% → 0  
❌ Johnson (CBJ) u0.5 ast · 65% → 1  
✅ Broberg (STL) u0.5 ast · 65% → 0  
❌ Stephenson (SEA) u0.5 ast · 65% → 1  
❌ Harley (DAL) u0.5 ast · 65% → 2  
✅ Caufield (MTL) no goal · 64% → 0  
❌ Boldy (MIN) o0.5 pts · 64% → 0  
✅ Guentzel (TBL) o0.5 pts · 64% → 1  
✅ Rust (PIT) u0.5 ast · 64% → 0  
❌ Suzuki (MTL) o0.5 pts · 64% → 0  
✅ Montour (SEA) u0.5 ast · 64% → 0  
❌ Kempe (LAK) u0.5 ast · 64% → 2  
✅ Eberle (SEA) u0.5 ast · 64% → 0  
❌ Forsberg (NSH) o0.5 pts · 64% → 0  
✅ Connor (WPG) o0.5 pts · 63% → 1  
❌ Hughes (NJD) no goal · 63% → 1  
✅ Stamkos (NSH) no goal · 63% → 0  
✅ Evangelista (NJD) u0.5 ast · 63% → 0  
❌ Larkin (MTL) u0.5 ast · 63% → 1  
❌ McMann (SEA) o1.5 SOG · 63% → 1  
❌ Celebrini (SJS) u1.5 pts · 63% → 2  
✅ Gauthier (ANA) o0.5 pts · 63% → 3  
✅ Boldy (MIN) no goal · 63% → 0  
✅ Montour (SEA) o1.5 SOG · 62% → 3  
❌ Ek (MIN) u0.5 ast · 62% → 1  
❌ Smith (SJS) u0.5 ast · 62% → 1  
✅ Beniers (SEA) u0.5 ast · 62% → 0  
✅ Geekie (BOS) u2.5 SOG · 62% → 1  
✅ Quinn (BUF) u0.5 ast · 62% → 0  
❌ DeBrincat (DET) u0.5 ast · 62% → 1  
❌ Kindel (PIT) u2.5 SOG · 62% → 5  
✅ Slafkovský (MTL) u0.5 ast · 62% → 0  
✅ Stamkos (NSH) u0.5 ast · 62% → 0  
✅ Scheifele (WPG) o0.5 pts · 62% → 1  
✅ Peterka (BOS) u2.5 SOG · 62% → 2  
❌ Lafrenière (NYR) u0.5 ast · 62% → 1  
✅ Arvidsson (DET) u0.5 ast · 62% → 0  
✅ Coleman (MIN) u2.5 SOG · 62% → 1  
❌ Doan (BUF) u2.5 SOG · 62% → 3  
❌ Morrissey (WPG) u0.5 ast · 62% → 1  
✅ Benson (BUF) o0.5 pts · 62% → 1  
✅ Zacha (BOS) u0.5 ast · 62% → 0  
✅ Kucherov (TBL) no goal · 61% → 0  
❌ Guentzel (TBL) no goal · 61% → 1  
✅ Panarin (LAK) o0.5 pts · 61% → 4  
❌ Bratt (NJD) u0.5 ast · 61% → 1  
✅ Byfield (LAK) u2.5 SOG · 61% → 2  
❌ Hughes (NJD) u0.5 ast · 61% → 1  
❌ Hischier (NJD) u2.5 SOG · 61% → 4  
❌ Raddysh (TOR) u0.5 ast · 61% → 1  
✅ Raymond (DET) o0.5 pts · 61% → 2  
✅ Hischier (NJD) u0.5 ast · 61% → 0  
❌ Sennecke (ANA) o0.5 pts · 61% → 0  
✅ Hyry (DAL) u0.5 pts · 61% → 0  
❌ Matthews (TOR) u0.5 ast · 61% → 1  
❌ Celebrini (SJS) no goal · 61% → 1  
❌ Marchessault (NSH) o1.5 SOG · 61% → 0  
✅ Kucherov (TBL) u1.5 pts · 61% → 1  
✅ Zibanejad (NYR) u0.5 ast · 61% → 0  
✅ Holloway (STL) o1.5 SOG · 61% → 7  
✅ Carlsson (ANA) o0.5 pts · 60% → 1  
❌ Marchenko (TOR) o1.5 SOG · 60% → 0  
❌ Wolf (CGY) u25.5 saves · 60% → 31  
❌ Stamkos (NSH) o0.5 pts · 60% → 0  
✅ Goncalves (TBL) u0.5 pts · 60% → 0  
✅ Gritsyuk (NJD) u2.5 SOG · 60% → 1  
✅ Lafrenière (NYR) u2.5 SOG · 60% → 0  
❌ Connor (WPG) no goal · 60% → 1  
❌ Evangelista (NJD) o1.5 SOG · 60% → 1  
✅ Karlsson (PIT) u2.5 SOG · 60% → 1  
❌ Rust (PIT) u2.5 SOG · 60% → 3  
✅ Pastrnak (BOS) u3.5 SOG · 60% → 1  
❌ Hughes (MIN) o0.5 ast · 60% → 0  
❌ McCann (SEA) u2.5 SOG · 60% → 4  
❌ Johnston (DAL) no goal · 59% → 1  
✅ Scheifele (WPG) o1.5 SOG · 59% → 3  
✅ Coronato (CGY) o1.5 SOG · 59% → 4  
❌ Werenski (CBJ) u3.5 SOG · 59% → 4  
❌ Zibanejad (NYR) u2.5 SOG · 59% → 3  
✅ O'Reilly (NSH) o0.5 pts · 59% → 1  
❌ Robertson (DAL) no goal · 59% → 1  
❌ Thompson (BUF) u3.5 SOG · 59% → 5  
❌ Point (TBL) u2.5 SOG · 59% → 4  
✅ Dahlin (BUF) o0.5 pts · 59% → 2  
✅ Kucherov (TBL) o0.5 ast · 59% → 1  
✅ Suzuki (MTL) u2.5 SOG · 59% → 0  
❌ Marner (VGK) u2.5 SOG · 59% → 4  
✅ DeBrincat (DET) o0.5 pts · 59% → 2  
✅ Crosby (PIT) u2.5 SOG · 59% → 1  
❌ Snuggerud (STL) u2.5 SOG · 59% → 3  
❌ Smith (SJS) u2.5 SOG · 59% → 4  
❌ Farabee (CGY) o1.5 SOG · 59% → 0  
❌ Johnson (CBJ) o1.5 SOG · 59% → 1  
❌ Josi (NSH) o0.5 pts · 59% → 0  
❌ Stone (VGK) o0.5 pts · 59% → 0  
✅ Crosby (PIT) u0.5 ast · 59% → 0  
✅ Thompson (BUF) no goal · 59% → 0  
✅ Schaefer (NYI) o0.5 pts · 58% → 2  
❌ Crosby (PIT) o0.5 pts · 58% → 0  
✅ Stamkos (NSH) u2.5 SOG · 58% → 2  
❌ Granlund (ANA) o0.5 pts · 58% → 0  
✅ Connor (WPG) u0.5 ast · 58% → 0  
✅ Seider (DET) u2.5 SOG · 58% → 1  
❌ Hamilton (NJD) u2.5 SOG · 58% → 3  
❌ Hintz (DAL) o0.5 pts · 58% → 0  
❌ Raddysh (TOR) u2.5 SOG · 58% → 3  
❌ Hintz (DAL) o1.5 SOG · 58% → 1  
❌ Connelly (VGK) o1.5 SOG · 58% → 0  
✅ Backlund (CGY) o1.5 SOG · 58% → 2  
✅ Stone (VGK) u0.5 ast · 58% → 0  
❌ Barzal (NYI) o0.5 pts · 58% → 0  
❌ Hischier (NJD) o0.5 pts · 58% → 0  
❌ Point (TBL) o0.5 pts · 58% → 0  
❌ Quinn (BUF) o0.5 pts · 58% → 0  
✅ Point (TBL) u0.5 ast · 58% → 0  
✅ Oettinger (DAL) o21.5 saves · 58% → 23  
❌ Werenski (CBJ) o0.5 pts · 58% → 0  
✅ Heiskanen (DAL) o1.5 SOG · 58% → 6  
✅ Perfetti (WPG) o1.5 SOG · 58% → 2  
❌ Carlson (TBL) u0.5 ast · 58% → 1  
✅ Thompson (BUF) u0.5 ast · 58% → 0  
✅ Sennecke (ANA) u0.5 ast · 58% → 0  
✅ Carlson (TBL) u2.5 SOG · 58% → 2  
✅ Broberg (STL) u0.5 pts · 58% → 0  
❌ Gridin (CGY) u0.5 pts · 58% → 1  
✅ Beniers (SEA) o1.5 SOG · 57% → 3  
❌ Harley (DAL) u0.5 pts · 57% → 2  
❌ Thomas (STL) o0.5 pts · 57% → 0  
✅ Matthews (TOR) o0.5 pts · 57% → 2  
✅ Kaprizov (MIN) no goal · 57% → 0  
✅ Nylander (TOR) o1.5 SOG · 57% → 3  
✅ Finnie (DET) o1.5 SOG · 57% → 2  
✅ Carlsson (ANA) u2.5 SOG · 57% → 2  
❌ Bourque (NSH) o1.5 SOG · 57% → 0  
❌ Hughes (NJD) u3.5 SOG · 57% → 6  
✅ Dunn (SEA) o1.5 SOG · 57% → 2  
✅ Slafkovský (MTL) u2.5 SOG · 57% → 1  
❌ Caufield (MTL) o0.5 pts · 57% → 0  
✅ Hutson (MTL) o0.5 pts · 57% → 2  
✅ Hintz (DAL) u0.5 ast · 57% → 0  
✅ Miller (NYR) u0.5 ast · 57% → 0  
✅ Hartman (MIN) u0.5 pts · 57% → 0  
✅ Kucherov (TBL) u3.5 SOG · 57% → 3  
✅ Hughes (NJD) u2.5 SOG · 57% → 1  
✅ Zibanejad (NYR) o0.5 pts · 57% → 1  
✅ Benson (BUF) u2.5 SOG · 57% → 1  
❌ Dunn (SEA) u0.5 pts · 57% → 1  
✅ Coyle (CBJ) o1.5 SOG · 57% → 4  
❌ Miller (NYR) o0.5 pts · 57% → 0  
✅ Harley (DAL) o1.5 SOG · 57% → 2  
✅ Karlsson (VGK) o1.5 SOG · 57% → 4  
❌ Johnston (DAL) u0.5 ast · 57% → 1  
❌ McAvoy (BOS) u0.5 ast · 57% → 1  
✅ Guentzel (TBL) u0.5 ast · 56% → 0  
✅ Eberle (SEA) o1.5 SOG · 56% → 2  
✅ Marchessault (NSH) u0.5 pts · 56% → 0  
✅ Forsberg (NSH) o2.5 SOG · 56% → 4  
✅ Maccelli (NYI) u0.5 pts · 56% → 0  
✅ Barzal (NYI) u2.5 SOG · 56% → 1  
❌ Coronato (CGY) u0.5 pts · 56% → 1  
❌ LaCombe (ANA) o0.5 pts · 56% → 0  
❌ Hofer (STL) u26.5 saves · 56% → 29  
❌ Wallstedt (MIN) o22.5 saves · 56% → 12  
❌ Meier (NJD) o2.5 SOG · 56% → 2  
✅ Granlund (ANA) u0.5 ast · 56% → 0  
❌ Granlund (ANA) o1.5 SOG · 56% → 0  
❌ Hertl (VGK) o1.5 SOG · 56% → 1  
✅ Smith (SJS) o0.5 pts · 55% → 2  
✅ Celebrini (SJS) o0.5 ast · 55% → 1  
✅ Boldy (MIN) u3.5 SOG · 55% → 3  
✅ Coleman (MIN) u0.5 pts · 55% → 0  
✅ Morrissey (WPG) o1.5 SOG · 55% → 6  
✅ Larkin (MTL) o0.5 pts · 55% → 2  
❌ Seider (DET) u0.5 ast · 55% → 1  
❌ Hughes (MIN) u2.5 SOG · 55% → 3  
✅ Ek (MIN) o0.5 pts · 55% → 1  
❌ Quinn (BUF) o2.5 SOG · 55% → 0  
❌ Schaefer (NYI) u3.5 SOG · 55% → 7  
❌ Heineman (NYI) o1.5 SOG · 55% → 0  
✅ Schaefer (NYI) u0.5 ast · 55% → 0  
✅ Forsberg (NSH) u0.5 ast · 55% → 0  
✅ Barzal (NYI) u0.5 ast · 55% → 0  
✅ Fowler (MTL) u24.5 saves · 55% → 24  
✅ Lafrenière (NYR) o0.5 pts · 55% → 1  
✅ Mittelstadt (BOS) u0.5 pts · 55% → 0  
✅ Carlsson (ANA) u0.5 ast · 55% → 0  
❌ Heiskanen (DAL) u0.5 ast · 55% → 1  
✅ Novak (PIT) o1.5 SOG · 55% → 2  
✅ O'Reilly (NSH) u0.5 ast · 55% → 0  
✅ Matthews (TOR) o2.5 SOG · 54% → 5  
❌ Arvidsson (DET) o0.5 pts · 54% → 0  
❌ Connor (WPG) u3.5 SOG · 54% → 4  
❌ Byfield (LAK) u0.5 pts · 54% → 1  
✅ Toffoli (SJS) o1.5 SOG · 54% → 2  
❌ Raymond (DET) u0.5 ast · 54% → 1  
✅ O'Reilly (NSH) o1.5 SOG · 54% → 3  
❌ Stephenson (SEA) u0.5 pts · 54% → 2  
✅ Karlsson (PIT) o0.5 pts · 54% → 1  
✅ Hellebuyck (NJD) u23.5 saves · 54% → 17  
✅ Eberle (SEA) o0.5 pts · 54% → 1  
✅ Benson (BUF) u0.5 ast · 54% → 0  
❌ Raymond (DET) u2.5 SOG · 54% → 6  
❌ Fox (NYR) o0.5 pts · 54% → 0  
❌ Johnston (DAL) o2.5 SOG · 54% → 2  
✅ Farabee (CGY) u0.5 pts · 54% → 0  
❌ D'Astous (TBL) u1.5 SOG · 54% → 2  
✅ Holmstrom (NYI) o1.5 SOG · 54% → 4  
❌ Solberg (ANA) o1.5 SOG · 54% → 1  
✅ Dorofeyev (NYR) u2.5 SOG · 54% → 2  
❌ Rust (PIT) o0.5 pts · 54% → 0  
✅ Zacha (BOS) o0.5 pts · 54% → 1  
❌ Perfetti (WPG) u0.5 pts · 54% → 1  
✅ Neighbours (STL) u0.5 pts · 54% → 0  
❌ Beniers (SEA) o0.5 pts · 54% → 0  
✅ Dahlin (BUF) u2.5 SOG · 54% → 1  
✅ Robertson (DAL) u3.5 SOG · 54% → 2  
❌ Slafkovský (MTL) o0.5 pts · 54% → 0  
✅ Kempe (LAK) o0.5 pts · 54% → 5  
✅ Thomas (STL) u0.5 ast · 54% → 0  
❌ Morrissey (WPG) u0.5 pts · 54% → 1  
❌ Doan (BUF) u0.5 pts · 54% → 2  
❌ Gauthier (ANA) no goal · 54% → 2  
✅ McTavish (STL) o1.5 SOG · 54% → 4  
❌ Panarin (LAK) u0.5 ast · 54% → 3  
✅ Heiskanen (DAL) o0.5 pts · 54% → 1  
✅ Celebrini (SJS) u3.5 SOG · 54% → 2  
❌ Raddysh (TOR) u0.5 pts · 54% → 1  
❌ Hagens (BOS) o1.5 SOG · 53% → 0  
❌ Karlsson (PIT) u0.5 ast · 53% → 1  
✅ Panarin (LAK) u2.5 SOG · 53% → 1  
❌ Kaprizov (MIN) o2.5 SOG · 53% → 1  
❌ Hughes (NJD) o0.5 ast · 53% → 0  
❌ Hertl (VGK) u0.5 pts · 53% → 1  
✅ Connelly (VGK) u0.5 pts · 53% → 0  
✅ Vasilevskiy (TBL) o20.5 saves · 53% → 31  
❌ Hutson (MTL) o1.5 SOG · 53% → 1  
✅ Ek (MIN) o2.5 SOG · 53% → 4  
❌ Copp (DET) u0.5 pts · 53% → 1  
❌ Meier (NJD) o0.5 pts · 53% → 0  
❌ Geekie (BOS) o0.5 pts · 53% → 0  
❌ Eichel (VGK) o2.5 SOG · 53% → 2  
✅ Boldy (MIN) u0.5 ast · 53% → 0  
❌ Hyry (DAL) o1.5 SOG · 53% → 1  
✅ DeBrincat (DET) u3.5 SOG · 53% → 2  
✅ Guentzel (TBL) o2.5 SOG · 53% → 3  
❌ Snuggerud (STL) o0.5 pts · 52% → 0  
❌ Zacha (BOS) o1.5 SOG · 52% → 1  
❌ Benn (DAL) u0.5 pts · 52% → 1  
❌ LaCombe (ANA) o0.5 ast · 52% → 0  
✅ Kakko (SEA) u0.5 pts · 52% → 0  
❌ Skinner (WPG) u25.5 saves · 52% → 29  
✅ Ellis (BUF) o23.5 saves · 52% → 30  
❌ Murashov (PIT) o22.5 saves · 52% → 17  
❌ Scheifele (WPG) u0.5 ast · 52% → 1  
✅ Montour (SEA) u0.5 pts · 52% → 0  
❌ Greaves (CBJ) o23.5 saves · 52% → 17  
❌ Eichel (VGK) o0.5 ast · 52% → 0  
❌ Nylander (TOR) u0.5 pts · 52% → 1  
❌ Varlamov (NYI) o23.5 saves · 52% → 17  
✅ Finnie (DET) u0.5 pts · 52% → 0  
✅ Cirelli (TBL) u0.5 pts · 52% → 0  
✅ Bratt (NJD) o0.5 pts · 52% → 1  
✅ Grubauer (SEA) u25.5 saves · 52% → 17  
✅ Postava (DET) u22.5 saves · 51% → 21  
✅ Pastrnak (BOS) o0.5 ast · 51% → 1  
✅ Gauthier (ANA) o3.5 SOG · 51% → 4  
✅ Werenski (CBJ) u0.5 ast · 51% → 0  
✅ Marner (VGK) o0.5 ast · 51% → 1  
✅ Fox (NYR) u0.5 ast · 51% → 0  
❌ Benn (DAL) u1.5 SOG · 51% → 3  
✅ Suzuki (MTL) u0.5 ast · 51% → 0  
❌ Kempe (LAK) u2.5 SOG · 51% → 4  
❌ Coyle (CBJ) u0.5 pts · 51% → 2  
✅ Laferriere (LAK) o0.5 pts · 51% → 4  
✅ Crozier (TBL) u1.5 SOG · 51% → 1  
❌ Husso (ANA) u22.5 saves · 51% → 23  
❌ Forsberg (LAK) u25.5 saves · 51% → 28  
✅ McCann (SEA) o0.5 pts · 51% → 1  
✅ Novak (PIT) u0.5 pts · 51% → 0  
✅ Knies (CBJ) o0.5 pts · 51% → 1  
✅ Korpisalo (NYR) u25.5 saves · 51% → 24  
❌ Larkin (MTL) u2.5 SOG · 51% → 4  
✅ Marchenko (TOR) u0.5 pts · 51% → 0  
❌ Caufield (MTL) o2.5 SOG · 51% → 1  
❌ Hart (VGK) u23.5 saves · 51% → 27  
✅ Josi (NSH) o2.5 SOG · 51% → 4  
✅ McAvoy (BOS) u1.5 SOG · 51% → 1  
❌ Dahlin (BUF) u0.5 ast · 51% → 2  
✅ Mikheyev (TBL) o1.5 SOG · 51% → 2  
❌ Johnson (CBJ) u0.5 pts · 51% → 1  
❌ Holmstrom (NYI) u0.5 pts · 51% → 2  
✅ Sennecke (ANA) o2.5 SOG · 51% → 4  
✅ McAvoy (BOS) o0.5 pts · 51% → 1  
❌ Kaprizov (MIN) u0.5 ast · 51% → 1  
✅ Hutson (MTL) o0.5 ast · 50% → 2  
✅ Laferriere (LAK) o2.5 SOG · 50% → 3  
✅ Josi (NSH) u0.5 ast · 50% → 0  
✅ Carlson (TBL) o0.5 pts · 50% → 1  
❌ Arvidsson (DET) o2.5 SOG · 50% → 1  
❌ Vilardi (WPG) u0.5 pts · 50% → 1  
✅ Seider (DET) o0.5 pts · 50% → 1  
❌ Robertson (DAL) o0.5 ast · 50% → 0  
✅ Hughes (NJD) o0.5 pts · 50% → 1  
✅ Brown (NJD) u0.5 pts · 50% → 0  
❌ Saros (NSH) u23.5 saves · 50% → 37  
❌ Peterka (BOS) u0.5 pts · 50% → 1  

### NHL game lines
_197 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      99 | 48%              |
| spread |      49 | 67%              |
| total  |      49 | 53%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       98 |     0.655  |     38 |    -0.4 | -1.1%     |
| since it started | shadow    |       98 |     0.6518 |      8 |     0.2 | +2.9%     |
| all logged lines | live      |       98 |     0.655  |     38 |    -0.4 | -1.1%     |
| all logged lines | shadow    |       98 |     0.6518 |      8 |     0.2 | +2.9%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_goalie`:** NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, and each team's goals scale by the opposing goalie's save rate (live ignores goalies) · started 2026-12-18

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      120 |     0.6796 |     38 |     1.8 | +4.8%     |
| since it started | shadow    |      120 |     0.6979 |     37 |    -6.5 | -17.7%    |
| all logged lines | live      |      120 |     0.6796 |     38 |     1.8 | +4.8%     |
| all logged lines | shadow    |      120 |     0.6979 |     37 |    -6.5 | -17.7%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_defense`:** NHL game lines counting team defense: expected goals from our skaters, the team's recent scoring and the goals its opponent has been allowing (live barely sees defense) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       32 |     0.7016 |      9 |     1.1 | +11.9%    |
| since it started | shadow    |       32 |     0.6885 |      5 |     2   | +39.6%    |
| all logged lines | live      |       32 |     0.7016 |      9 |     1.1 | +11.9%    |
| all logged lines | shadow    |       32 |     0.6885 |      5 |     2   | +39.6%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_xg`:** NHL game lines counting team defense AND shot quality: how good the 5-on-5 chances each team creates and allows have been (built from MoneyPuck.com data) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       32 |     0.7016 |      9 |     1.1 | +11.9%    |
| since it started | shadow    |       32 |     0.6758 |      2 |     0.7 | +34.0%    |
| all logged lines | live      |       32 |     0.7016 |      9 |     1.1 | +11.9%    |
| all logged lines | shadow    |       32 |     0.6758 |      2 |     0.7 | +34.0%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
