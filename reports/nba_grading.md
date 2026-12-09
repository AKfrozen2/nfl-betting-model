## NBA grading
### Projections vs. box scores (players projected 18+ min)
_Targets: over median ≈ 50%, inside 80% range ≈ 80%, inside 90% range ≈ 90% (85% at least) · avg miss: lower is better._

| stat   |   players | over_median   | inside_80   | inside_90   |   avg_miss |
|:-------|----------:|:--------------|:------------|:------------|-----------:|
| PTS    |      1213 | 43%           | 81%         | 89%         |        5   |
| REB    |      1213 | 49%           | 88%         | 95%         |        2   |
| AST    |      1213 | 46%           | 90%         | 96%         |        1.5 |
| 3PM    |      1213 | 46%           | 94%         | 98%         |        1   |
| PRA    |      1213 | 44%           | 82%         | 91%         |        6.3 |

### Your logged lines (model's side)
_1661 graded · 97 void (didn't play) · pushes excluded · units = 1 unit on the model's side at your multipliers_

| bucket   |   lines | model_hit   |   units |   priced |
|:---------|--------:|:------------|--------:|---------:|
| ⚪ <55%   |     634 | 52%         |  -37.3  |      633 |
| 🟡 55–60% |     486 | 54%         |  -25.71 |      484 |
| 🟢 60%+   |     541 | 58%         |  -54.92 |      526 |

#### Model alone vs. market-adjusted (what the line bot shows now)
_Market-adjusted = half model, half Underdog's no-vig price. NBA props stay tracking only until one of these makes money over a few weeks._

**Model alone**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    741 | 52%   |  -53.7  | -7.2%     |
| EV > +5%  |    441 | 54%   |  -11.85 | -2.7%     |
| EV > +10% |    243 | 51%   |  -14.6  | -6.0%     |

**Market-adjusted**

| flag      |   bets | hit   |   units | per_bet   |
|:----------|-------:|:------|--------:|:----------|
| EV > 0    |    257 | 54%   |   -7.81 | -3.0%     |
| EV > +5%  |     78 | 53%   |   -2.45 | -3.1%     |
| EV > +10% |     24 | 54%   |   -1.09 | -4.5%     |


**Tue Dec 8 results:** model 62–60 · 🟢 31–24 · -17.69 units
✅ Corey Kispert AST 3.5: model under 94% → 0  
✅ Keldon Johnson AST 3.5: model under 89% → 1  
✅ Onyeka Okongwu PRA 19.5: model over 75% → 41  
✅ Kris Murray REB 4.5: model under 75% → 1  
❌ Nickeil Alexander-Walker STL 0.5: model over 71% → 0  
✅ Derrick White STL 1.5: model under 70% → 1  
✅ De'Aaron Fox STL 1.5: model under 69% → 0  
❌ Taylor Hendricks 3PM 0.5: model over 69% → 0  
❌ Onyeka Okongwu AST 3.5: model under 68% → 8  
✅ Dyson Daniels PTS 9.5: model over 68% → 11  
✅ Paul George REB 5.5: model under 68% → 5  
✅ Derrick White 3PM 2.5: model under 68% → 2  
✅ Dylan Harper 3PM 1.5: model under 67% → 0  
✅ Stephon Castle 3PM 2.5: model under 67% → 2  
❌ Isaiah Stewart REB 4.5: model under 67% → 6  
❌ Victor Wembanyama 3PM 2.5: model under 67% → 4  
✅ Cedric Coward STL 0.5: model over 66% → 1  
❌ Jalen Johnson STL 0.5: model over 66% → 0  
❌ Mitchell Robinson REB 6.5: model under 65% → 15  
✅ Jayson Tatum STL 0.5: model over 65% → 2  
✅ Paul George PRA 27.5: model under 65% → 17  
✅ Neemias Queta PRA 14.5: model over 65% → 17  
❌ Baylor Scheierman 3PM 0.5: model over 65% → 0  
❌ Jalen Johnson AST 5.5: model over 65% → 4  
✅ Victor Wembanyama AST 3.5: model under 65% → 1  
❌ Cam Spencer PTS 14.5: model under 64% → 15  
❌ Kris Murray STL 0.5: model over 64% → 0  
✅ Dyson Daniels PRA 23.5: model over 64% → 25  
✅ De'Aaron Fox 3PM 0.5: model over 64% → 2  
✅ Paul George PTS 18.5: model under 64% → 9  
✅ Stephon Castle STL 0.5: model over 64% → 1  
✅ Onyeka Okongwu PTS 12.5: model over 64% → 19  
✅ Dylan Harper PRA 28.5: model under 63% → 6  
❌ Jayson Tatum PRA 41.5: model under 63% → 46  
✅ Aaron Wiggins STL 0.5: model over 63% → 1  
❌ Victor Wembanyama PTS 30.5: model under 63% → 35  
❌ Cedric Coward REB 7.5: model under 63% → 8  
✅ Isaiah Stewart PRA 14.5: model under 63% → 14  
❌ Victor Wembanyama PRA 45.5: model under 63% → 50  
❌ Victor Wembanyama REB 12.5: model under 63% → 14  
❌ Cedric Coward AST 3.5: model under 63% → 4  
✅ Isaiah Stewart PTS 9.5: model under 63% → 8  
✅ Dylan Harper AST 4.5: model under 63% → 0  
✅ Nickeil Alexander-Walker AST 2.5: model over 62% → 4  
❌ Cam Spencer PRA 23.5: model under 62% → 27  
❌ Cam Spencer 3PM 1.5: model over 62% → 1  
❌ Keldon Johnson REB 3.5: model over 62% → 2  
❌ Derrick White PRA 21.5: model under 61% → 22  
❌ Julian Champagnie PTS 8.5: model over 61% → 6  
✅ Julian Champagnie PRA 14.5: model over 61% → 15  
✅ Dylan Harper PTS 18.5: model under 61% → 5  
✅ Derrick White REB 3.5: model under 61% → 1  
❌ Jayson Tatum PTS 25.5: model under 60% → 33  
✅ Victor Wembanyama STL 1.5: model under 60% → 0  
❌ Cedric Coward PRA 26.5: model under 60% → 29  
✅ Onyeka Okongwu 3PM 1.5: model over 60% → 5  
❌ Zach Edey REB 7.5: model under 60% → 11  
❌ Taylor Hendricks STL 0.5: model over 59% → 0  
❌ Jalen Johnson PRA 36.5: model over 59% → 25  
✅ Payton Pritchard 3PM 2.5: model under 59% → 2  
❌ Devin Vassell STL 1.5: model under 59% → 3  
❌ Dyson Daniels AST 5.5: model over 58% → 4  
✅ Aaron Wiggins AST 2.5: model under 58% → 2  
❌ De'Aaron Fox PRA 23.5: model under 58% → 24  
✅ Jayson Tatum AST 6.5: model under 58% → 3  
✅ Cedric Coward 3PM 1.5: model over 58% → 3  
❌ Aaron Wiggins PTS 14.5: model under 58% → 16  
❌ Jordan Walsh STL 0.5: model under 58% → 1  
✅ Nickeil Alexander-Walker PRA 25.5: model over 58% → 30  
❌ Payton Pritchard AST 4.5: model under 57% → 5  
❌ Cedric Coward PTS 15.5: model under 57% → 17  
✅ Aaron Wiggins PRA 20.5: model under 57% → 18  
✅ Dylan Harper STL 0.5: model over 57% → 1  
✅ Kingston Flemings STL 0.5: model over 57% → 1  
✅ Devin Vassell 3PM 1.5: model over 57% → 3  
❌ Payton Pritchard PRA 21.5: model under 57% → 27  
✅ Julian Champagnie 3PM 2.5: model under 56% → 2  
✅ Stephon Castle REB 5.5: model under 56% → 4  
❌ Jaylen Wells 3PM 1.5: model over 56% → 1  
✅ Onyeka Okongwu REB 7.5: model over 56% → 14  
❌ Derrick White PTS 12.5: model under 56% → 16  
❌ Jaylen Wells PTS 9.5: model over 56% → 7  
❌ De'Aaron Fox AST 5.5: model under 55% → 7  
❌ Zach Edey PRA 16.5: model under 55% → 17  
✅ Nickeil Alexander-Walker PTS 19.5: model over 55% → 20  
❌ Zuby Ejiofor REB 3.5: model over 55% → 1  
❌ Dyson Daniels STL 2.5: model over 55% → 2  
✅ Stephon Castle PRA 29.5: model under 55% → 28  
✅ De'Aaron Fox PTS 13.5: model under 55% → 13  
✅ Paul George AST 3.5: model under 55% → 3  
✅ Neemias Queta PTS 9.5: model under 55% → 8  
❌ Jalen Johnson REB 9.5: model over 55% → 7  
❌ Derrick White AST 4.5: model under 55% → 5  
❌ Jalen Johnson PTS 21.5: model over 54% → 14  
❌ Kingston Flemings AST 4.5: model over 54% → 3  
❌ Sam Hauser 3PM 1.5: model over 53% → 1  
❌ Payton Pritchard PTS 13.5: model under 53% → 20  
❌ Devin Vassell PTS 11.5: model under 53% → 16  
✅ Cam Spencer AST 5.5: model over 53% → 6  
✅ Stephon Castle AST 6.5: model under 53% → 4  
❌ Julian Champagnie AST 1.5: model under 53% → 2  
❌ Dylan Harper REB 4.5: model over 52% → 1  
✅ Jalen Johnson 3PM 1.5: model under 52% → 1  
❌ De'Aaron Fox REB 3.5: model under 52% → 4  
✅ Devin Vassell PRA 17.5: model over 52% → 24  
✅ Paul George 3PM 2.5: model under 52% → 1  
❌ Corey Kispert 3PM 1.5: model over 52% → 1  
✅ Kingston Flemings REB 3.5: model under 52% → 0  
❌ Kingston Flemings PRA 16.5: model over 52% → 8  
✅ Corey Kispert PTS 8.5: model over 52% → 11  
❌ Aaron Wiggins 3PM 2.5: model under 51% → 4  
✅ Aaron Wiggins REB 3.5: model under 51% → 0  
❌ Nickeil Alexander-Walker 3PM 3.5: model over 51% → 1  
✅ Taylor Hendricks REB 3.5: model over 51% → 7  
❌ Jayson Tatum REB 7.5: model under 51% → 10  
✅ Neemias Queta REB 6.5: model under 51% → 6  
❌ Paul George STL 1.5: model under 51% → 3  
✅ Dyson Daniels REB 8.5: model over 51% → 10  
❌ Julian Champagnie REB 4.5: model under 51% → 7  
✅ Devin Vassell AST 2.5: model over 50% → 5  
✅ Stephon Castle PTS 16.5: model over 50% → 20  
❌ Jayson Tatum 3PM 2.5: model under 50% → 7  

### NBA game lines (tracking only)
_104 graded · the team model isn't a betting signal yet_

| kind   |   lines | model_side_won   |
|:-------|--------:|:-----------------|
| ml     |      40 | 48%              |
| spread |      32 | 59%              |
| total  |      32 | 44%              |

