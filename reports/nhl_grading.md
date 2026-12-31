## NHL grading: one page

### Projections vs. box scores
_Skaters who played, goalies who started. avg miss: lower is better. Goals, assists and points are small whole numbers, so their ranges can't land right on 80% / 90%._

| stat          |   players |   avg_projected |   avg_actual |   avg_miss | inside_80   | inside_90   |
|:--------------|----------:|----------------:|-------------:|-----------:|:------------|:------------|
| Shots on goal |      3029 |            1.55 |         1.59 |       1.01 | 94%         | 97%         |
| Goals         |      3029 |            0.18 |         0.17 |       0.27 | 97%         | 98%         |
| Assists       |      3029 |            0.3  |         0.28 |       0.41 | 97%         | 98%         |
| Points        |      3029 |            0.48 |         0.45 |       0.53 | 97%         | 98%         |
| Saves         |       170 |           23.77 |        24.45 |       5.53 | 84%         | 91%         |

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-26) | 15 | 7–8 | -0.0 | -0.3% |
|   · props | 2 | 0–2 | -2.0 | -100.0% |
|   · game lines | 13 | 7–6 | +2.0 | +15.1% |
| All graded | 100 | 53–47 | +5.3 | +5.3% |
|   · props | 21 | 10–11 | -2.9 | -13.8% |
|   · game lines | 79 | 43–36 | +8.2 | +10.4% |
| ⚠️ EV over +30% (not in totals) | 4 | 2–2 | +1.0 | +26.0% |

### 🧪 Shadow tests
- `game_market50`: ahead of live after 120 lines (error 0.662 vs 0.666 live)
- `nhl_goalie`: behind live after 156 lines (error 0.697 vs 0.682 live)
- `nhl_defense`: ahead of live after 76 lines (error 0.677 vs 0.691 live)
- `nhl_xg`: ahead of live after 76 lines (error 0.673 vs 0.691 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### NHL props
_2389 graded · 38 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |     105 | 46%        |
| ('assists', '55–60%') |     111 | 64%        |
| ('assists', '60%+')   |     371 | 64%        |
| ('goals', '<55%')     |       5 | 20%        |
| ('goals', '55–60%')   |      12 | 58%        |
| ('goals', '60%+')     |     557 | 71%        |
| ('points', '<55%')    |     296 | 50%        |
| ('points', '55–60%')  |     171 | 61%        |
| ('points', '60%+')    |     117 | 76%        |
| ('saves', '<55%')     |      49 | 57%        |
| ('saves', '55–60%')   |      16 | 56%        |
| ('saves', '60%+')     |       8 | 25%        |
| ('sog', '<55%')       |     187 | 58%        |
| ('sog', '55–60%')     |     266 | 57%        |
| ('sog', '60%+')       |     118 | 59%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     21 | 48%   |    -2.9 | -13.8%    |
| Model alone             |    357 | 53%   |   -11.9 | -3.3%     |

**Sat Dec 26 props:** model 261–175 · edges 0–2, -2.0 units
✅ Josi (NSH) no goal · 82% → 0  
❌ Maccelli (NYI) no goal · 81% → 1  
✅ Kreider (MTL) no goal · 81% → 0  
✅ Heineman (NYI) no goal · 80% → 0  
✅ Lee (UTA) no goal · 80% → 0  
❌ Bourque (NSH) no goal · 80% → 1  
✅ Dahlin (BUF) no goal · 79% → 0  
✅ Barbashev (VGK) no goal · 79% → 0  
✅ Ohgren (VAN) no goal · 79% → 0  
✅ Newhook (MTL) no goal · 78% → 0  
✅ Huberdeau (CGY) no goal · 78% → 0  
✅ Shabanov (MIN) no goal · 78% → 0  
❌ Minten (BOS) no goal · 78% → 1  
✅ Dubois (WSH) no goal · 78% → 0  
❌ Johnson (CBJ) no goal · 78% → 2  
✅ Perfetti (WPG) no goal · 78% → 0  
✅ Barzal (NYI) no goal · 77% → 0  
✅ Frost (CGY) no goal · 77% → 0  
✅ Wilson (WSH) no goal · 77% → 0  
✅ Marchessault (NSH) no goal · 77% → 0  
❌ Toffoli (SJS) no goal · 77% → 1  
✅ Hartman (MIN) no goal · 77% → 0  
✅ Sharangovich (CGY) no goal · 77% → 0  
✅ Gridin (CGY) no goal · 77% → 0  
✅ Finnie (DET) no goal · 77% → 0  
✅ Novak (PIT) no goal · 76% → 0  
✅ Tavares (TOR) no goal · 76% → 0  
✅ Lekkerimäki (VAN) no goal · 76% → 0  
✅ Marchenko (TOR) no goal · 75% → 0  
✅ Barkov (FLA) no goal · 75% → 0  
✅ Coyle (CBJ) no goal · 75% → 0  
✅ Coronato (CGY) no goal · 75% → 0  
✅ Rossi (VAN) no goal · 75% → 0  
❌ Gritsyuk (NJD) no goal · 75% → 1  
✅ Bennett (FLA) no goal · 75% → 0  
❌ Doan (BUF) no goal · 75% → 2  
✅ Keller (UTA) no goal · 75% → 0  
✅ Hutson (WSH) no goal · 75% → 0  
✅ Coleman (MIN) no goal · 74% → 0  
✅ Slafkovský (MTL) no goal · 74% → 0  
✅ Crosby (PIT) no goal · 74% → 0  
✅ Nylander (TOR) no goal · 74% → 0  
✅ Point (TBL) no goal · 74% → 0  
✅ Tkachuk (FLA) no goal · 74% → 0  
❌ Stankoven (CAR) no goal · 74% → 1  
✅ Connelly (VGK) no goal · 74% → 0  
✅ Rust (PIT) no goal · 74% → 0  
❌ Ehlers (CAR) no goal · 73% → 1  
❌ Karlsson (VGK) no goal · 73% → 1  
❌ Boeser (VAN) no goal · 73% → 1  
✅ Schaefer (NYI) no goal · 73% → 0  
✅ O'Reilly (NSH) no goal · 73% → 0  
❌ Zacha (BOS) no goal · 73% → 2  
❌ Holmstrom (NYI) no goal · 73% → 1  
❌ Verhaeghe (FLA) no goal · 73% → 1  
✅ Finnie (DET) u0.5 ast · 73% → 0  
✅ Peterka (BOS) no goal · 72% → 0  
✅ Knies (CBJ) no goal · 72% → 0  
✅ McKenna (TOR) u0.5 ast · 72% → 0  
✅ Schmaltz (UTA) no goal · 72% → 0  
✅ Brown (NJD) no goal · 71% → 0  
✅ Marner (VGK) no goal · 71% → 0  
✅ Byfield (LAK) no goal · 71% → 0  
✅ Hertl (VGK) no goal · 71% → 0  
❌ Jarvis (CAR) no goal · 71% → 1  
✅ Raymond (DET) no goal · 71% → 0  
✅ Ohgren (VAN) u0.5 ast · 71% → 0  
✅ Benson (BUF) no goal · 71% → 0  
✅ Leonard (WSH) no goal · 71% → 0  
❌ Smith (SJS) no goal · 70% → 1  
✅ Scheifele (WPG) no goal · 70% → 0  
❌ Byfield (LAK) u0.5 ast · 70% → 1  
❌ Mittelstadt (BOS) u0.5 ast · 70% → 1  
✅ Hartman (MIN) u0.5 ast · 70% → 0  
✅ Ek (MIN) no goal · 70% → 0  
✅ Schenn (NYI) u0.5 ast · 70% → 0  
✅ Geekie (BOS) no goal · 70% → 0  
✅ Hughes (MIN) u1.5 pts · 69% → 1  
✅ Farabee (CGY) no goal · 69% → 0  
✅ Guenther (UTA) no goal · 69% → 0  
❌ Sandin (WSH) u0.5 ast · 69% → 1  
❌ Tkachuk (FLA) no goal · 69% → 1  
❌ Perfetti (WPG) u0.5 ast · 69% → 1  
✅ Quinn (BUF) no goal · 69% → 0  
✅ Larkin (MTL) no goal · 69% → 0  
✅ Boldy (MIN) u1.5 pts · 69% → 1  
✅ Meier (NJD) no goal · 69% → 0  
✅ Laferriere (LAK) no goal · 69% → 0  
❌ Blake (CAR) no goal · 69% → 1  
✅ Panarin (LAK) no goal · 69% → 0  
❌ Nemec (CGY) u0.5 ast · 68% → 1  
✅ Orlov (SJS) u0.5 ast · 68% → 0  
❌ Eichel (VGK) no goal · 68% → 1  
❌ Pastrnak (BOS) u1.5 pts · 68% → 2  
✅ Brown (NJD) u0.5 ast · 68% → 0  
❌ Frost (CGY) u0.5 ast · 68% → 1  
✅ Huberdeau (CGY) u0.5 ast · 68% → 0  
✅ Copp (DET) u0.5 ast · 68% → 0  
✅ Hamilton (NJD) u0.5 ast · 68% → 0  
❌ Hertl (VGK) u0.5 ast · 68% → 1  
✅ DeBrincat (DET) no goal · 68% → 0  
✅ Holmstrom (NYI) u0.5 ast · 68% → 0  
❌ Suzuki (MTL) no goal · 67% → 1  
❌ Svechnikov (CAR) no goal · 67% → 1  
❌ Wennberg (SJS) u0.5 ast · 67% → 2  
✅ Eichel (VGK) u1.5 pts · 67% → 1  
❌ Connelly (VGK) u0.5 ast · 67% → 1  
❌ Protas (WSH) u0.5 ast · 67% → 1  
✅ Hughes (NJD) u1.5 pts · 67% → 0  
❌ Nylander (TOR) u0.5 ast · 67% → 1  
✅ Leonard (WSH) u0.5 ast · 67% → 0  
❌ Reinhart (FLA) no goal · 67% → 1  
❌ Faber (MIN) u0.5 ast · 67% → 1  
✅ Pastrnak (BOS) no goal · 67% → 0  
✅ Peterka (BOS) u0.5 ast · 67% → 0  
✅ Farabee (CGY) u0.5 ast · 67% → 0  
❌ Kempe (LAK) no goal · 67% → 2  
✅ Stankoven (CAR) u0.5 ast · 67% → 0  
✅ Tuch (WSH) u0.5 ast · 67% → 0  
❌ Forsberg (NSH) no goal · 66% → 1  
❌ Rossi (VAN) u0.5 ast · 66% → 1  
✅ Stone (VGK) no goal · 66% → 0  
✅ Hischier (NJD) no goal · 66% → 0  
✅ Aho (CAR) u1.5 pts · 66% → 1  
❌ Barbashev (VGK) u0.5 ast · 66% → 1  
❌ Dubois (WSH) u0.5 ast · 66% → 2  
✅ Johnson (CBJ) u0.5 ast · 66% → 0  
✅ Celebrini (SJS) u1.5 pts · 66% → 1  
✅ Cooley (UTA) no goal · 66% → 0  
❌ Tuch (WSH) no goal · 66% → 3  
✅ Marner (VGK) o0.5 pts · 66% → 1  
❌ Coronato (CGY) u0.5 ast · 65% → 1  
❌ Matthews (TOR) no goal · 65% → 1  
✅ Guenther (UTA) u0.5 ast · 65% → 0  
❌ DeBrincat (DET) u0.5 ast · 65% → 1  
❌ Caufield (MTL) u0.5 ast · 65% → 1  
❌ Strome (WSH) u0.5 ast · 65% → 2  
❌ Larkin (MTL) u0.5 ast · 65% → 1  
✅ Suzuki (MTL) o0.5 pts · 65% → 2  
✅ Panarin (LAK) o0.5 pts · 65% → 2  
❌ Marchenko (TOR) u0.5 ast · 65% → 1  
✅ Kucherov (TBL) u1.5 pts · 64% → 1  
✅ Clarke (LAK) u0.5 ast · 64% → 0  
✅ Coyle (CBJ) u2.5 SOG · 64% → 0  
✅ Smith (SJS) u0.5 ast · 64% → 0  
✅ Caufield (MTL) no goal · 64% → 0  
✅ Svechnikov (CAR) u0.5 ast · 64% → 0  
✅ Kucherov (TBL) no goal · 64% → 0  
❌ Boeser (VAN) u2.5 SOG · 64% → 3  
✅ Kaprizov (MIN) u1.5 pts · 64% → 1  
❌ Gridin (CGY) u0.5 ast · 64% → 1  
✅ Stamkos (NSH) no goal · 64% → 0  
✅ Guentzel (TBL) no goal · 64% → 0  
❌ Geekie (BOS) u0.5 ast · 64% → 1  
✅ Stamkos (NSH) u0.5 ast · 64% → 0  
❌ Laferriere (LAK) u0.5 ast · 64% → 1  
✅ Rust (PIT) u2.5 SOG · 64% → 2  
✅ Hughes (NJD) no goal · 63% → 0  
✅ Celebrini (SJS) no goal · 63% → 0  
❌ Scheifele (WPG) o0.5 pts · 63% → 0  
✅ Hischier (NJD) u0.5 ast · 63% → 0  
✅ Schmaltz (UTA) u0.5 ast · 63% → 0  
✅ Crosby (PIT) u0.5 ast · 63% → 0  
❌ Boldy (MIN) no goal · 63% → 1  
❌ Carlson (TBL) u2.5 SOG · 63% → 5  
✅ Reinhart (FLA) u0.5 ast · 63% → 0  
✅ Tkachuk (FLA) u0.5 ast · 63% → 0  
✅ Quinn (BUF) u0.5 ast · 63% → 0  
✅ Point (TBL) u0.5 ast · 62% → 0  
❌ Stone (VGK) o0.5 pts · 62% → 0  
❌ Bratt (NJD) u0.5 ast · 62% → 1  
✅ Connor (WPG) o0.5 pts · 62% → 1  
✅ Verhaeghe (FLA) o1.5 SOG · 62% → 6  
✅ Hughes (NJD) u0.5 ast · 62% → 0  
✅ Thompson (BUF) o0.5 pts · 62% → 4  
❌ Keller (UTA) o0.5 pts · 62% → 0  
❌ Point (TBL) o1.5 SOG · 62% → 0  
✅ Aho (CAR) no goal · 62% → 0  
❌ Coleman (MIN) u2.5 SOG · 62% → 3  
✅ Forsberg (NSH) o0.5 pts · 62% → 1  
✅ Zacha (BOS) u0.5 ast · 62% → 0  
✅ Hartman (MIN) u2.5 SOG · 62% → 1  
✅ Schmaltz (UTA) u2.5 SOG · 62% → 0  
✅ Connor (WPG) no goal · 61% → 0  
✅ Gridin (CGY) u2.5 SOG · 61% → 0  
✅ Morrissey (WPG) u0.5 ast · 61% → 0  
✅ Seider (DET) u2.5 SOG · 61% → 0  
✅ Ek (MIN) u0.5 ast · 61% → 0  
❌ Gritsyuk (NJD) u2.5 SOG · 61% → 4  
✅ Karlsson (VGK) o1.5 SOG · 61% → 3  
✅ Marchenko (TOR) o1.5 SOG · 61% → 3  
❌ Tkachuk (FLA) u3.5 SOG · 61% → 7  
❌ Thompson (BUF) no goal · 61% → 2  
✅ Guentzel (TBL) o0.5 pts · 61% → 1  
✅ Carlson (TBL) u0.5 ast · 61% → 0  
✅ Kempe (LAK) u0.5 ast · 61% → 0  
❌ Ehlers (CAR) u0.5 ast · 61% → 1  
❌ Thompson (BUF) u3.5 SOG · 61% → 6  
✅ Smith (SJS) u2.5 SOG · 60% → 2  
✅ Hertl (VGK) u2.5 SOG · 60% → 1  
❌ Jarvis (CAR) u0.5 ast · 60% → 1  
❌ Stamkos (NSH) u2.5 SOG · 60% → 5  
✅ Pastrnak (BOS) u3.5 SOG · 60% → 3  
✅ Boeser (VAN) u0.5 ast · 60% → 0  
❌ Peterka (BOS) u2.5 SOG · 60% → 4  
❌ Connor (WPG) u0.5 ast · 60% → 1  
❌ Hughes (MIN) o0.5 ast · 60% → 0  
✅ Byfield (LAK) u2.5 SOG · 60% → 2  
❌ Thompson (BUF) u0.5 ast · 60% → 2  
❌ Doan (BUF) u2.5 SOG · 60% → 5  
✅ Matthews (TOR) o0.5 pts · 60% → 1  
✅ Bennett (FLA) u2.5 SOG · 60% → 2  
❌ Nemec (CGY) u0.5 pts · 60% → 2  
✅ Dahlin (BUF) o0.5 pts · 60% → 1  
✅ Geekie (BOS) u2.5 SOG · 60% → 1  
✅ Hischier (NJD) u2.5 SOG · 60% → 0  
✅ Faber (MIN) u2.5 SOG · 60% → 1  
✅ Benson (BUF) o0.5 pts · 60% → 1  
❌ Guentzel (TBL) u0.5 ast · 60% → 1  
✅ Cooley (UTA) u0.5 ast · 59% → 0  
❌ Barzal (NYI) u2.5 SOG · 59% → 3  
❌ Eichel (VGK) u3.5 SOG · 59% → 4  
❌ Jones (FLA) u0.5 ast · 59% → 1  
❌ Cooley (UTA) o0.5 pts · 59% → 0  
✅ Blake (CAR) u0.5 ast · 59% → 0  
❌ DeBrincat (DET) u3.5 SOG · 59% → 6  
✅ Karlsson (PIT) u0.5 ast · 59% → 0  
❌ Hutson (WSH) u0.5 ast · 59% → 1  
❌ Matthews (TOR) u3.5 SOG · 59% → 4  
✅ Tkachuk (FLA) o0.5 pts · 59% → 3  
✅ Matthews (TOR) u0.5 ast · 59% → 0  
✅ Connor (WPG) o2.5 SOG · 59% → 4  
❌ O'Reilly (NSH) o0.5 pts · 59% → 0  
❌ Suzuki (MTL) u2.5 SOG · 59% → 3  
✅ Slafkovský (MTL) u0.5 ast · 59% → 0  
✅ Raymond (DET) u2.5 SOG · 59% → 1  
✅ Celebrini (SJS) o2.5 SOG · 59% → 4  
✅ Barkov (FLA) o0.5 pts · 59% → 1  
❌ Crosby (PIT) o1.5 SOG · 59% → 1  
❌ Stamkos (NSH) o0.5 pts · 59% → 0  
✅ Nylander (TOR) o1.5 SOG · 58% → 5  
❌ Gostisbehere (CAR) u0.5 ast · 58% → 1  
✅ Blake (CAR) o0.5 pts · 58% → 1  
✅ Saros (NSH) u25.5 saves · 58% → 17  
✅ Hughes (NJD) u2.5 SOG · 58% → 1  
❌ Josi (NSH) o0.5 pts · 58% → 0  
❌ Connelly (VGK) u2.5 SOG · 58% → 3  
✅ Kempe (LAK) o0.5 pts · 58% → 2  
✅ Dahlin (BUF) u2.5 SOG · 58% → 1  
✅ Caufield (MTL) o0.5 pts · 58% → 1  
✅ Raymond (DET) u0.5 ast · 58% → 0  
✅ Reinhart (FLA) o0.5 pts · 58% → 1  
✅ Marchessault (NSH) u0.5 pts · 58% → 0  
✅ Kaprizov (MIN) no goal · 58% → 0  
✅ Raddysh (TOR) u0.5 ast · 58% → 0  
❌ Backlund (CGY) u2.5 SOG · 58% → 3  
✅ Hronek (VAN) u0.5 ast · 58% → 0  
❌ Ehlers (CAR) u2.5 SOG · 58% → 3  
✅ Schaefer (NYI) o0.5 pts · 57% → 1  
❌ Scheifele (WPG) o1.5 SOG · 57% → 1  
✅ Marchessault (NSH) o1.5 SOG · 57% → 4  
❌ Tkachuk (FLA) u2.5 SOG · 57% → 4  
✅ Protas (WSH) o1.5 SOG · 57% → 4  
❌ Cooley (UTA) o1.5 SOG · 57% → 1  
❌ Roslovic (TOR) o1.5 SOG · 57% → 1  
✅ Keller (UTA) u2.5 SOG · 57% → 1  
❌ Ovechkin (WSH) o1.5 SOG · 57% → 1  
✅ Stone (VGK) u0.5 ast · 57% → 0  
✅ Seider (DET) u0.5 ast · 57% → 0  
✅ Hutson (WSH) u2.5 SOG · 57% → 0  
✅ Sergachev (UTA) o1.5 SOG · 57% → 2  
❌ Stone (VGK) o1.5 SOG · 57% → 0  
❌ Barzal (NYI) u0.5 ast · 57% → 1  
❌ Tavares (TOR) o1.5 SOG · 57% → 1  
✅ Hutson (MTL) o0.5 pts · 57% → 2  
❌ Raymond (DET) o0.5 pts · 57% → 0  
❌ Schaefer (NYI) u0.5 ast · 57% → 1  
✅ Sergachev (UTA) u0.5 ast · 57% → 0  
✅ Schaefer (NYI) u3.5 SOG · 57% → 3  
❌ Hischier (NJD) o0.5 pts · 57% → 0  
✅ Slafkovský (MTL) u2.5 SOG · 57% → 2  
✅ Farabee (CGY) u2.5 SOG · 57% → 0  
✅ Svechnikov (CAR) o0.5 pts · 57% → 1  
✅ Barzal (NYI) o0.5 pts · 56% → 1  
✅ Finnie (DET) u0.5 pts · 56% → 0  
✅ Ohgren (VAN) u0.5 pts · 56% → 0  
✅ Werenski (CBJ) o2.5 SOG · 56% → 3  
✅ Hutson (WSH) o0.5 pts · 56% → 1  
✅ Tkachuk (FLA) o0.5 pts · 56% → 1  
✅ Johnson (CBJ) o1.5 SOG · 56% → 4  
✅ Werenski (CBJ) o0.5 pts · 56% → 1  
✅ Schenn (NYI) u0.5 pts · 56% → 0  
✅ Hughes (NJD) u3.5 SOG · 56% → 1  
❌ Hall (CAR) o1.5 SOG · 56% → 1  
✅ Laferriere (LAK) o0.5 pts · 56% → 1  
❌ Coronato (CGY) u2.5 SOG · 56% → 3  
✅ Morrissey (WPG) o1.5 SOG · 56% → 2  
❌ Karlsson (PIT) o1.5 SOG · 56% → 1  
✅ McAvoy (BOS) u0.5 ast · 56% → 0  
✅ Benson (BUF) u2.5 SOG · 56% → 1  
✅ Ek (MIN) o2.5 SOG · 56% → 4  
❌ Quinn (BUF) o0.5 pts · 56% → 0  
✅ Kucherov (TBL) o0.5 ast · 55% → 1  
❌ Jarvis (CAR) u2.5 SOG · 55% → 5  
❌ Ek (MIN) o0.5 pts · 55% → 0  
❌ Mittelstadt (BOS) u0.5 pts · 55% → 1  
✅ Larkin (MTL) o0.5 pts · 55% → 1  
✅ Boeser (VAN) o0.5 pts · 55% → 1  
❌ Marner (VGK) u2.5 SOG · 55% → 4  
✅ Forsberg (NSH) u0.5 ast · 55% → 0  
✅ Jarvis (CAR) o0.5 pts · 55% → 2  
❌ Slafkovský (MTL) o0.5 pts · 55% → 0  
✅ Coleman (MIN) u0.5 pts · 55% → 0  
❌ Kaprizov (MIN) o2.5 SOG · 55% → 1  
✅ Blake (CAR) u2.5 SOG · 55% → 2  
✅ Sharangovich (CGY) o1.5 SOG · 55% → 4  
❌ Nichushkin (CBJ) o1.5 SOG · 55% → 1  
✅ O'Reilly (NSH) u0.5 ast · 55% → 0  
❌ Wennberg (SJS) u0.5 pts · 55% → 2  
❌ Kucherov (TBL) o2.5 SOG · 55% → 1  
✅ Ohgren (VAN) o1.5 SOG · 55% → 4  
✅ Tuch (WSH) o0.5 pts · 55% → 3  
❌ Caufield (MTL) o2.5 SOG · 55% → 1  
✅ Hartman (MIN) u0.5 pts · 55% → 0  
❌ Benson (BUF) u0.5 ast · 55% → 1  
✅ Tavares (TOR) u0.5 pts · 55% → 0  
✅ DeBrincat (DET) o0.5 pts · 55% → 1  
✅ Ehlers (CAR) o0.5 pts · 55% → 2  
✅ Laferriere (LAK) o2.5 SOG · 54% → 5  
✅ Zacha (BOS) o0.5 pts · 54% → 2  
❌ Perfetti (WPG) u0.5 pts · 54% → 1  
❌ Barkov (FLA) u0.5 ast · 54% → 1  
❌ Stankoven (CAR) u2.5 SOG · 54% → 3  
❌ Meier (NJD) o2.5 SOG · 54% → 0  
❌ Trocheck (UTA) o1.5 SOG · 54% → 1  
✅ Geekie (BOS) o0.5 pts · 54% → 1  
❌ Heineman (NYI) o1.5 SOG · 54% → 1  
❌ Werenski (CBJ) u0.5 ast · 54% → 1  
❌ Frost (CGY) u0.5 pts · 54% → 1  
✅ Marner (VGK) o0.5 ast · 54% → 1  
❌ Raddysh (TOR) u2.5 SOG · 54% → 3  
❌ Reinhart (FLA) u2.5 SOG · 54% → 4  
❌ Eichel (VGK) o0.5 ast · 54% → 0  
❌ Skinner (WPG) u26.5 saves · 54% → 30  
❌ Karlsson (VGK) u0.5 pts · 54% → 1  
✅ Sherwood (SJS) o1.5 SOG · 54% → 2  
✅ Guentzel (TBL) u2.5 SOG · 54% → 2  
❌ Kochetkov (CAR) o20.5 saves · 54% → 15  
✅ Bourque (NSH) o1.5 SOG · 54% → 3  
✅ Zacha (BOS) o1.5 SOG · 54% → 2  
✅ Holmstrom (NYI) o1.5 SOG · 54% → 3  
❌ Schmaltz (UTA) o0.5 pts · 54% → 0  
✅ Smith (SJS) o0.5 pts · 54% → 1  
✅ Morrissey (WPG) u0.5 pts · 54% → 0  
✅ Celebrini (SJS) o0.5 ast · 54% → 1  
❌ Quinn (BUF) o2.5 SOG · 54% → 1  
✅ Trocheck (UTA) u0.5 pts · 53% → 0  
❌ Point (TBL) o0.5 pts · 53% → 0  
❌ Guenther (UTA) o0.5 pts · 53% → 0  
✅ Seider (DET) u0.5 pts · 53% → 0  
✅ Wallstedt (MIN) o21.5 saves · 53% → 26  
❌ Protas (WSH) u0.5 pts · 53% → 1  
❌ Doan (BUF) u0.5 pts · 53% → 3  
❌ Tuch (WSH) u2.5 SOG · 53% → 6  
✅ Huberdeau (CGY) u0.5 pts · 53% → 0  
❌ Carlson (TBL) u0.5 pts · 53% → 1  
❌ Tkachuk (FLA) u0.5 ast · 53% → 3  
❌ Barbashev (VGK) u0.5 pts · 53% → 1  
✅ O'Reilly (NSH) o1.5 SOG · 53% → 3  
✅ Boldy (MIN) u0.5 ast · 53% → 0  
✅ Hagens (BOS) o1.5 SOG · 53% → 2  
✅ Forsberg (NSH) o2.5 SOG · 53% → 3  
❌ Crosby (PIT) o0.5 pts · 53% → 0  
❌ Rossi (VAN) o1.5 SOG · 53% → 0  
❌ Boldy (MIN) u3.5 SOG · 52% → 5  
❌ Thompson (WSH) u23.5 saves · 52% → 24  
✅ Toffoli (SJS) o1.5 SOG · 52% → 3  
✅ Ellis (BUF) u25.5 saves · 52% → 25  
✅ Karlsson (VAN) o1.5 SOG · 52% → 2  
✅ Stolarz (TOR) u25.5 saves · 52% → 24  
✅ DiPietro (BOS) o23.5 saves · 52% → 24  
✅ Varlamov (NYI) u24.5 saves · 52% → 15  
❌ Markstrom (FLA) o22.5 saves · 52% → 15  
❌ Larkin (MTL) o2.5 SOG · 52% → 1  
✅ Hutson (MTL) o0.5 ast · 52% → 2  
❌ Hughes (NJD) o0.5 ast · 52% → 0  
❌ Farabee (CGY) o0.5 pts · 52% → 0  
❌ Johnson (CBJ) u0.5 pts · 52% → 2  
❌ Vasilevskiy (TBL) u25.5 saves · 52% → 38  
❌ Jones (FLA) u0.5 pts · 52% → 1  
❌ Guenther (UTA) u2.5 SOG · 52% → 4  
❌ Byfield (LAK) u0.5 pts · 52% → 1  
❌ Josi (NSH) u2.5 SOG · 52% → 5  
❌ Dubois (WSH) u0.5 pts · 52% → 2  
✅ Hronek (VAN) u0.5 pts · 52% → 0  
❌ Peterka (BOS) o0.5 pts · 51% → 0  
✅ Panarin (LAK) u2.5 SOG · 51% → 0  
❌ Dobes (MTL) u23.5 saves · 51% → 30  
❌ Meier (NJD) o0.5 pts · 51% → 0  
✅ Pastrnak (BOS) o0.5 ast · 51% → 2  
❌ Leonard (WSH) o0.5 pts · 51% → 0  
✅ Nemec (CGY) o1.5 SOG · 51% → 2  
✅ Kaprizov (MIN) o0.5 ast · 51% → 1  
✅ Leonard (WSH) u2.5 SOG · 51% → 2  
❌ McAvoy (BOS) o0.5 pts · 51% → 0  
❌ Gostisbehere (CAR) u0.5 pts · 51% → 2  
✅ Scheifele (WPG) u0.5 ast · 51% → 0  
✅ Hertl (VGK) o0.5 pts · 51% → 1  
❌ Hughes (MIN) u2.5 SOG · 51% → 6  
✅ Stankoven (CAR) o0.5 pts · 51% → 1  
✅ Hellebuyck (NJD) u23.5 saves · 51% → 22  
❌ Dahlin (BUF) u0.5 ast · 51% → 1  
❌ Rossi (VAN) u0.5 pts · 51% → 1  
❌ Holmstrom (NYI) u0.5 pts · 51% → 1  
❌ Strome (WSH) u0.5 pts · 51% → 2  
❌ Marchenko (TOR) u0.5 pts · 51% → 1  
✅ Raddysh (TOR) u0.5 pts · 51% → 0  
✅ Karlsson (PIT) u0.5 pts · 50% → 0  
✅ Josi (NSH) u0.5 ast · 50% → 0  
✅ Hughes (NJD) u0.5 pts · 50% → 0  
❌ Nylander (TOR) u0.5 pts · 50% → 1  
❌ Brown (NJD) o0.5 pts · 50% → 0  
❌ McAvoy (BOS) u1.5 SOG · 50% → 3  
✅ Wolf (CGY) o21.5 saves · 50% → 23  
❌ Gridin (CGY) u0.5 pts · 50% → 1  
✅ Aho (CAR) o0.5 ast · 50% → 1  
❌ Keller (UTA) o0.5 ast · 50% → 0  
❌ Suzuki (MTL) u0.5 ast · 50% → 1  
❌ Panarin (LAK) u0.5 ast · 50% → 2  
❌ Sergachev (UTA) o0.5 pts · 50% → 0  
✅ Svechnikov (CAR) u2.5 SOG · 50% → 2  
✅ Aho (CAR) o2.5 SOG · 50% → 3  
✅ Knies (CBJ) o0.5 pts · 50% → 3  
✅ Coronato (CGY) o0.5 pts · 50% → 1  
✅ Kempe (LAK) o2.5 SOG · 50% → 5  
✅ Connelly (VGK) o0.5 pts · 50% → 1  

### NHL game lines
_241 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     121 | 51%              |
| spread |      60 | 65%              |
| total  |      60 | 48%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      120 |     0.6664 |     46 |    -0.5 | -1.1%     |
| since it started | shadow    |      120 |     0.6615 |     10 |     0.1 | +1.0%     |
| all logged lines | live      |      120 |     0.6664 |     46 |    -0.5 | -1.1%     |
| all logged lines | shadow    |      120 |     0.6615 |     10 |     0.1 | +1.0%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_goalie`:** NHL game lines with goalie quality: the goalie Underdog lists for saves is the starter, and each team's goals scale by the opposing goalie's save rate (live ignores goalies) · started 2026-12-18

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      156 |     0.6819 |     50 |     0.9 | +1.8%     |
| since it started | shadow    |      156 |     0.6968 |     45 |   -11.2 | -24.8%    |
| all logged lines | live      |      156 |     0.6819 |     50 |     0.9 | +1.8%     |
| all logged lines | shadow    |      156 |     0.6968 |     45 |   -11.2 | -24.8%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_defense`:** NHL game lines counting team defense: expected goals from our skaters, the team's recent scoring and the goals its opponent has been allowing (live barely sees defense) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       76 |     0.6914 |     23 |     2   | +8.8%     |
| since it started | shadow    |       76 |     0.6767 |     10 |     1.9 | +19.4%    |
| all logged lines | live      |       76 |     0.6914 |     23 |     2   | +8.8%     |
| all logged lines | shadow    |       76 |     0.6767 |     10 |     1.9 | +19.4%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_xg`:** NHL game lines counting team defense AND shot quality: how good the 5-on-5 chances each team creates and allows have been (built from MoneyPuck.com data) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |       76 |     0.6914 |     23 |     2   | +8.8%     |
| since it started | shadow    |       76 |     0.6727 |      7 |     1.9 | +26.9%    |
| all logged lines | live      |       76 |     0.6914 |     23 |     2   | +8.8%     |
| all logged lines | shadow    |       76 |     0.6727 |      7 |     1.9 | +26.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
