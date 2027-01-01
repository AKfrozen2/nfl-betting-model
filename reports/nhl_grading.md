## NHL grading: one page

### Projections vs. box scores
_Skaters who played, goalies who started. avg miss: lower is better. Goals, assists and points are small whole numbers, so their ranges can't land right on 80% / 90%._

| stat          |   players |   avg_projected |   avg_actual |   avg_miss | inside_80   | inside_90   |
|:--------------|----------:|----------------:|-------------:|-----------:|:------------|:------------|
| Shots on goal |      3305 |            1.55 |         1.58 |       1    | 94%         | 97%         |
| Goals         |      3305 |            0.18 |         0.17 |       0.28 | 97%         | 98%         |
| Assists       |      3305 |            0.3  |         0.29 |       0.41 | 97%         | 98%         |
| Points        |      3305 |            0.48 |         0.46 |       0.53 | 96%         | 98%         |
| Saves         |       186 |           23.76 |        24.22 |       5.49 | 83%         | 90%         |

### 📒 NHL paper trades
_Every edge the model agrees with (best side over +5% EV), props and game lines, 1 unit each at your multiplier. Paper only._

| | bets | W–L | units | per bet |
|---|---|---|---|---|
| Last slate (2026-12-31) | 12 | 6–6 | +0.1 | +1.2% |
|   · props | 1 | 0–1 | -1.0 | -100.0% |
|   · game lines | 11 | 6–5 | +1.1 | +10.4% |
| All graded | 112 | 59–53 | +5.5 | +4.9% |
|   · props | 22 | 10–12 | -3.9 | -17.7% |
|   · game lines | 90 | 49–41 | +9.4 | +10.4% |
| ⚠️ EV over +30% (not in totals) | 4 | 2–2 | +1.0 | +26.0% |

### 🧪 Shadow tests
- `game_market50`: ahead of live after 136 lines (error 0.667 vs 0.673 live)
- `nhl_defense`: about even after 108 lines (error 0.688 vs 0.686 live)
- `nhl_xg`: ahead of live after 108 lines (error 0.683 vs 0.686 live)
_Promoted only after a few hundred graded lines, and only if it is more accurate._

<details><summary>Appendix: every table and last night's lines</summary>

### NHL props
_2711 graded · 40 void (didn't play) · market-adjusted side (% the bot showed) · pushes excluded_

|                       |   lines | hit_rate   |
|:----------------------|--------:|:-----------|
| ('assists', '<55%')   |     119 | 45%        |
| ('assists', '55–60%') |     126 | 62%        |
| ('assists', '60%+')   |     422 | 64%        |
| ('goals', '<55%')     |       5 | 20%        |
| ('goals', '55–60%')   |      14 | 57%        |
| ('goals', '60%+')     |     633 | 71%        |
| ('points', '<55%')    |     341 | 51%        |
| ('points', '55–60%')  |     192 | 61%        |
| ('points', '60%+')    |     131 | 76%        |
| ('saves', '<55%')     |      56 | 57%        |
| ('saves', '55–60%')   |      16 | 56%        |
| ('saves', '60%+')     |       8 | 25%        |
| ('sog', '<55%')       |     202 | 56%        |
| ('sog', '55–60%')     |     303 | 57%        |
| ('sog', '60%+')       |     143 | 59%        |

**Money test at your multipliers**

| version                 |   bets | hit   |   units | per bet   |
|:------------------------|-------:|:------|--------:|:----------|
| Market-adjusted (shown) |     22 | 45%   |    -3.9 | -17.7%    |
| Model alone             |    408 | 54%   |    -7   | -1.7%     |

**Thu Dec 31 props:** model 196–126 · edges 0–1, -1.0 units
✅ Suniev (CGY) u3.5 SOG · 88% → 0  
✅ Goncalves (TBL) no goal · 82% → 0  
✅ Barron (WPG) u3.5 SOG · 82% → 2  
✅ Greig (OTT) no goal · 81% → 0  
✅ Salomonsson (WPG) u2.5 SOG · 81% → 0  
✅ Kapanen (MTL) no goal · 80% → 0  
✅ Hryckowian (DAL) no goal · 80% → 0  
✅ Newhook (MTL) no goal · 80% → 0  
✅ Mercer (WPG) no goal · 80% → 0  
✅ Huberdeau (CGY) no goal · 80% → 0  
✅ Hall (CAR) no goal · 80% → 0  
✅ Protas (WSH) no goal · 79% → 0  
❌ Sharangovich (CGY) no goal · 79% → 2  
✅ Kapanen (MTL) u2.5 SOG · 79% → 0  
✅ Yamamoto (UTA) u2.5 SOG · 78% → 0  
✅ Werenski (CBJ) no goal · 78% → 0  
✅ Neighbours (STL) no goal · 78% → 0  
❌ Dubois (WSH) no goal · 78% → 1  
❌ Perreault (NYR) no goal · 77% → 1  
✅ Finnie (DET) no goal · 77% → 0  
❌ Barron (WPG) no goal · 77% → 1  
✅ Cuylle (NYR) no goal · 77% → 0  
✅ Gridin (CGY) no goal · 77% → 0  
❌ Landeskog (COL) no goal · 77% → 1  
✅ McTavish (STL) no goal · 77% → 0  
✅ Kadri (COL) no goal · 77% → 0  
✅ Newhook (MTL) u0.5 ast · 76% → 0  
❌ Amadio (OTT) no goal · 76% → 1  
❌ Hutson (WSH) no goal · 76% → 1  
✅ Bolduc (MTL) no goal · 76% → 0  
✅ Ehlers (CAR) no goal · 76% → 0  
✅ Miller (NYR) no goal · 76% → 0  
✅ Keller (UTA) no goal · 76% → 0  
✅ Coronato (CGY) no goal · 76% → 0  
✅ Benn (DAL) no goal · 75% → 0  
✅ Bolduc (MTL) u0.5 ast · 75% → 0  
✅ Novak (PIT) no goal · 75% → 0  
✅ Perfetti (WPG) no goal · 75% → 0  
❌ Stankoven (CAR) no goal · 75% → 1  
✅ Malkin (PIT) no goal · 74% → 0  
✅ Cirelli (TBL) no goal · 74% → 0  
✅ Connelly (VGK) no goal · 74% → 0  
❌ Dobson (MTL) u0.5 ast · 74% → 1  
✅ Thomas (STL) no goal · 74% → 0  
✅ Dorofeyev (NYR) no goal · 74% → 0  
✅ Johnson (CBJ) no goal · 73% → 0  
✅ Rust (PIT) no goal · 73% → 0  
✅ Leonard (WSH) no goal · 73% → 0  
❌ Hintz (DAL) no goal · 73% → 1  
✅ Farabee (CGY) no goal · 73% → 0  
✅ Hertl (VGK) no goal · 73% → 0  
✅ Goncalves (TBL) u0.5 ast · 73% → 0  
✅ Nelson (COL) no goal · 72% → 0  
✅ Point (TBL) no goal · 72% → 0  
✅ Karlsson (VGK) no goal · 72% → 0  
✅ Cozens (OTT) no goal · 72% → 0  
❌ Marner (VGK) no goal · 72% → 1  
✅ Zibanejad (NYR) no goal · 71% → 0  
❌ Coyle (CBJ) no goal · 71% → 2  
✅ Fantilli (CBJ) no goal · 71% → 0  
❌ Lafrenière (NYR) no goal · 71% → 2  
❌ Crosby (PIT) no goal · 71% → 1  
✅ Raymond (DET) no goal · 71% → 0  
✅ Aho (CAR) u1.5 pts · 71% → 1  
✅ Stützle (OTT) u1.5 pts · 71% → 1  
✅ Schmaltz (UTA) no goal · 71% → 0  
✅ Blake (CAR) no goal · 71% → 0  
❌ Pinto (OTT) no goal · 70% → 1  
✅ Jarvis (CAR) no goal · 70% → 0  
✅ Scheifele (WPG) u1.5 pts · 70% → 1  
✅ Necas (COL) no goal · 70% → 0  
✅ Frost (CGY) u0.5 ast · 70% → 0  
✅ Lehkonen (COL) no goal · 70% → 0  
❌ Tuch (WSH) u0.5 ast · 69% → 1  
❌ Batherson (OTT) no goal · 69% → 1  
✅ Toews (COL) u0.5 ast · 69% → 0  
❌ Pinto (OTT) u0.5 ast · 69% → 2  
✅ Suzuki (MTL) no goal · 69% → 0  
✅ Kadri (COL) u0.5 ast · 69% → 0  
✅ Connor (WPG) u1.5 pts · 69% → 1  
✅ Farabee (CGY) u0.5 ast · 69% → 0  
❌ Scheifele (WPG) no goal · 69% → 1  
❌ Johnston (DAL) u1.5 pts · 69% → 3  
✅ DeBrincat (DET) no goal · 69% → 0  
✅ Knies (CBJ) no goal · 69% → 0  
❌ Protas (WSH) u0.5 ast · 68% → 1  
✅ Guenther (UTA) no goal · 68% → 0  
❌ Rust (PIT) u0.5 ast · 68% → 1  
✅ Marner (VGK) u1.5 pts · 68% → 1  
✅ Huberdeau (CGY) u0.5 ast · 68% → 0  
✅ Chychrun (WSH) u0.5 ast · 68% → 0  
✅ Eichel (VGK) u1.5 pts · 68% → 1  
✅ Cirelli (TBL) u0.5 ast · 68% → 0  
❌ Nemec (CGY) u0.5 ast · 68% → 1  
✅ Eichel (VGK) no goal · 68% → 0  
❌ Coronato (CGY) u0.5 ast · 68% → 1  
✅ Neighbours (STL) u0.5 ast · 68% → 0  
❌ Hryckowian (DAL) u0.5 ast · 68% → 1  
✅ Snuggerud (STL) no goal · 68% → 0  
✅ Svechnikov (CAR) no goal · 67% → 0  
✅ Cozens (OTT) u0.5 ast · 67% → 0  
✅ Hall (CAR) u0.5 ast · 67% → 0  
❌ Benn (DAL) u0.5 ast · 67% → 2  
❌ Perfetti (WPG) u0.5 ast · 67% → 1  
❌ Strome (WSH) u0.5 ast · 66% → 1  
✅ Hertl (VGK) u0.5 ast · 66% → 0  
❌ Dubois (WSH) u0.5 ast · 66% → 1  
✅ DeBrincat (DET) u0.5 ast · 66% → 0  
✅ Stone (VGK) no goal · 66% → 0  
❌ Caufield (MTL) no goal · 66% → 1  
❌ Barbashev (VGK) u0.5 ast · 66% → 1  
✅ Cooley (UTA) no goal · 66% → 0  
❌ Guenther (UTA) u0.5 ast · 66% → 1  
❌ Aho (CAR) no goal · 66% → 1  
❌ Caufield (MTL) u0.5 ast · 66% → 1  
❌ Snuggerud (STL) u0.5 ast · 66% → 1  
✅ Connelly (VGK) u0.5 ast · 66% → 0  
❌ Tuch (WSH) no goal · 65% → 1  
❌ Batherson (OTT) u0.5 ast · 65% → 2  
✅ Coyle (CBJ) u0.5 ast · 65% → 0  
✅ MacKinnon (COL) u1.5 pts · 65% → 1  
✅ Gridin (CGY) u0.5 ast · 65% → 0  
✅ Schmaltz (UTA) u0.5 ast · 64% → 0  
✅ Svechnikov (CAR) u0.5 ast · 64% → 0  
❌ Johnson (CBJ) u0.5 ast · 64% → 1  
✅ Lafrenière (NYR) u0.5 ast · 64% → 0  
✅ Knies (CBJ) u0.5 ast · 64% → 0  
✅ Broberg (STL) u0.5 ast · 63% → 0  
❌ Chabot (OTT) u0.5 ast · 63% → 1  
✅ Harley (DAL) u0.5 ast · 63% → 0  
✅ Stützle (OTT) no goal · 63% → 0  
✅ Jarvis (CAR) u0.5 ast · 63% → 0  
✅ Perfetti (WPG) o1.5 SOG · 63% → 4  
✅ Crosby (PIT) u0.5 ast · 63% → 0  
✅ Suzuki (MTL) o0.5 pts · 63% → 1  
✅ Batherson (OTT) u2.5 SOG · 62% → 2  
✅ Zibanejad (NYR) u2.5 SOG · 62% → 0  
✅ Hertl (VGK) u2.5 SOG · 62% → 1  
✅ Suzuki (MTL) u2.5 SOG · 62% → 2  
❌ Necas (COL) o1.5 SOG · 62% → 0  
✅ Schmaltz (UTA) u2.5 SOG · 62% → 2  
✅ Kreider (MTL) u0.5 pts · 62% → 0  
✅ Scheifele (WPG) u2.5 SOG · 62% → 1  
✅ Cozens (OTT) u2.5 SOG · 62% → 2  
✅ Newhook (MTL) u0.5 pts · 62% → 0  
❌ Blake (CAR) u2.5 SOG · 61% → 4  
✅ Holloway (STL) o1.5 SOG · 61% → 3  
❌ Carlson (TBL) u2.5 SOG · 61% → 4  
❌ Raymond (DET) o1.5 SOG · 61% → 1  
❌ Gridin (CGY) u2.5 SOG · 61% → 3  
❌ Stankoven (CAR) u2.5 SOG · 61% → 4  
❌ Kadri (COL) o1.5 SOG · 61% → 1  
✅ Hutson (WSH) u0.5 ast · 61% → 0  
❌ Raymond (DET) u0.5 ast · 61% → 1  
❌ Stone (VGK) o0.5 pts · 61% → 0  
❌ Makar (COL) o0.5 pts · 61% → 0  
✅ Necas (COL) o0.5 pts · 61% → 1  
✅ Seider (DET) u0.5 ast · 61% → 0  
✅ Ehlers (CAR) u0.5 ast · 60% → 0  
✅ Hintz (DAL) u0.5 ast · 60% → 0  
❌ Cooley (UTA) u0.5 ast · 60% → 1  
❌ MacKinnon (COL) o2.5 SOG · 60% → 2  
✅ MacKinnon (COL) no goal · 60% → 0  
❌ Chychrun (WSH) u2.5 SOG · 60% → 3  
✅ Ehlers (CAR) o1.5 SOG · 60% → 2  
❌ Malkin (PIT) o1.5 SOG · 60% → 1  
✅ Gostisbehere (CAR) u0.5 ast · 60% → 0  
✅ Blake (CAR) u0.5 ast · 60% → 0  
✅ Farabee (CGY) u2.5 SOG · 60% → 1  
✅ Lehkonen (COL) o1.5 SOG · 60% → 2  
✅ Werenski (CBJ) u3.5 SOG · 60% → 0  
✅ Point (TBL) u0.5 ast · 60% → 0  
❌ Keller (UTA) o0.5 pts · 60% → 0  
✅ Thomas (STL) o0.5 pts · 60% → 1  
❌ Keller (UTA) u2.5 SOG · 60% → 4  
❌ Malkin (PIT) u0.5 ast · 60% → 1  
✅ Pinto (OTT) u2.5 SOG · 60% → 2  
✅ Morrissey (WPG) u0.5 ast · 59% → 0  
❌ Zibanejad (NYR) u0.5 ast · 59% → 2  
✅ Dorofeyev (NYR) u2.5 SOG · 59% → 0  
✅ Goncalves (TBL) u0.5 pts · 59% → 0  
✅ Carlson (TBL) u0.5 ast · 59% → 0  
✅ Lafrenière (NYR) o1.5 SOG · 59% → 4  
✅ Karlsson (VGK) u2.5 SOG · 59% → 0  
❌ Miller (NYR) u0.5 ast · 59% → 2  
❌ Werenski (CBJ) o0.5 pts · 59% → 0  
✅ Stützle (OTT) u2.5 SOG · 59% → 2  
✅ Cooley (UTA) o0.5 pts · 59% → 1  
✅ Björck (WPG) u0.5 pts · 59% → 0  
✅ Rust (PIT) o1.5 SOG · 59% → 2  
✅ Karlsson (PIT) u0.5 ast · 59% → 0  
✅ Jarvis (CAR) u2.5 SOG · 59% → 2  
✅ Hutson (WSH) o1.5 SOG · 59% → 2  
✅ Bolduc (MTL) u0.5 pts · 59% → 0  
✅ Connelly (VGK) u2.5 SOG · 58% → 0  
❌ Johnson (CBJ) o1.5 SOG · 58% → 1  
✅ Fantilli (CBJ) u2.5 SOG · 58% → 2  
✅ Crosby (PIT) o1.5 SOG · 58% → 2  
❌ Sanderson (OTT) o1.5 SOG · 58% → 0  
❌ Chabot (OTT) u0.5 pts · 58% → 1  
✅ Stone (VGK) u0.5 ast · 58% → 0  
❌ Sergachev (UTA) u0.5 ast · 58% → 1  
❌ Snuggerud (STL) u2.5 SOG · 58% → 4  
✅ Point (TBL) u2.5 SOG · 58% → 1  
✅ Connor (WPG) no goal · 58% → 0  
❌ Johnston (DAL) u0.5 ast · 57% → 1  
❌ Sanderson (OTT) u0.5 ast · 57% → 2  
✅ Hutson (MTL) o0.5 pts · 57% → 2  
❌ Backlund (CGY) u2.5 SOG · 57% → 4  
❌ Hintz (DAL) o1.5 SOG · 57% → 1  
✅ Frost (CGY) u0.5 pts · 57% → 0  
✅ Zibanejad (NYR) o0.5 pts · 57% → 2  
❌ Harley (DAL) u0.5 pts · 57% → 1  
❌ Blake (CAR) o0.5 pts · 57% → 0  
❌ Karlsson (PIT) o1.5 SOG · 57% → 1  
❌ Coronato (CGY) u2.5 SOG · 57% → 3  
❌ Tuch (WSH) u2.5 SOG · 56% → 3  
✅ Coyle (CBJ) o1.5 SOG · 56% → 3  
✅ Heiskanen (DAL) o1.5 SOG · 56% → 4  
❌ Point (TBL) o0.5 pts · 56% → 0  
✅ Caufield (MTL) o0.5 pts · 56% → 2  
✅ Huberdeau (CGY) u0.5 pts · 56% → 0  
❌ Miller (NYR) o1.5 SOG · 56% → 1  
❌ Heiskanen (DAL) u0.5 ast · 56% → 2  
❌ Connor (WPG) u0.5 ast · 56% → 1  
❌ Johnston (DAL) no goal · 56% → 2  
✅ Sergachev (UTA) o1.5 SOG · 56% → 2  
❌ Eichel (VGK) o2.5 SOG · 56% → 1  
❌ Cuylle (NYR) o1.5 SOG · 56% → 0  
❌ Knies (CBJ) o0.5 pts · 56% → 0  
✅ Johnston (DAL) o2.5 SOG · 56% → 3  
❌ Aho (CAR) u2.5 SOG · 55% → 3  
✅ Raymond (DET) o0.5 pts · 55% → 1  
❌ Leonard (WSH) u2.5 SOG · 55% → 5  
✅ Walker (CAR) o1.5 SOG · 55% → 3  
✅ Stone (VGK) o1.5 SOG · 55% → 2  
✅ DeBrincat (DET) o2.5 SOG · 55% → 4  
❌ Jarvis (CAR) o0.5 pts · 55% → 0  
✅ Miller (NYR) o0.5 pts · 55% → 2  
❌ Svechnikov (CAR) o0.5 pts · 55% → 0  
❌ Dobson (MTL) o1.5 SOG · 55% → 0  
❌ Hryckowian (DAL) u0.5 pts · 55% → 1  
✅ Hintz (DAL) o0.5 pts · 55% → 1  
❌ Necas (COL) u0.5 ast · 55% → 1  
✅ Protas (WSH) o1.5 SOG · 55% → 4  
✅ Malkin (PIT) o0.5 pts · 55% → 1  
❌ Buchnevich (STL) u0.5 pts · 55% → 1  
✅ Svechnikov (CAR) u2.5 SOG · 54% → 2  
❌ Stützle (OTT) u0.5 ast · 54% → 1  
✅ Neighbours (STL) u0.5 pts · 54% → 0  
❌ Marner (VGK) o0.5 ast · 54% → 0  
❌ Theodore (VGK) o1.5 SOG · 54% → 1  
✅ Guenther (UTA) o0.5 pts · 54% → 1  
❌ Ehlers (CAR) o0.5 pts · 54% → 0  
✅ Snuggerud (STL) o0.5 pts · 54% → 1  
✅ Skinner (WPG) u26.5 saves · 54% → 23  
✅ Talbot (CBJ) u24.5 saves · 54% → 8  
❌ Provorov (CBJ) o1.5 SOG · 54% → 1  
✅ Batherson (OTT) o0.5 pts · 54% → 3  
✅ Hall (CAR) u0.5 pts · 54% → 0  
✅ Crosby (PIT) o0.5 pts · 54% → 1  
❌ DeBrincat (DET) o0.5 pts · 54% → 0  
❌ Barbashev (VGK) u0.5 pts · 53% → 1  
❌ Fox (NYR) u0.5 ast · 53% → 1  
❌ Wedgewood (COL) u24.5 saves · 53% → 28  
❌ Marner (VGK) u2.5 SOG · 53% → 3  
❌ Schmaltz (UTA) o0.5 pts · 53% → 0  
✅ Vejmelka (UTA) o24.5 saves · 53% → 29  
✅ Eichel (VGK) o0.5 ast · 53% → 1  
❌ Dubois (WSH) u0.5 pts · 53% → 2  
✅ Hall (CAR) o1.5 SOG · 53% → 2  
✅ Hutson (MTL) o1.5 SOG · 53% → 2  
✅ Lafrenière (NYR) o0.5 pts · 53% → 2  
✅ Gostisbehere (CAR) u0.5 pts · 53% → 0  
❌ Suzuki (MTL) u0.5 ast · 53% → 1  
❌ Thomas (STL) u0.5 ast · 53% → 1  
✅ Hutson (WSH) o0.5 pts · 53% → 1  
✅ Fox (NYR) o0.5 pts · 52% → 1  
❌ Coronato (CGY) u0.5 pts · 52% → 1  
✅ Tuch (WSH) o0.5 pts · 52% → 2  
❌ Benn (DAL) u0.5 pts · 52% → 2  
✅ Johnson (CBJ) o0.5 pts · 52% → 1  
❌ Fantilli (CBJ) u0.5 pts · 52% → 1  
❌ Rust (PIT) u0.5 pts · 52% → 1  
✅ Coyle (CBJ) o0.5 pts · 52% → 2  
✅ Bolduc (MTL) u1.5 SOG · 52% → 1  
✅ Morrissey (WPG) u0.5 pts · 52% → 0  
✅ Heiskanen (DAL) o0.5 pts · 52% → 2  
❌ Makar (COL) u2.5 SOG · 52% → 5  
❌ Stankoven (CAR) u0.5 pts · 52% → 2  
✅ MacKinnon (COL) o0.5 ast · 52% → 1  
❌ Connor (WPG) u3.5 SOG · 52% → 5  
❌ Guenther (UTA) u2.5 SOG · 52% → 7  
❌ Nelson (COL) o0.5 pts · 52% → 0  
❌ McTavish (STL) o1.5 SOG · 52% → 0  
✅ Keller (UTA) u0.5 ast · 52% → 0  
✅ Farabee (CGY) u0.5 pts · 52% → 0  
✅ Aho (CAR) u0.5 ast · 51% → 0  
❌ Leonard (WSH) u0.5 pts · 51% → 1  
❌ Benn (DAL) u1.5 SOG · 51% → 2  
❌ Makar (COL) o0.5 ast · 51% → 0  
✅ Cirelli (TBL) u0.5 pts · 51% → 0  
✅ Mikheyev (TBL) u1.5 SOG · 51% → 0  
✅ Karlsson (PIT) u0.5 pts · 51% → 0  
❌ Perfetti (WPG) u0.5 pts · 51% → 1  
✅ Nichushkin (CBJ) u0.5 pts · 51% → 0  
❌ Scheifele (WPG) o0.5 ast · 51% → 0  
❌ Wolf (CGY) u24.5 saves · 51% → 25  
✅ Hutson (MTL) o0.5 ast · 51% → 1  
✅ Gridin (CGY) u0.5 pts · 51% → 0  
✅ Werenski (CBJ) u0.5 ast · 51% → 0  
❌ Caufield (MTL) o2.5 SOG · 51% → 1  
❌ Lehkonen (COL) o0.5 pts · 51% → 0  
❌ Connelly (VGK) o0.5 pts · 51% → 0  
✅ DeSmith (DAL) u20.5 saves · 51% → 18  
❌ Cozens (OTT) o0.5 pts · 51% → 0  
✅ Pinto (OTT) o0.5 pts · 51% → 3  
✅ Carlson (TBL) u0.5 pts · 51% → 0  
❌ Sergachev (UTA) u0.5 pts · 50% → 1  
❌ Lindgren (WSH) o23.5 saves · 50% → 13  
✅ Hertl (VGK) u0.5 pts · 50% → 0  
❌ Sanderson (OTT) u0.5 pts · 50% → 2  

### NHL game lines
_273 graded_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |     137 | 53%              |
| spread |      68 | 63%              |
| total  |      68 | 50%              |

**🧪 Shadow `game_market50`:** Game lines mixed 50/50 with Underdog's price (live = model alone) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      136 |     0.6726 |     52 |    -0.5 | -0.9%     |
| since it started | shadow    |      136 |     0.667  |     10 |     0.1 | +1.0%     |
| all logged lines | live      |      136 |     0.6726 |     52 |    -0.5 | -0.9%     |
| all logged lines | shadow    |      136 |     0.667  |     10 |     0.1 | +1.0%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_defense`:** NHL game lines counting team defense: expected goals from our skaters, the team's recent scoring and the goals its opponent has been allowing (live barely sees defense) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      108 |     0.6864 |     34 |     3.2 | +9.3%     |
| since it started | shadow    |      108 |     0.6881 |     11 |     0.9 | +8.5%     |
| all logged lines | live      |      108 |     0.6864 |     34 |     3.2 | +9.3%     |
| all logged lines | shadow    |      108 |     0.6881 |     11 |     0.9 | +8.5%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nhl_xg`:** NHL game lines counting team defense AND shot quality: how good the 5-on-5 chances each team creates and allows have been (built from MoneyPuck.com data) · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      108 |     0.6864 |     34 |     3.2 | +9.3%     |
| since it started | shadow    |      108 |     0.6827 |      7 |     1.9 | +26.9%    |
| all logged lines | live      |      108 |     0.6864 |     34 |     3.2 | +9.3%     |
| all logged lines | shadow    |      108 |     0.6827 |      7 |     1.9 | +26.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._


</details>
