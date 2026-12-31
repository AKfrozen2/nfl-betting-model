## Your logged prop lines
_2764 graded lines (0 pushes) · weeks [11, 12, 13, 14, 15, 16]_

**Model's side hit rate by confidence** (Underdog break-even is roughly 55–58% per pick, depending on entry type):

| bucket   |   lines | model_hit_rate   | avg_model_conf   |
|:---------|--------:|:-----------------|:-----------------|
| <55%     |     640 | 52%              | 52%              |
| 55–60%   |     625 | 51%              | 57%              |
| 60%+     |    1499 | 62%              | 71%              |

**Money test at your multipliers** (bets the version would flag, EV over +5%; this is what matters, not hit rate):

| version                   |   bets | hit   |   units | per_bet   |
|:--------------------------|-------:|:------|--------:|:----------|
| Model alone               |   1086 | 50%   |   -97.8 | -9.0%     |
| Market-adjusted (learned) |      9 | 33%   |    -4.3 | -47.3%    |

**💵 Real money: anytime TD edges only** (1 unit per bet). _As shown_ = the % the bot showed you when you logged it. _Re-scored_ = every TD line run through today's learned mix, including weeks before the bot showed it (a what-if, not bets you saw):

| period                           |   bets | hit   |   units | per_bet   |
|:---------------------------------|-------:|:------|--------:|:----------|
| Week 16 (as shown)               |      0 | –     |     0   | –         |
| Season, as shown (Week 14 on)    |      5 | 20%   |    -3.8 | -76.4%    |
| Season, re-scored at today's mix |      3 | 33%   |    -1.9 | -62.0%    |

**🧪 Shadow `nfl_dvp`:** NFL defense vs. position: catches (WR/TE/RB), tight end yards and running back rushing yards scaled by what this defense has allowed that position vs. our projections. Both before Underdog's price is mixed in · started 2026-12-22

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      160 |     0.7154 |     78 |   -10.8 | -13.8%    |
| since it started | shadow    |      160 |     0.7125 |     79 |   -11.8 | -14.9%    |
| all logged lines | live      |      160 |     0.7154 |     78 |   -10.8 | -13.8%    |
| all logged lines | shadow    |      160 |     0.7125 |     79 |   -11.8 | -14.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nfl_attd_mkt25`:** NFL anytime TD trusting the model more: 25% market (live: learned, 77% after Week 14) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      248 |     0.573  |      1 |    -1   | -100.0%   |
| since it started | shadow    |      248 |     0.5791 |     36 |     4.9 | +13.7%    |
| all logged lines | live      |      671 |     0.5737 |      6 |    -3.7 | -61.3%    |
| all logged lines | shadow    |      671 |     0.5767 |     83 |    11.2 | +13.5%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nfl_attd_mkt50`:** NFL anytime TD at a fixed 50% market (live: learned, 77% after Week 14) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      248 |     0.573  |      1 |    -1   | -100.0%   |
| since it started | shadow    |      248 |     0.5749 |     11 |    -1.2 | -10.6%    |
| all logged lines | live      |      671 |     0.5737 |      6 |    -3.7 | -61.3%    |
| all logged lines | shadow    |      671 |     0.5735 |     31 |    -1.3 | -4.2%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nfl_consensus_veto`:** NFL props: no edge when ESPN/Sleeper disagree with the model's side · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |     1079 |     0.6589 |      4 |    -4   | -100.0%   |
| since it started | shadow    |     1079 |     0.6582 |      2 |    -2   | -100.0%   |
| all logged lines | live      |     1719 |     0.6571 |     19 |    -6   | -31.8%    |
| all logged lines | shadow    |     1719 |     0.6562 |     10 |    -5.2 | -51.5%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Your picks:** 75% hit (8 picks) · when you agreed with the model: 6/8

**Week 16 results**
✅ Tank Bigsby receptions 2.5: model under 97% → actual 2
✅ Rashid Shaheed tds 0.5: model under 89% → actual 0
✅ Makai Lemon tds 0.5: model under 88% → actual 0
✅ Myles Price tds 0.5: model under 88% → actual 0
✅ Dallas Goedert tds 0.5: model under 88% → actual 0
✅ Tank Bigsby rec yds 9.5: model under 88% → actual -12
❌ Savion Williams tds 0.5: model under 86% → actual 1
❌ Elijah Sarratt rec yds 9.5: model under 85% → actual 16
❌ Denzel Boston tds 0.5: model under 85% → actual 1
❌ Anthony Richardson rush yds 49.5: model under 84% → actual 83
✅ Dalton Schultz tds 0.5: model under 84% → actual 0
✅ Chig Okonkwo tds 0.5: model under 84% → actual 0
✅ Courtland Sutton tds 0.5: model under 84% → actual 0
❌ Jonnu Smith receptions 1.5: model under 84% → actual 5
✅ Eli Raridon tds 0.5: model under 84% → actual 0
✅ Laquon Treadwell tds 0.5: model under 83% → actual 0
✅ Tyler Higbee tds 0.5: model under 83% → actual 0
✅ Jayden Daniels tds 0.5: model under 83% → actual 0
✅ Kalif Raymond tds 0.5: model under 83% → actual 0
✅ Konata Mumpfield tds 0.5: model under 82% → actual 0
❌ Marvin Harrison Jr. tds 0.5: model under 82% → actual 1
❌ Antonio Williams tds 0.5: model under 82% → actual 1
❌ Mike Gesicki tds 0.5: model under 81% → actual 1
❌ Jonnu Smith rec yds 14.5: model under 81% → actual 35
✅ Caleb Williams tds 0.5: model under 81% → actual 0
✅ Colby Parkinson tds 0.5: model under 81% → actual 0
✅ Xavier Hutchinson tds 0.5: model under 81% → actual 0
✅ Mack Hollins tds 0.5: model under 81% → actual 0
❌ Jalen Coker tds 0.5: model under 81% → actual 1
✅ Ty Johnson rush yds 2.5: model under 81% → actual -2
✅ Hunter Henry tds 0.5: model under 80% → actual 0
✅ Elijah Moore receptions 1.5: model under 80% → actual 0
✅ Seth McGowan tds 0.5: model under 80% → actual 0
✅ KC Concepcion tds 0.5: model under 80% → actual 0
✅ Keon Coleman tds 0.5: model under 80% → actual 0
✅ Stefon Diggs tds 0.5: model under 80% → actual 0
❌ AJ Dillon rush yds 19.5: model under 79% → actual 44
❌ AJ Barner tds 0.5: model under 79% → actual 1
✅ Tommy Tremble tds 0.5: model under 78% → actual 0
❌ Dalton Kincaid tds 0.5: model under 78% → actual 1
❌ Tank Bigsby tds 0.5: model under 78% → actual 1
✅ DeVonta Smith tds 0.5: model under 78% → actual 0
✅ Cooper Kupp tds 0.5: model under 78% → actual 0
✅ Colston Loveland tds 0.5: model under 78% → actual 0
✅ Nico Collins tds 0.5: model under 78% → actual 0
✅ Max Klare receptions 1.5: model under 77% → actual 0
✅ Jaylen Waddle tds 0.5: model under 76% → actual 0
✅ Ben Yurosek rec yds 9.5: model under 76% → actual 0
✅ Josh Jacobs receptions 3.5: model under 76% → actual 2
✅ Kyren Williams tds 0.5: model under 75% → actual 0
✅ Joe Burrow tds 0.5: model under 75% → actual 0
❌ Darnell Washington receptions 2.5: model under 75% → actual 3
❌ Drew Sample receptions 1.5: model under 75% → actual 2
✅ Woody Marks tds 0.5: model under 74% → actual 0
✅ Jordan Addison tds 0.5: model under 74% → actual 0
✅ Quinshon Judkins tds 0.5: model under 74% → actual 0
✅ Jaden Bradley receptions 1.5: model under 74% → actual 0
❌ Cody White rec yds 9.5: model under 74% → actual 23
✅ Harold Fannin Jr. tds 0.5: model under 74% → actual 0
❌ Anthony Gould receptions 2.5: model under 74% → actual 5
❌ Rome Odunze tds 0.5: model under 73% → actual 1
❌ Kyle Monangai receptions 1.5: model under 73% → actual 2
✅ RJ Harvey tds 0.5: model under 73% → actual 0
✅ Rico Dowdle tds 0.5: model under 73% → actual 0
✅ DK Metcalf tds 0.5: model under 73% → actual 0
✅ Luther Burden III tds 0.5: model under 73% → actual 0
❌ Raheim Sanders rush yds 9.5: model over 73% → actual 3
❌ Pat Bryant rec yds 60.5: model under 73% → actual 131
❌ Samaje Perine receptions 1.5: model under 72% → actual 3
✅ Kirk Cousins rush yds 0.5: model over 72% → actual 1
❌ Savion Williams rec yds 36.5: model under 72% → actual 105
❌ Pat Bryant receptions 4.5: model under 72% → actual 10
❌ Pat Bryant tds 0.5: model under 72% → actual 1
✅ T.J. Hockenson tds 0.5: model under 71% → actual 0
✅ Breece Hall tds 0.5: model under 71% → actual 0
❌ Tyler Warren tds 0.5: model under 71% → actual 1
✅ Xavier Hutchinson receptions 3.5: model under 71% → actual 3
✅ Anthony Richardson pass yds 196.5: model over 71% → actual 203
✅ Matthew Stafford pass tds 1.5: model under 71% → actual 0
✅ Woody Marks receptions 2.5: model under 71% → actual 2
❌ Samaje Perine tds 0.5: model under 71% → actual 2
❌ Anthony Richardson tds 0.5: model under 70% → actual 1
✅ Shedeur Sanders rush yds 25.5: model under 70% → actual 14
❌ Justice Hill tds 0.5: model under 70% → actual 1
✅ Josh Allen rush yds 45.5: model under 70% → actual 25
❌ Garrett Wilson tds 0.5: model under 70% → actual 1
❌ RJ Harvey rush yds 20.5: model under 70% → actual 33
✅ Jacoby Brissett rush yds 5.5: model over 70% → actual 13
✅ Ty Johnson rec yds 19.5: model under 69% → actual 15
✅ Max Klare rec yds 10.5: model under 69% → actual 0
❌ Ja'Kobi Lane rec yds 39.5: model under 69% → actual 78
✅ Dallas Goedert receptions 3.5: model under 69% → actual 3
✅ Shedeur Sanders pass tds 1.5: model under 69% → actual 1
✅ Tommy Tremble rec yds 39.5: model under 69% → actual 0
❌ Omar Cooper Jr. receptions 2.5: model under 68% → actual 4
✅ Tee Higgins rec yds 74.5: model under 68% → actual 3
✅ Nico Collins receptions 4.5: model under 68% → actual 3
✅ Tetairoa McMillan tds 0.5: model under 67% → actual 0
❌ Omar Cooper Jr. rec yds 29.5: model under 67% → actual 62
✅ Luther Burden III receptions 4.5: model under 67% → actual 3
❌ Denzel Boston rec yds 39.5: model under 67% → actual 79
❌ Anthony Gould rec yds 33.5: model under 67% → actual 53
❌ Khalil Shakir tds 0.5: model under 67% → actual 1
✅ Hunter Henry rec yds 33.5: model under 66% → actual 17
✅ KC Concepcion receptions 4.5: model under 66% → actual 3
✅ Anthony Richardson completions 17.5: model over 66% → actual 18
✅ Rome Odunze rec yds 60.5: model under 66% → actual 16
✅ Eli Raridon receptions 2.5: model under 66% → actual 0
✅ Sam Darnold rush yds 4.5: model under 66% → actual 3
❌ Matthew Golden tds 0.5: model under 66% → actual 1
❌ Dalton Kincaid rec yds 39.5: model under 66% → actual 51
❌ T.J. Hockenson rec yds 48.5: model under 66% → actual 54
✅ Josh Jacobs rec yds 19.5: model under 65% → actual 7
✅ Jaylen Warren tds 0.5: model under 65% → actual 0
❌ D'Andre Swift rush yds 46.5: model under 65% → actual 63
❌ Aaron Jones receptions 2.5: model under 65% → actual 3
✅ James Cook rush yds 99.5: model under 65% → actual 56
✅ Jacoby Brissett pass tds 1.5: model under 65% → actual 1
✅ Germie Bernard receptions 2.5: model over 65% → actual 3
✅ Quinshon Judkins rush yds 36.5: model under 65% → actual 36
✅ Matthew Golden receptions 5.5: model under 65% → actual 4
❌ Jacory Croskey-Merritt tds 0.5: model under 65% → actual 1
✅ Jacoby Brissett pass yds 228.5: model under 65% → actual 217
✅ Tommy DeVito pass tds 1.5: model under 65% → actual 0
❌ Tetairoa McMillan receptions 5.5: model under 65% → actual 10
✅ D'Andre Swift receptions 2.5: model under 65% → actual 2
✅ Zay Flowers tds 0.5: model under 64% → actual 0
❌ Ray Davis rush yds 1.5: model under 64% → actual 3
✅ Josh Allen tds 0.5: model under 64% → actual 0
✅ Courtland Sutton receptions 2.5: model under 64% → actual 1
❌ James Cook receptions 1.5: model under 64% → actual 4
❌ Savion Williams receptions 2.5: model under 64% → actual 6
✅ Matthew Stafford completions 18.5: model over 64% → actual 24
✅ Breece Hall receptions 2.5: model under 64% → actual 2
✅ Tyler Warren receptions 4.5: model over 64% → actual 7
❌ Konata Mumpfield rec yds 43.5: model under 64% → actual 73
❌ Darnell Washington rec yds 21.5: model under 64% → actual 29
✅ Tyler Warren rec yds 44.5: model over 64% → actual 83
✅ Aaron Jones tds 0.5: model under 63% → actual 0
❌ Jordan Love pass yds 269.5: model under 63% → actual 270
✅ Josh Jacobs tds 0.5: model under 63% → actual 0
✅ Justin Jefferson tds 0.5: model under 63% → actual 0
❌ Antonio Williams rec yds 42.5: model under 63% → actual 103
❌ Bryce Young rush yds 4.5: model under 63% → actual 24
❌ DJ Moore tds 0.5: model under 63% → actual 1
✅ Christian Watson tds 0.5: model under 63% → actual 0
✅ Josh Jacobs rush yds 54.5: model under 63% → actual 29
❌ T.J. Hockenson receptions 4.5: model under 63% → actual 6
❌ Rico Dowdle receptions 1.5: model over 63% → actual 1
✅ Tommy Tremble receptions 3.5: model under 63% → actual 0
✅ Matthew Golden rec yds 79.5: model under 63% → actual 65
❌ Ja'Kobi Lane receptions 2.5: model under 63% → actual 5
❌ C.J. Stroud rush yds 12.5: model under 62% → actual 15
✅ Jordan Addison rec yds 49.5: model under 62% → actual 24
❌ Michael Pittman receptions 1.5: model over 62% → actual 1
✅ Mike Gesicki rec yds 22.5: model under 62% → actual 11
❌ Braelon Allen tds 0.5: model under 62% → actual 1
❌ Dalton Kincaid receptions 3.5: model under 62% → actual 7
❌ Aaron Jones rec yds 16.5: model under 62% → actual 24
✅ Hunter Henry receptions 3.5: model under 62% → actual 2
❌ Samaje Perine rush yds 24.5: model under 62% → actual 137
✅ Joe Burrow rush yds 7.5: model over 62% → actual 8
✅ Rachaad White receptions 1.5: model under 62% → actual 1
❌ Jordan Love rush yds 4.5: model over 62% → actual 4
✅ Rico Dowdle rush yds 37.5: model under 62% → actual 20
✅ Kyle Monangai tds 0.5: model under 61% → actual 0
❌ Bo Nix rush yds 8.5: model over 61% → actual 0
✅ Mitchell Evans rec yds 15.5: model under 61% → actual 0
✅ Colston Loveland receptions 3.5: model under 61% → actual 3
✅ Bryce Young pass tds 1.5: model under 61% → actual 1
❌ Keon Coleman receptions 1.5: model over 61% → actual 1
✅ Jordan Mason tds 0.5: model under 61% → actual 0
✅ Tutu Atwell receptions 1.5: model under 61% → actual 1
✅ Germie Bernard rec yds 24.5: model over 61% → actual 53
❌ Marvin Harrison Jr. receptions 2.5: model under 61% → actual 6
❌ Kenyon Sadiq rec yds 20.5: model under 61% → actual 30
✅ Joe Burrow completions 25.5: model under 61% → actual 17
✅ KC Concepcion rec yds 49.5: model under 61% → actual 25
❌ Kirk Cousins completions 23.5: model under 61% → actual 27
❌ Jonathan Taylor rush yds 57.5: model under 61% → actual 62
❌ Jack Endries rec yds 10.5: model under 60% → actual 12
❌ Justice Hill receptions 2.5: model over 60% → actual 1
✅ Tee Higgins receptions 4.5: model under 60% → actual 1
✅ Luther Burden III rec yds 49.5: model under 60% → actual 22
✅ Christian Watson rec yds 75.5: model under 60% → actual 57
✅ Anthony Richardson pass tds 1.5: model under 60% → actual 1
✅ Chris Brooks rush yds 6.5: model under 60% → actual 0
✅ Eli Raridon rec yds 24.5: model under 60% → actual 0
❌ Blake Corum tds 0.5: model under 60% → actual 1
✅ Myles Price receptions 1.5: model under 60% → actual 1
✅ DJ Moore receptions 4.5: model under 60% → actual 3
✅ Dawson Knox receptions 1.5: model under 60% → actual 0
✅ Romeo Doubs rec yds 29.5: model under 60% → actual 7
❌ C.J. Stroud pass tds 1.5: model under 60% → actual 2
✅ Jalen Coker rec yds 49.5: model under 60% → actual 38
❌ Myles Price rec yds 13.5: model under 59% → actual 23
✅ Jayden Daniels pass tds 0.5: model over 59% → actual 1
❌ D'Andre Swift tds 0.5: model under 59% → actual 2
❌ Jerry Jeudy receptions 1.5: model over 59% → actual 1
✅ Nico Collins rec yds 48.5: model under 59% → actual 8
✅ Rhamondre Stevenson rec yds 19.5: model under 59% → actual 19
✅ Chuba Hubbard tds 0.5: model over 59% → actual 1
❌ Shedeur Sanders pass yds 229.5: model under 59% → actual 232
❌ Jonathon Brooks rush yds 19.5: model under 59% → actual 25
✅ Mack Hollins rec yds 33.5: model under 58% → actual 0
✅ Caleb Williams completions 21.5: model under 58% → actual 17
❌ Jordan Addison receptions 3.5: model under 58% → actual 5
✅ Laquon Treadwell receptions 2.5: model under 58% → actual 2
❌ Khalil Shakir rec yds 59.5: model under 58% → actual 103
✅ Chig Okonkwo rec yds 30.5: model under 58% → actual 26
❌ DJ Moore rec yds 55.5: model under 58% → actual 70
❌ Breece Hall rush yds 39.5: model under 58% → actual 65
✅ Rhamondre Stevenson tds 0.5: model under 58% → actual 0
❌ Marvin Harrison Jr. rec yds 28.5: model under 58% → actual 66
❌ D'Andre Swift rec yds 14.5: model under 58% → actual 17
❌ Jonathan Taylor tds 0.5: model under 58% → actual 1
❌ Makai Lemon receptions 3.5: model under 58% → actual 4
✅ Chig Okonkwo receptions 3.5: model under 58% → actual 2
✅ Kyren Williams receptions 2.5: model over 58% → actual 6
✅ Caleb Williams rush yds 19.5: model under 58% → actual 6
✅ Blake Corum rec yds 10.5: model under 57% → actual 9
❌ Jayden Daniels pass yds 187.5: model under 57% → actual 218
❌ Matthew Hibner rec yds 10.5: model under 57% → actual 18
✅ Kalif Raymond receptions 2.5: model under 57% → actual 2
✅ Caleb Williams pass yds 233.5: model under 57% → actual 120
❌ Konata Mumpfield receptions 3.5: model under 57% → actual 6
✅ Woody Marks rec yds 11.5: model under 57% → actual 11
❌ Stefon Diggs receptions 3.5: model over 57% → actual 1
❌ Jaylen Waddle receptions 3.5: model under 57% → actual 5
❌ Harold Fannin Jr. rec yds 53.5: model under 57% → actual 59
❌ Kyle Monangai rush yds 45.5: model under 57% → actual 54
❌ Jordan Love pass tds 1.5: model under 57% → actual 2
❌ Jaxon Smith-Njigba rec yds 99.5: model under 57% → actual 121
✅ Dalton Schultz receptions 2.5: model under 57% → actual 0
✅ Tanner McKee completions 18.5: model under 57% → actual 14
✅ Chuba Hubbard rec yds 19.5: model under 57% → actual 13
✅ Andrei Iosivas receptions 1.5: model under 57% → actual 0
✅ Romeo Doubs receptions 2.5: model under 57% → actual 1
✅ Adonai Mitchell receptions 2.5: model under 57% → actual 0
✅ Sam Darnold pass tds 1.5: model under 57% → actual 1
❌ Matthew Stafford rush yds 0.5: model over 57% → actual 0
✅ Xavier Hutchinson rec yds 30.5: model under 57% → actual 5
❌ Jaylen Waddle rec yds 39.5: model under 57% → actual 49
✅ Colby Parkinson receptions 4.5: model under 57% → actual 4
✅ Justin Jefferson rec yds 78.5: model under 56% → actual 59
❌ Corey Kiner rush yds 19.5: model under 56% → actual 24
❌ Blake Corum rush yds 73.5: model over 56% → actual 56
❌ Jonathan Taylor rec yds 24.5: model over 56% → actual 3
❌ Antonio Williams receptions 3.5: model under 56% → actual 5
✅ Makai Lemon rec yds 24.5: model over 56% → actual 34
❌ Tetairoa McMillan rec yds 69.5: model under 56% → actual 117
✅ Ja'Marr Chase rec yds 95.5: model under 56% → actual 30
❌ Tee Higgins tds 0.5: model under 56% → actual 1
✅ Caleb Williams pass tds 1.5: model under 56% → actual 1
✅ Jordan Love completions 21.5: model under 56% → actual 21
✅ Zay Flowers receptions 5.5: model under 56% → actual 5
✅ Justin Jefferson receptions 6.5: model under 56% → actual 6
✅ John Metchie III receptions 1.5: model under 56% → actual 0
❌ Dallas Goedert rec yds 25.5: model under 56% → actual 39
✅ Rome Odunze receptions 3.5: model under 56% → actual 2
✅ Mason Taylor receptions 2.5: model under 56% → actual 2
❌ Jordan Mason rush yds 45.5: model under 56% → actual 52
❌ Garrett Wilson receptions 4.5: model under 56% → actual 7
✅ Rhamondre Stevenson receptions 2.5: model over 56% → actual 4
✅ Dylan Sampson rec yds 19.5: model under 56% → actual 18
❌ RJ Harvey rec yds 31.5: model under 56% → actual 49
✅ Mack Hollins receptions 3.5: model under 56% → actual 0
✅ Colby Parkinson rec yds 29.5: model over 56% → actual 30
✅ Colston Loveland rec yds 30.5: model under 56% → actual 22
✅ Rashid Shaheed rec yds 16.5: model under 56% → actual 11
✅ Seth McGowan rush yds 21.5: model under 56% → actual 21
❌ Tyler Higbee receptions 2.5: model over 56% → actual 2
❌ Cooper Kupp rec yds 19.5: model over 55% → actual 12
✅ Geno Smith pass tds 1.5: model under 55% → actual 1
✅ Mason Taylor rec yds 24.5: model under 55% → actual 15
❌ Khalil Shakir receptions 4.5: model under 55% → actual 7
❌ Mark Andrews rec yds 24.5: model under 55% → actual 39
✅ Austin Ekeler rush yds 15.5: model under 55% → actual 9
✅ Jaylen Warren rec yds 17.5: model under 55% → actual 8
❌ C.J. Stroud pass yds 219.5: model over 55% → actual 114
❌ Andrei Iosivas rec yds 10.5: model over 55% → actual 0
❌ Joe Burrow pass tds 2.5: model under 55% → actual 4
✅ Chris Brooks rec yds 9.5: model under 55% → actual 0
❌ Quinshon Judkins receptions 1.5: model over 55% → actual 1
✅ Van Jefferson rec yds 8.5: model under 55% → actual 0
✅ Sam Darnold pass yds 223.5: model under 55% → actual 173
✅ Kirk Cousins pass yds 244.5: model under 55% → actual 231
✅ Rico Dowdle rec yds 8.5: model over 55% → actual 11
✅ Joe Burrow pass yds 294.5: model under 55% → actual 117
❌ Tank Bigsby rush yds 54.5: model under 55% → actual 69
❌ AJ Barner rec yds 19.5: model over 55% → actual 12
✅ Bo Nix pass tds 1.5: model under 55% → actual 1
✅ Derrick Henry rush yds 59.5: model under 55% → actual 24
❌ Denzel Boston receptions 2.5: model under 54% → actual 5
❌ Dylan Sampson rush yds 14.5: model under 54% → actual 28
❌ Jacoby Brissett completions 19.5: model under 54% → actual 22
✅ Rachaad White rush yds 4.5: model under 54% → actual 0
❌ Laquon Treadwell rec yds 29.5: model under 54% → actual 33
❌ Jonathan Taylor receptions 3.5: model over 54% → actual 1
✅ Matthew Stafford pass yds 200.5: model under 54% → actual 191
✅ RJ Harvey receptions 3.5: model over 54% → actual 5
❌ Jaylen Warren rush yds 54.5: model over 54% → actual 23
✅ Zay Flowers rec yds 68.5: model under 54% → actual 59
✅ Josh Allen completions 20.5: model over 54% → actual 26
❌ Jaxon Smith-Njigba receptions 6.5: model under 54% → actual 9
✅ DK Metcalf rec yds 43.5: model over 54% → actual 47
✅ Kirk Cousins pass tds 1.5: model under 53% → actual 0
❌ AJ Barner receptions 2.5: model under 53% → actual 3
✅ Kyren Williams rush yds 19.5: model under 53% → actual 14
✅ Jaylen Warren receptions 2.5: model under 53% → actual 1
✅ DeMario Douglas receptions 2.5: model under 53% → actual 1
❌ John Metchie III rec yds 10.5: model over 53% → actual 0
✅ Kyren Williams rec yds 14.5: model over 53% → actual 32
✅ Bo Nix pass yds 231.5: model over 53% → actual 311
❌ Bryce Young pass yds 228.5: model over 53% → actual 172
✅ Justice Hill rec yds 19.5: model under 53% → actual 1
✅ Josh Allen pass tds 1.5: model over 53% → actual 3
❌ Christian Watson receptions 4.5: model over 53% → actual 4
❌ Derrick Henry receptions 1.5: model over 53% → actual 0
❌ Sam Darnold completions 18.5: model under 53% → actual 19
✅ Tommy DeVito rush yds 11.5: model under 53% → actual 0
❌ James Cook tds 0.5: model over 53% → actual 0
❌ Garrett Wilson rec yds 54.5: model under 53% → actual 126
✅ DeVonta Smith receptions 4.5: model under 53% → actual 3
✅ DK Metcalf receptions 3.5: model over 53% → actual 4
❌ Jonah Coleman tds 0.5: model over 53% → actual 0
✅ Tyler Higbee rec yds 27.5: model under 53% → actual 24
❌ Rashid Shaheed receptions 1.5: model under 52% → actual 2
❌ Jacory Croskey-Merritt rush yds 49.5: model under 52% → actual 128
❌ Chuba Hubbard rush yds 79.5: model under 52% → actual 124
❌ Ja'Marr Chase tds 0.5: model under 52% → actual 1
✅ Cooper Kupp receptions 2.5: model under 52% → actual 1
✅ Dawson Knox rec yds 9.5: model under 52% → actual 0
❌ Josh Allen pass yds 240.5: model under 52% → actual 291
✅ Tommy DeVito pass yds 189.5: model under 52% → actual 49
✅ Mike Gesicki receptions 1.5: model under 52% → actual 1
❌ Chuba Hubbard receptions 2.5: model over 52% → actual 2
❌ Tommy DeVito completions 18.5: model over 52% → actual 9
✅ Austin Ekeler receptions 1.5: model under 52% → actual 1
✅ DeVonta Smith rec yds 55.5: model under 52% → actual 44
❌ Ashton Dulin rec yds 14.5: model under 52% → actual 23
❌ Jaxon Smith-Njigba tds 0.5: model under 52% → actual 1
✅ Dylan Sampson receptions 2.5: model over 52% → actual 4
❌ Braelon Allen rush yds 59.5: model under 52% → actual 105
✅ Geno Smith completions 19.5: model under 52% → actual 3
❌ Kalif Raymond rec yds 19.5: model over 52% → actual 7
✅ Tutu Atwell rec yds 9.5: model over 52% → actual 15
✅ DeMario Douglas rec yds 24.5: model under 51% → actual 3
❌ Tanner McKee pass tds 0.5: model over 51% → actual 0
❌ Tanner McKee rush yds 7.5: model over 51% → actual 5
❌ Dalton Schultz rec yds 19.5: model over 51% → actual 0
✅ Stefon Diggs rec yds 40.5: model under 51% → actual 7
✅ Bo Nix completions 22.5: model over 51% → actual 28
✅ Evan Engram rec yds 15.5: model under 51% → actual 0
✅ Mark Andrews receptions 2.5: model over 51% → actual 5
❌ Evan Engram receptions 1.5: model over 51% → actual 0
✅ Woody Marks rush yds 38.5: model over 51% → actual 68
❌ Derrick Henry tds 0.5: model over 51% → actual 0
✅ Jayden Daniels completions 18.5: model under 51% → actual 13
✅ Jerry Jeudy rec yds 18.5: model under 51% → actual 12
✅ Blake Corum receptions 1.5: model over 51% → actual 3
✅ Adonai Mitchell rec yds 29.5: model under 51% → actual 0
✅ Eli Stowers rec yds 10.5: model under 51% → actual 0
✅ Harold Fannin Jr. receptions 4.5: model over 51% → actual 5
✅ Rhamondre Stevenson rush yds 65.5: model under 51% → actual 25
✅ Shedeur Sanders completions 20.5: model over 51% → actual 23
❌ C.J. Stroud completions 20.5: model over 51% → actual 16
❌ Geno Smith pass yds 211.5: model over 50% → actual 35
❌ Aaron Jones rush yds 33.5: model under 50% → actual 71
❌ Ja'Marr Chase receptions 6.5: model over 50% → actual 5
✅ Geno Smith rush yds 4.5: model under 50% → actual 0
❌ Bryce Young completions 21.5: model over 50% → actual 18
✅ Jalen Coker receptions 3.5: model over 50% → actual 5
❌ Keon Coleman rec yds 19.5: model over 50% → actual 12
❌ Jayden Daniels rush yds 26.5: model over 50% → actual 7
❌ Tanner McKee pass yds 179.5: model over 50% → actual 119
❌ Jonah Coleman rush yds 49.5: model over 50% → actual 30
✅ Justice Hill rush yds 27.5: model over 50% → actual 102
✅ Courtland Sutton rec yds 19.5: model under 50% → actual 8
