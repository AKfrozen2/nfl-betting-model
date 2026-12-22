## Your logged prop lines
_2354 graded lines (0 pushes) · weeks [11, 12, 13, 14, 15]_

**Model's side hit rate by confidence** (Underdog break-even is roughly 55–58% per pick, depending on entry type):

| bucket   |   lines | model_hit_rate   | avg_model_conf   |
|:---------|--------:|:-----------------|:-----------------|
| <55%     |     534 | 52%              | 52%              |
| 55–60%   |     526 | 50%              | 57%              |
| 60%+     |    1294 | 61%              | 71%              |

**Money test at your multipliers** (bets the version would flag, EV over +5%; this is what matters, not hit rate):

| version                   |   bets | hit   |   units | per_bet   |
|:--------------------------|-------:|:------|--------:|:----------|
| Model alone               |    934 | 49%   |   -91.4 | -9.8%     |
| Market-adjusted (learned) |     18 | 56%   |    -0.2 | -1.1%     |

**💵 Real money: anytime TD edges only** (1 unit per bet). _As shown_ = the % the bot showed you when you logged it. _Re-scored_ = every TD line run through today's learned mix, including weeks before the bot showed it (a what-if, not bets you saw):

| period                           |   bets | hit   |   units | per_bet   |
|:---------------------------------|-------:|:------|--------:|:----------|
| Week 15 (as shown)               |      1 | 0%    |    -1   | -100.0%   |
| Season, as shown (Week 14 on)    |      5 | 20%   |    -3.8 | -76.4%    |
| Season, re-scored at today's mix |      3 | 33%   |    -1.9 | -62.0%    |

**🧪 Shadow `nfl_attd_mkt25`:** NFL anytime TD trusting the model more: 25% market (live: learned, 77% after Week 14) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      166 |     0.5547 |      1 |    -1   | -100.0%   |
| since it started | shadow    |      166 |     0.5603 |     26 |     1.9 | +7.3%     |
| all logged lines | live      |      584 |     0.5714 |      6 |    -3.7 | -61.3%    |
| all logged lines | shadow    |      584 |     0.5744 |     73 |     8.1 | +11.2%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nfl_attd_mkt50`:** NFL anytime TD at a fixed 50% market (live: learned, 77% after Week 14) · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      166 |     0.5547 |      1 |    -1   | -100.0%   |
| since it started | shadow    |      166 |     0.5562 |      8 |    -2.2 | -27.1%    |
| all logged lines | live      |      584 |     0.5714 |      6 |    -3.7 | -61.3%    |
| all logged lines | shadow    |      584 |     0.5711 |     28 |    -2.3 | -8.2%     |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**🧪 Shadow `nfl_consensus_veto`:** NFL props: no edge when ESPN/Sleeper disagree with the model's side · started 2026-12-15

| lines            | version   |   graded |   log loss |   bets |   units | per bet   |
|:-----------------|:----------|---------:|-----------:|-------:|--------:|:----------|
| since it started | live      |      701 |     0.6575 |      4 |    -4   | -100.0%   |
| since it started | shadow    |      701 |     0.6563 |      2 |    -2   | -100.0%   |
| all logged lines | live      |     1329 |     0.6564 |     18 |    -6.9 | -38.4%    |
| all logged lines | shadow    |     1329 |     0.6547 |      9 |    -6   | -66.9%    |
_Lower log loss = more accurate. Earlier lines are re-scored from what was logged then; 'since it started' is the clean test. Promote only after a few hundred graded lines._

**Your picks:** 75% hit (8 picks) · when you agreed with the model: 6/8

**Week 15 results**
❌ Sean Tucker rush yds 67.5: model under 99% → actual 93
✅ Josh Williams rush yds 19.5: model under 97% → actual 7
✅ Jonnu Smith tds 0.5: model under 95% → actual 0
✅ Josh Williams tds 0.5: model under 94% → actual 0
✅ Isaac TeSlaa tds 0.5: model under 92% → actual 0
✅ Ja'Kobi Lane tds 0.5: model under 92% → actual 0
❌ Joe Milton III tds 0.5: model under 92% → actual 1
✅ Sam Roush tds 0.5: model under 91% → actual 0
❌ Hunter Henry tds 0.5: model under 90% → actual 1
✅ Kaytron Allen tds 0.5: model under 90% → actual 0
✅ Anthony Richardson rush yds 49.5: model under 90% → actual 46
✅ Simi Fehoko tds 0.5: model under 90% → actual 0
✅ Noah Gray tds 0.5: model under 90% → actual 0
✅ Van Jefferson tds 0.5: model under 90% → actual 0
✅ Jaylen Wright tds 0.5: model under 89% → actual 0
✅ Cyrus Allen tds 0.5: model under 89% → actual 0
❌ Jonnu Smith receptions 1.5: model under 88% → actual 2
✅ Anthony Gould tds 0.5: model under 88% → actual 0
✅ Bam Knight tds 0.5: model under 88% → actual 0
✅ Mark Andrews tds 0.5: model under 88% → actual 0
✅ Greg Dulcich tds 0.5: model under 88% → actual 0
✅ Darnell Washington tds 0.5: model under 88% → actual 0
✅ J.K. Dobbins tds 0.5: model under 87% → actual 0
✅ Mitchell Evans tds 0.5: model under 87% → actual 0
✅ Makai Lemon tds 0.5: model under 87% → actual 0
✅ Rashid Shaheed tds 0.5: model under 87% → actual 0
❌ Treylon Burks tds 0.5: model under 87% → actual 1
✅ Chris Bell tds 0.5: model under 87% → actual 0
✅ Evan Engram tds 0.5: model under 87% → actual 0
✅ Denzel Boston tds 0.5: model under 87% → actual 0
✅ Xavier Restrepo tds 0.5: model under 86% → actual 0
✅ Patrick Mahomes tds 0.5: model under 86% → actual 0
✅ David Njoku tds 0.5: model under 86% → actual 0
❌ Sean Tucker tds 0.5: model under 86% → actual 2
✅ Jonnu Smith rec yds 15.5: model under 86% → actual 13
❌ Josh Williams rec yds 14.5: model under 85% → actual 35
✅ Xavier Worthy tds 0.5: model under 85% → actual 0
✅ Malik Willis tds 0.5: model under 85% → actual 0
✅ Ryan Flournoy tds 0.5: model under 85% → actual 0
✅ Kaytron Allen rush yds 43.5: model under 85% → actual 7
✅ Laquon Treadwell tds 0.5: model under 84% → actual 0
✅ Bo Nix tds 0.5: model under 84% → actual 0
❌ Sam Roush receptions 2.5: model under 84% → actual 3
✅ Shedeur Sanders tds 0.5: model under 84% → actual 0
✅ Jordyn Tyson tds 0.5: model under 83% → actual 0
✅ Caleb Douglas tds 0.5: model under 83% → actual 0
❌ Quinn Ewers rush yds 6.5: model under 83% → actual 7
✅ Germie Bernard tds 0.5: model under 83% → actual 0
✅ Michael Mayer tds 0.5: model under 83% → actual 0
❌ Gunnar Helm tds 0.5: model under 82% → actual 1
✅ Omar Cooper Jr. tds 0.5: model under 82% → actual 0
✅ Courtland Sutton tds 0.5: model under 82% → actual 0
✅ Dalton Schultz tds 0.5: model under 82% → actual 0
✅ Sam LaPorta tds 0.5: model under 82% → actual 0
✅ Devaughn Vele tds 0.5: model under 82% → actual 0
✅ Malachi Fields tds 0.5: model under 82% → actual 0
✅ Quentin Johnston tds 0.5: model under 82% → actual 0
❌ Mason Taylor tds 0.5: model under 82% → actual 1
✅ Josh Downs tds 0.5: model under 82% → actual 0
✅ Tank Dell tds 0.5: model under 82% → actual 0
✅ Rashee Rice tds 0.5: model under 81% → actual 0
✅ Jakobi Meyers tds 0.5: model under 81% → actual 0
❌ Jared Goff rush yds 2.5: model over 81% → actual -1
✅ Mike Gesicki tds 0.5: model under 81% → actual 0
❌ Kyle Pitts tds 0.5: model under 81% → actual 1
✅ Anthony Gould receptions 2.5: model under 81% → actual 2
❌ Marvin Harrison Jr. tds 0.5: model under 81% → actual 1
✅ Sam Roush rec yds 24.5: model under 80% → actual 22
✅ Savion Williams tds 0.5: model under 80% → actual 0
❌ Cooper Kupp tds 0.5: model under 79% → actual 1
❌ Antonio Williams tds 0.5: model under 79% → actual 1
❌ Zachariah Branch receptions 2.5: model under 79% → actual 3
❌ Jaylen Waddle tds 0.5: model under 79% → actual 1
✅ Saquon Barkley tds 0.5: model under 79% → actual 0
❌ Harrison Wallace III tds 0.5: model under 79% → actual 1
✅ Xavier Gipson rec yds 4.5: model under 79% → actual 0
✅ KC Concepcion tds 0.5: model under 79% → actual 0
❌ Tre Tucker tds 0.5: model under 79% → actual 1
✅ Justice Hill tds 0.5: model under 79% → actual 0
❌ Elijah Moore receptions 1.5: model under 78% → actual 2
✅ Ladd McConkey receptions 5.5: model under 78% → actual 3
✅ Austin Ekeler tds 0.5: model under 78% → actual 0
❌ Jordan Addison tds 0.5: model under 78% → actual 1
✅ Keenan Allen tds 0.5: model under 78% → actual 0
✅ Pat Freiermuth tds 0.5: model under 78% → actual 0
✅ Dylan Sampson tds 0.5: model under 78% → actual 0
✅ Rico Dowdle tds 0.5: model under 78% → actual 0
✅ Chig Okonkwo tds 0.5: model under 78% → actual 0
❌ Tommy Tremble rec yds 49.5: model under 78% → actual 50
❌ Konata Mumpfield tds 0.5: model under 78% → actual 1
❌ Bhayshul Tuten rush yds 69.5: model under 77% → actual 70
✅ Jayden Daniels tds 0.5: model under 77% → actual 0
✅ Jalen McMillan tds 0.5: model under 77% → actual 0
❌ Elic Ayomanor tds 0.5: model under 77% → actual 1
❌ Kedon Slovis pass yds 199.5: model over 77% → actual 117
✅ Kalif Raymond tds 0.5: model under 76% → actual 0
✅ AJ Barner tds 0.5: model under 76% → actual 0
✅ DK Metcalf tds 0.5: model under 76% → actual 0
✅ Rhamondre Stevenson tds 0.5: model under 76% → actual 0
❌ Xavier Restrepo receptions 3.5: model under 76% → actual 8
❌ Tommy Tremble tds 0.5: model under 76% → actual 1
✅ Xavier Hutchinson tds 0.5: model under 76% → actual 0
❌ Chris Olave tds 0.5: model under 76% → actual 1
✅ Parker Washington tds 0.5: model under 76% → actual 0
✅ Kedon Slovis rush yds 9.5: model under 76% → actual 0
❌ Pat Bryant tds 0.5: model under 75% → actual 1
✅ Jameson Williams tds 0.5: model under 75% → actual 0
✅ Justin Herbert tds 0.5: model under 75% → actual 0
✅ Chris Godwin Jr. tds 0.5: model under 75% → actual 0
✅ Ladd McConkey tds 0.5: model under 75% → actual 0
✅ Christian McCaffrey tds 1.5: model under 75% → actual 1
❌ Adam Trautman receptions 1.5: model under 75% → actual 3
❌ Savion Williams receptions 2.5: model under 75% → actual 5
✅ Dalton Kincaid tds 0.5: model under 75% → actual 0
✅ Kirk Cousins rush yds 0.5: model over 75% → actual 3
❌ Rhamondre Stevenson receptions 3.5: model under 75% → actual 4
❌ Malik Nabers tds 0.5: model under 74% → actual 1
✅ Cam Ward tds 0.5: model under 74% → actual 0
✅ Ladd McConkey rec yds 69.5: model under 74% → actual 33
✅ Jacoby Brissett pass tds 1.5: model under 74% → actual 0
✅ Evan Engram receptions 2.5: model under 74% → actual 2
✅ RJ Harvey tds 0.5: model under 74% → actual 0
✅ Tyler Allgeier tds 0.5: model under 74% → actual 0
❌ Hunter Henry rec yds 29.5: model under 74% → actual 40
❌ Anthony Richardson tds 0.5: model under 74% → actual 1
❌ Ben Yurosek rec yds 7.5: model under 74% → actual 20
✅ Spencer Rattler rush yds 18.5: model under 74% → actual 14
❌ Travis Etienne tds 0.5: model under 74% → actual 1
✅ Harold Fannin Jr. tds 0.5: model under 74% → actual 0
❌ Josh Jacobs rush yds 65.5: model under 74% → actual 82
✅ Jalen Coker tds 0.5: model under 73% → actual 0
✅ Travis Kelce tds 0.5: model under 73% → actual 0
✅ Emmett Johnson tds 0.5: model under 73% → actual 0
❌ Garrett Wilson tds 0.5: model under 73% → actual 1
✅ Stefon Diggs tds 0.5: model under 73% → actual 0
❌ Caleb Williams rush yds 19.5: model under 73% → actual 48
❌ Jaylen Wright rush yds 20.5: model under 73% → actual 36
❌ T.J. Hockenson tds 0.5: model under 72% → actual 1
❌ Rhamondre Stevenson rec yds 18.5: model under 72% → actual 43
✅ Drake London tds 0.5: model under 72% → actual 0
❌ Eli Raridon rec yds 19.5: model under 72% → actual 75
✅ Mike Evans tds 0.5: model under 72% → actual 0
✅ Joe Burrow tds 0.5: model under 72% → actual 0
❌ J.K. Dobbins rush yds 22.5: model under 72% → actual 53
✅ Tyler Warren tds 0.5: model under 72% → actual 0
✅ Jaylen Wright receptions 1.5: model under 72% → actual 0
❌ Saquon Barkley receptions 1.5: model under 72% → actual 2
✅ Colby Parkinson tds 0.5: model under 72% → actual 0
✅ Adonai Mitchell tds 0.5: model under 72% → actual 0
✅ Bam Knight rush yds 24.5: model under 72% → actual 18
✅ Xavier Gipson receptions 0.5: model under 72% → actual 0
✅ Nico Collins tds 0.5: model under 72% → actual 0
✅ Nico Collins rec yds 69.5: model under 71% → actual 37
✅ Zay Flowers tds 0.5: model under 71% → actual 0
✅ Patrick Mahomes rush yds 4.5: model over 71% → actual 21
✅ Makai Lemon receptions 2.5: model over 71% → actual 4
❌ Jacoby Brissett completions 21.5: model under 71% → actual 23
✅ CJ Daniels receptions 1.5: model under 71% → actual 1
✅ Samaje Perine tds 0.5: model under 70% → actual 0
❌ Bhayshul Tuten tds 0.5: model under 70% → actual 1
✅ Shedeur Sanders pass tds 1.5: model under 70% → actual 0
✅ Amon-Ra St. Brown tds 0.5: model under 70% → actual 0
✅ Jared Goff pass tds 1.5: model under 70% → actual 0
✅ Ted Hurst III receptions 3.5: model under 70% → actual 3
✅ Drake London receptions 6.5: model under 70% → actual 0
❌ Ashton Jeanty tds 0.5: model under 70% → actual 1
✅ Cade Otton tds 0.5: model under 70% → actual 0
❌ Anthony Richardson pass yds 199.5: model over 70% → actual 145
✅ Brock Bowers tds 0.5: model under 70% → actual 0
✅ D'Andre Swift rush yds 46.5: model under 70% → actual 25
✅ Emanuel Wilson tds 0.5: model under 69% → actual 0
❌ Tee Higgins rec yds 72.5: model under 69% → actual 96
✅ Tyler Allgeier rush yds 54.5: model under 69% → actual 48
✅ Ty Johnson rush yds 1.5: model under 69% → actual 0
✅ Tyler Higbee tds 0.5: model under 69% → actual 0
✅ George Pickens tds 0.5: model under 69% → actual 0
✅ Omar Cooper Jr. rec yds 34.5: model under 69% → actual 14
✅ Josh Downs receptions 3.5: model under 69% → actual 1
❌ Malik Willis completions 16.5: model over 69% → actual 9
✅ Josh Downs rec yds 41.5: model under 69% → actual 6
❌ Andy Dalton pass tds 1.5: model under 69% → actual 3
✅ Jonathan Taylor receptions 2.5: model over 69% → actual 5
✅ George Kittle rec yds 55.5: model under 68% → actual 38
✅ Zach Ertz rec yds 9.5: model over 68% → actual 12
❌ Omarion Hampton rec yds 9.5: model under 68% → actual 22
❌ Jakobi Meyers rec yds 29.5: model over 68% → actual 0
❌ Joe Milton III rush yds 19.5: model under 68% → actual 34
✅ Romeo Doubs rec yds 29.5: model under 68% → actual 27
❌ Khalil Shakir tds 0.5: model under 68% → actual 1
❌ Woody Marks receptions 2.5: model under 68% → actual 3
✅ Jonathan Taylor rush yds 72.5: model under 68% → actual 16
❌ Aaron Jones receptions 2.5: model under 68% → actual 4
✅ Omarion Hampton rush rec yds 79.5: model under 68% → actual 66
✅ Sam Darnold rush yds 5.5: model under 68% → actual -1
✅ Anthony Gould rec yds 29.5: model under 68% → actual 26
❌ Raheim Sanders tds 0.5: model under 68% → actual 1
✅ Harrison Wallace III rec yds 43.5: model over 68% → actual 84
✅ Tyler Warren rec yds 39.5: model over 68% → actual 65
❌ Pat Bryant rec yds 49.5: model under 67% → actual 84
❌ Pat Bryant receptions 3.5: model under 67% → actual 7
❌ Zachariah Branch rec yds 18.5: model under 67% → actual 81
❌ Fernando Mendoza completions 17.5: model over 67% → actual 17
❌ Ty Johnson rec yds 19.5: model under 67% → actual 24
✅ Jonathon Brooks receptions 1.5: model under 67% → actual 0
✅ Emanuel Wilson rush yds 29.5: model over 67% → actual 49
❌ Brock Bowers receptions 5.5: model under 67% → actual 9
✅ Woody Marks tds 0.5: model under 67% → actual 0
✅ Emeka Egbuka tds 0.5: model under 67% → actual 0
✅ Jordan Love pass tds 2.5: model under 67% → actual 2
❌ DJ Moore tds 0.5: model under 67% → actual 2
✅ Javonte Williams receptions 2.5: model under 67% → actual 2
✅ Isaac TeSlaa receptions 1.5: model under 67% → actual 1
❌ Elijah Moore rec yds 9.5: model under 67% → actual 22
✅ Jordan Love completions 22.5: model under 67% → actual 21
❌ Brock Bowers rec yds 59.5: model under 67% → actual 110
✅ Zach Ertz receptions 1.5: model over 67% → actual 2
❌ Treylon Burks rec yds 29.5: model under 67% → actual 44
❌ Kenneth Walker III rush yds 89.5: model under 67% → actual 113
❌ Jalen Tolbert receptions 0.5: model over 66% → actual 0
✅ Anthony Richardson completions 16.5: model over 66% → actual 18
✅ KC Concepcion rec yds 59.5: model under 66% → actual 36
❌ Tommy Tremble receptions 3.5: model under 66% → actual 6
✅ Matthew Stafford completions 19.5: model over 66% → actual 24
❌ DJ Moore rec yds 60.5: model under 66% → actual 113
❌ Luther Burden III rec yds 69.5: model under 66% → actual 92
✅ Kyren Williams rush yds 39.5: model under 66% → actual 34
❌ Omarion Hampton receptions 1.5: model under 66% → actual 4
✅ Spencer Rattler pass tds 1.5: model under 66% → actual 1
❌ Jacoby Brissett rush yds 3.5: model over 66% → actual 1
❌ Brock Purdy pass tds 2.5: model under 66% → actual 3
✅ Keaton Mitchell rush yds 6.5: model under 66% → actual 6
❌ Jordyn Tyson receptions 3.5: model under 66% → actual 4
✅ Bhayshul Tuten receptions 1.5: model under 66% → actual 1
❌ Luther Burden III tds 0.5: model under 66% → actual 1
❌ RJ Harvey rush yds 14.5: model under 66% → actual 18
✅ Ted Hurst III tds 0.5: model under 66% → actual 0
❌ Mack Hollins rec yds 29.5: model under 65% → actual 33
❌ Braelon Allen tds 0.5: model under 65% → actual 1
✅ Spencer Rattler pass yds 209.5: model over 65% → actual 241
✅ Mitchell Evans rec yds 19.5: model under 65% → actual 19
❌ Savion Williams rec yds 24.5: model under 65% → actual 62
❌ Jerry Jeudy receptions 1.5: model over 65% → actual 1
❌ Justin Herbert pass tds 1.5: model under 65% → actual 2
✅ Dylan Sampson rec yds 26.5: model under 65% → actual 14
✅ Breece Hall tds 0.5: model under 65% → actual 0
✅ Deebo Samuel Sr. tds 0.5: model under 65% → actual 0
✅ Tyrone Tracy Jr. receptions 1.5: model under 65% → actual 1
❌ Woody Marks rush yds 39.5: model over 65% → actual 7
❌ J.J. McCarthy completions 16.5: model over 65% → actual 11
✅ Omar Cooper Jr. receptions 2.5: model under 65% → actual 1
✅ Joe Milton III pass yds 163.5: model over 65% → actual 235
✅ Aaron Jones tds 0.5: model under 65% → actual 0
✅ Trey McBride rec yds 60.5: model over 65% → actual 71
✅ Chuba Hubbard tds 0.5: model over 65% → actual 2
✅ Zay Flowers rec yds 79.5: model under 65% → actual 44
❌ Justin Jefferson receptions 7.5: model under 64% → actual 8
✅ Ray Davis rush yds 2.5: model under 64% → actual -3
❌ Tetairoa McMillan tds 0.5: model under 64% → actual 2
❌ Jordan Addison receptions 3.5: model under 64% → actual 7
✅ Omarion Hampton tds 0.5: model under 64% → actual 0
✅ Isaiah Likely tds 0.5: model under 64% → actual 0
✅ CeeDee Lamb receptions 7.5: model under 64% → actual 2
❌ Quinn Ewers completions 17.5: model over 64% → actual 11
❌ Romeo Doubs receptions 2.5: model under 64% → actual 3
❌ Simi Fehoko rec yds 20.5: model under 64% → actual 22
✅ Jonah Coleman receptions 1.5: model over 64% → actual 4
✅ Kedon Slovis pass tds 1.5: model under 64% → actual 0
❌ Blake Corum rush yds 99.5: model under 64% → actual 149
✅ Jordan Love pass yds 280.5: model under 64% → actual 215
❌ Chase Brown rush yds 49.5: model under 64% → actual 88
✅ Calvin Ridley receptions 1.5: model under 64% → actual 1
❌ Noah Fant receptions 1.5: model under 64% → actual 2
✅ Jacoby Brissett pass yds 229.5: model under 64% → actual 181
✅ Dylan Sampson receptions 3.5: model under 64% → actual 2
❌ Joe Burrow rush yds 9.5: model over 64% → actual -1
✅ Konata Mumpfield rec yds 51.5: model under 64% → actual 45
✅ Patrick Mahomes pass yds 228.5: model under 64% → actual 109
✅ Jordan Mason rec yds 2.5: model under 64% → actual 2
✅ Jaylen Warren tds 0.5: model under 64% → actual 0
✅ DeVonta Smith rec yds 49.5: model over 64% → actual 99
✅ Cam Skattebo rush yds 49.5: model over 64% → actual 117
❌ Simi Fehoko receptions 1.5: model under 63% → actual 2
✅ Dalton Kincaid rec yds 42.5: model under 63% → actual 6
✅ Breece Hall receptions 2.5: model under 63% → actual 1
❌ Eli Stowers receptions 1.5: model under 63% → actual 4
✅ Elijah Higgins receptions 1.5: model under 63% → actual 1
❌ Jordan Addison rec yds 43.5: model under 63% → actual 91
❌ T.J. Hockenson receptions 4.5: model under 63% → actual 6
✅ Rashee Rice receptions 3.5: model under 63% → actual 2
✅ Matthew Golden receptions 5.5: model under 63% → actual 4
✅ Amon-Ra St. Brown receptions 7.5: model under 63% → actual 3
❌ Chris Brooks rush yds 3.5: model under 63% → actual 25
❌ DJ Moore receptions 4.5: model under 63% → actual 6
❌ Ja'Marr Chase receptions 7.5: model under 63% → actual 9
❌ Justin Jefferson tds 0.5: model under 63% → actual 1
❌ Kyle Monangai tds 0.5: model under 63% → actual 1
✅ Courtland Sutton receptions 2.5: model under 63% → actual 1
✅ Xavier Hutchinson rec yds 39.5: model under 63% → actual 24
❌ Rico Dowdle rush yds 24.5: model under 63% → actual 38
❌ Aaron Jones rec yds 15.5: model under 63% → actual 21
✅ Jayden Daniels pass yds 215.5: model under 63% → actual 192
❌ Braelon Allen receptions 1.5: model under 63% → actual 3
❌ Bo Nix rush yds 8.5: model over 63% → actual 0
❌ Stefon Diggs receptions 4.5: model under 63% → actual 5
❌ DK Metcalf receptions 3.5: model under 63% → actual 6
✅ Javonte Williams rush yds 59.5: model over 63% → actual 65
❌ Zay Flowers receptions 5.5: model under 63% → actual 6
✅ Rachaad White rush yds 14.5: model under 63% → actual 0
❌ Eli Stowers rec yds 13.5: model under 62% → actual 38
✅ Fernando Mendoza pass yds 189.5: model over 62% → actual 224
❌ Josh Allen rush yds 40.5: model under 62% → actual 47
✅ Colby Parkinson rec yds 24.5: model over 62% → actual 71
✅ Chase Brown receptions 4.5: model under 62% → actual 2
❌ DeVonta Smith receptions 4.5: model over 62% → actual 4
✅ Trey McBride tds 0.5: model under 62% → actual 0
✅ Breece Hall rec yds 19.5: model under 62% → actual 9
❌ Kyle Pitts rec yds 34.5: model under 62% → actual 57
✅ Tommy DeVito rush yds 15.5: model under 62% → actual 2
✅ Woody Marks rec yds 14.5: model under 62% → actual 9
❌ Chris Godwin Jr. receptions 2.5: model over 62% → actual 0
✅ Brenton Strange receptions 2.5: model under 62% → actual 2
✅ Chris Olave receptions 5.5: model under 62% → actual 3
✅ Joe Burrow pass tds 2.5: model under 62% → actual 2
❌ Adonai Mitchell rec yds 39.5: model under 62% → actual 49
❌ Jacory Croskey-Merritt receptions 0.5: model over 62% → actual 0
❌ Christian McCaffrey rush rec yds 103.5: model under 62% → actual 152
❌ Matthew Stafford pass yds 228.5: model over 62% → actual 180
✅ Rome Odunze tds 0.5: model under 62% → actual 0
✅ J.J. McCarthy pass tds 1.5: model under 62% → actual 1
❌ Konata Mumpfield receptions 3.5: model under 62% → actual 6
✅ Christian Watson rec yds 80.5: model under 62% → actual 56
✅ Makai Lemon rec yds 26.5: model over 62% → actual 64
✅ Spencer Rattler completions 19.5: model over 62% → actual 24
❌ Justice Hill rec yds 19.5: model under 62% → actual 39
✅ Chase Brown rec yds 29.5: model under 62% → actual 3
✅ Jaylen Waddle receptions 3.5: model under 62% → actual 3
✅ CeeDee Lamb tds 0.5: model under 61% → actual 0
❌ Josh Jacobs rec yds 18.5: model under 61% → actual 23
❌ Caleb Williams pass yds 259.5: model under 61% → actual 391
❌ Tommy DeVito pass yds 159.5: model under 61% → actual 255
✅ Anthony Richardson pass tds 1.5: model under 61% → actual 0
❌ Jahmyr Gibbs rec yds 25.5: model over 61% → actual 19
❌ David Njoku rec yds 24.5: model under 61% → actual 48
❌ Tyrone Tracy Jr. rec yds 7.5: model under 61% → actual 9
❌ Chris Bell receptions 2.5: model under 61% → actual 3
✅ Joe Burrow pass yds 304.5: model under 61% → actual 257
❌ James Cook rush yds 90.5: model under 61% → actual 115
✅ Drake London rec yds 77.5: model under 61% → actual 0
✅ Jonathan Taylor rec yds 22.5: model over 61% → actual 30
✅ Jaylen Wright rec yds 4.5: model under 61% → actual 0
❌ Stefon Diggs rec yds 47.5: model under 61% → actual 74
❌ Tee Higgins receptions 4.5: model under 61% → actual 6
❌ Fernando Mendoza pass tds 1.5: model under 61% → actual 2
❌ Quinn Ewers pass tds 0.5: model over 61% → actual 0
❌ Cam Ward rush yds 14.5: model over 61% → actual 8
❌ Baker Mayfield pass tds 1.5: model over 61% → actual 0
✅ Patrick Mahomes completions 20.5: model under 61% → actual 13
✅ Joe Burrow completions 26.5: model under 61% → actual 22
❌ Joe Milton III completions 16.5: model over 61% → actual 16
✅ Garrett Wilson receptions 4.5: model under 61% → actual 4
✅ Ashton Jeanty rush yds 46.5: model under 61% → actual 39
❌ George Kittle tds 0.5: model under 61% → actual 1
❌ Quinn Ewers pass yds 179.5: model over 61% → actual 80
✅ Jaylen Waddle rec yds 44.5: model under 61% → actual 14
✅ Jahmyr Gibbs rush yds 83.5: model over 61% → actual 133
✅ Josh Allen tds 0.5: model under 60% → actual 0
❌ Tyrone Tracy Jr. rush yds 19.5: model under 60% → actual 52
❌ Tee Higgins tds 0.5: model under 60% → actual 1
✅ Carnell Tate tds 0.5: model under 60% → actual 0
❌ Reggie Virgil rec yds 21.5: model under 60% → actual 79
✅ Chig Okonkwo rec yds 35.5: model under 60% → actual 9
❌ Khalil Shakir rec yds 59.5: model under 60% → actual 130
✅ Bijan Robinson tds 0.5: model under 60% → actual 0
✅ Chris Bell rec yds 26.5: model under 60% → actual 19
❌ Jayden Daniels pass tds 1.5: model under 60% → actual 2
✅ KC Concepcion receptions 4.5: model under 60% → actual 2
❌ Josh Allen pass yds 259.5: model under 60% → actual 296
❌ Kedon Slovis completions 19.5: model over 60% → actual 7
✅ Brenton Strange rec yds 24.5: model under 60% → actual 20
✅ Kenneth Walker III receptions 2.5: model under 60% → actual 1
❌ Noah Gray receptions 1.5: model under 60% → actual 2
✅ Deion Burks rec yds 13.5: model under 60% → actual 5
✅ Jahmyr Gibbs tds 0.5: model over 60% → actual 2
❌ Chris Godwin Jr. rec yds 24.5: model over 60% → actual 0
✅ Justin Jefferson rec yds 88.5: model under 60% → actual 54
❌ Malik Willis rush yds 24.5: model under 60% → actual 38
❌ Cam Skattebo tds 0.5: model under 60% → actual 1
❌ Kyren Williams tds 0.5: model under 60% → actual 1
❌ DeMario Douglas rec yds 24.5: model under 60% → actual 25
✅ Zach Charbonnet rush yds 70.5: model under 60% → actual 60
✅ Andrei Iosivas rec yds 9.5: model over 60% → actual 12
❌ Bryce Young rush yds 4.5: model under 60% → actual 9
✅ Jacory Croskey-Merritt rush yds 63.5: model under 60% → actual 34
✅ Mason Rudolph completions 18.5: model over 60% → actual 26
❌ Kyle Pitts receptions 3.5: model under 60% → actual 6
❌ Charlie Kolar receptions 1.5: model under 60% → actual 5
✅ Kyren Williams receptions 2.5: model over 60% → actual 3
❌ Saquon Barkley rec yds 4.5: model under 60% → actual 19
✅ Ted Hurst III rec yds 39.5: model under 59% → actual 29
❌ Seth McGowan rush yds 24.5: model under 59% → actual 55
❌ Matthew Stafford rush yds 0.5: model over 59% → actual -2
✅ Emmett Johnson rush yds 14.5: model over 59% → actual 19
✅ Josh Cuevas rec yds 12.5: model under 59% → actual 0
❌ Nico Collins receptions 4.5: model under 59% → actual 5
✅ Kenneth Walker III rec yds 16.5: model under 59% → actual 5
❌ Mason Taylor receptions 2.5: model under 59% → actual 3
❌ Malik Willis pass yds 189.5: model over 59% → actual 110
✅ Tank Bigsby rush yds 9.5: model over 59% → actual 13
✅ Rashod Bateman rec yds 24.5: model under 59% → actual 0
✅ James Cook rec yds 9.5: model under 59% → actual 0
✅ Jonah Coleman tds 0.5: model over 59% → actual 1
✅ Brock Purdy completions 20.5: model over 59% → actual 24
❌ Ja'Marr Chase rec yds 94.5: model under 59% → actual 121
✅ Jordan Mason tds 0.5: model under 59% → actual 0
❌ Ja'Marr Chase tds 0.5: model under 59% → actual 1
✅ Josh Cameron rec yds 14.5: model over 59% → actual 25
✅ Cooper Kupp receptions 1.5: model over 59% → actual 6
❌ Dak Prescott pass yds 249.5: model over 59% → actual 181
❌ Garrett Wilson rec yds 58.5: model under 59% → actual 77
✅ Jonah Coleman rec yds 9.5: model over 59% → actual 34
❌ Rhamondre Stevenson rush yds 49.5: model under 59% → actual 81
❌ D'Andre Swift tds 0.5: model under 59% → actual 1
❌ Dalton Schultz rec yds 24.5: model under 59% → actual 36
✅ Laquon Treadwell receptions 2.5: model under 59% → actual 1
❌ Evan Engram rec yds 19.5: model under 59% → actual 30
✅ Germie Bernard rec yds 19.5: model over 59% → actual 46
❌ David Njoku receptions 2.5: model under 59% → actual 4
❌ Jakobi Meyers receptions 3.5: model over 59% → actual 0
✅ T.J. Hockenson rec yds 43.5: model under 59% → actual 32
❌ Jordyn Tyson rec yds 35.5: model under 59% → actual 38
✅ Antonio Williams receptions 2.5: model over 59% → actual 4
✅ Mason Rudolph pass tds 1.5: model under 59% → actual 0
❌ Austin Ekeler rush yds 17.5: model under 59% → actual 25
✅ Tony Pollard rec yds 18.5: model under 59% → actual 15
❌ Travis Kelce rec yds 41.5: model under 59% → actual 62
✅ Jack Endries rec yds 11.5: model under 58% → actual 0
❌ Kirk Cousins completions 22.5: model under 58% → actual 35
✅ Jonah Coleman rush yds 69.5: model under 58% → actual 48
❌ Xavier Restrepo rec yds 24.5: model under 58% → actual 66
❌ Mike Evans receptions 3.5: model under 58% → actual 5
❌ Harold Fannin Jr. rec yds 49.5: model under 58% → actual 114
❌ Michael Mayer rec yds 19.5: model over 58% → actual 18
✅ Matthew Golden rec yds 83.5: model under 58% → actual 38
❌ Jalen Tolbert rec yds 4.5: model over 58% → actual 0
❌ Kirk Cousins pass yds 247.5: model under 58% → actual 262
✅ Jaylen Warren receptions 2.5: model under 58% → actual 2
✅ Christian McCaffrey rush yds 62.5: model under 58% → actual 39
❌ Ryan Flournoy rec yds 29.5: model under 58% → actual 32
❌ Mason Rudolph pass yds 209.5: model over 58% → actual 209
✅ Cooper Kupp rec yds 14.5: model over 58% → actual 46
✅ Bijan Robinson rush yds 69.5: model under 58% → actual 68
✅ Audric Estime rush yds 22.5: model over 58% → actual 57
✅ Keenan Allen rec yds 39.5: model under 58% → actual 13
✅ Raheim Sanders rush yds 49.5: model under 58% → actual 28
❌ Jahmyr Gibbs receptions 3.5: model over 58% → actual 3
❌ Derrick Henry tds 0.5: model under 58% → actual 1
❌ Braelon Allen rush yds 59.5: model under 58% → actual 86
✅ Dak Prescott rush yds 9.5: model over 58% → actual 48
✅ Justin Herbert rush yds 29.5: model under 58% → actual 8
✅ Bijan Robinson receptions 3.5: model under 58% → actual 3
✅ Jalen Coker receptions 4.5: model under 58% → actual 3
✅ Bryce Young completions 21.5: model over 57% → actual 23
✅ Tyler Warren receptions 4.5: model over 57% → actual 8
❌ James Cook tds 0.5: model over 57% → actual 0
✅ Malik Willis pass tds 0.5: model over 57% → actual 1
❌ Michael Pittman receptions 1.5: model over 57% → actual 1
✅ Chuba Hubbard rush yds 80.5: model over 57% → actual 100
❌ Bo Nix pass tds 1.5: model under 57% → actual 3
❌ Bijan Robinson rec yds 25.5: model under 57% → actual 37
❌ Pat Freiermuth receptions 2.5: model under 57% → actual 5
✅ Jalen Coker rec yds 59.5: model under 57% → actual 18
✅ Travis Etienne rush yds 49.5: model under 57% → actual 46
✅ Rashee Rice rec yds 34.5: model under 57% → actual 7
✅ Patrick Mahomes pass tds 1.5: model under 57% → actual 0
✅ Dalton Kincaid receptions 3.5: model under 57% → actual 1
✅ CJ Daniels rec yds 12.5: model under 57% → actual 12
❌ Malik Nabers receptions 5.5: model under 57% → actual 6
✅ Caleb Douglas rec yds 44.5: model under 57% → actual 26
✅ Kalif Raymond receptions 2.5: model over 57% → actual 3
❌ Dalton Schultz receptions 2.5: model under 57% → actual 5
❌ Juwan Johnson receptions 2.5: model under 57% → actual 6
❌ Quentin Johnston rec yds 39.5: model under 57% → actual 62
✅ DeMario Douglas receptions 2.5: model under 57% → actual 2
❌ Carnell Tate rec yds 77.5: model over 57% → actual 21
✅ Jayden Daniels completions 20.5: model under 57% → actual 15
✅ Keenan Allen receptions 3.5: model under 57% → actual 2
✅ Denzel Boston rec yds 30.5: model under 57% → actual 16
✅ Chase Brown tds 0.5: model under 57% → actual 0
✅ Justice Hill rush yds 17.5: model over 57% → actual 31
✅ Adonai Mitchell receptions 2.5: model under 57% → actual 2
✅ Sam LaPorta rec yds 38.5: model under 57% → actual 13
✅ Shedeur Sanders pass yds 220.5: model under 57% → actual 208
✅ Tyler Allgeier receptions 1.5: model under 57% → actual 1
❌ Christian Watson tds 0.5: model under 57% → actual 1
✅ James Cook receptions 1.5: model under 57% → actual 0
❌ Travis Kelce receptions 3.5: model under 57% → actual 5
❌ Mike Evans rec yds 49.5: model under 57% → actual 106
❌ Ryan Flournoy receptions 2.5: model under 57% → actual 5
❌ Adam Trautman rec yds 6.5: model under 57% → actual 53
✅ Travis Etienne receptions 1.5: model over 57% → actual 3
❌ Rashid Shaheed receptions 1.5: model over 57% → actual 0
❌ Derrick Henry rush yds 49.5: model over 57% → actual 40
❌ Malik Nabers rec yds 59.5: model under 56% → actual 94
❌ Samaje Perine rush yds 18.5: model over 56% → actual 5
❌ Derrick Henry receptions 1.5: model under 56% → actual 3
✅ Jaxon Smith-Njigba rec yds 109.5: model under 56% → actual 65
❌ Geno Smith pass yds 229.5: model under 56% → actual 261
✅ Tetairoa McMillan receptions 4.5: model over 56% → actual 5
✅ Gunnar Helm receptions 2.5: model over 56% → actual 4
✅ Breece Hall rush yds 44.5: model under 56% → actual 40
❌ Ja'Kobi Lane rec yds 19.5: model under 56% → actual 63
❌ Michael Mayer receptions 2.5: model over 56% → actual 2
❌ Bo Nix completions 21.5: model under 56% → actual 30
❌ Deebo Samuel Sr. receptions 3.5: model under 56% → actual 4
✅ Jalen McMillan rec yds 14.5: model over 56% → actual 25
❌ Marvin Harrison Jr. receptions 2.5: model under 56% → actual 4
✅ Zach Charbonnet rec yds 10.5: model under 56% → actual 7
❌ Kenyon Sadiq rec yds 14.5: model under 56% → actual 48
❌ Kyren Williams rec yds 17.5: model over 56% → actual 15
✅ Saquon Barkley rush yds 39.5: model under 56% → actual 37
✅ J.J. McCarthy pass yds 209.5: model under 56% → actual 133
✅ Shedeur Sanders rush yds 29.5: model under 56% → actual 22
✅ Isaiah Likely rec yds 49.5: model under 56% → actual 20
✅ Sam Darnold pass yds 210.5: model over 56% → actual 221
❌ Dylan Sampson rush yds 25.5: model under 56% → actual 48
✅ Josh Jacobs receptions 2.5: model under 56% → actual 1
✅ Baker Mayfield pass yds 239.5: model under 56% → actual 167
❌ Tre Tucker receptions 2.5: model over 56% → actual 2
❌ Hunter Henry receptions 2.5: model under 56% → actual 5
❌ Josh Allen completions 20.5: model over 56% → actual 17
✅ Caleb Douglas receptions 3.5: model under 55% → actual 1
✅ Justin Herbert completions 19.5: model over 55% → actual 29
✅ Keon Coleman receptions 1.5: model over 55% → actual 3
✅ Andy Dalton pass yds 207.5: model over 55% → actual 309
✅ Daniel Bellinger receptions 1.5: model under 55% → actual 1
❌ Tre Tucker rec yds 29.5: model over 55% → actual 10
❌ Justin Herbert pass yds 229.5: model under 55% → actual 291
✅ Cade Otton rec yds 30.5: model over 55% → actual 32
❌ Javonte Williams rec yds 10.5: model under 55% → actual 13
✅ Malachi Fields receptions 2.5: model under 55% → actual 1
✅ C.J. Stroud rush yds 11.5: model over 55% → actual 15
❌ Kirk Cousins pass tds 1.5: model under 55% → actual 3
❌ Jahan Dotson rec yds 24.5: model under 55% → actual 80
❌ Kyle Monangai rush yds 38.5: model under 55% → actual 42
❌ C.J. Stroud completions 22.5: model under 55% → actual 27
✅ Ashton Jeanty receptions 3.5: model over 55% → actual 4
❌ Christian McCaffrey rec yds 32.5: model under 55% → actual 113
❌ Jonathon Brooks rush yds 12.5: model under 55% → actual 45
✅ Amon-Ra St. Brown rec yds 79.5: model under 55% → actual 34
❌ Parker Washington rec yds 49.5: model over 55% → actual 33
❌ Chris Olave rec yds 70.5: model under 55% → actual 104
❌ Pat Freiermuth rec yds 24.5: model under 55% → actual 42
✅ Chuba Hubbard receptions 2.5: model over 55% → actual 3
✅ Zach Charbonnet tds 0.5: model under 55% → actual 0
✅ CeeDee Lamb rec yds 89.5: model under 55% → actual 21
✅ Tony Pollard rush yds 76.5: model over 55% → actual 143
❌ Trey McBride receptions 6.5: model over 55% → actual 6
✅ Greg Dulcich receptions 2.5: model over 54% → actual 3
❌ Germie Bernard receptions 2.5: model under 54% → actual 6
❌ DK Metcalf rec yds 44.5: model under 54% → actual 67
✅ Dawson Knox receptions 1.5: model under 54% → actual 0
❌ Sam LaPorta receptions 3.5: model under 54% → actual 5
✅ Laquon Treadwell rec yds 30.5: model under 54% → actual 12
✅ Mike Gesicki rec yds 19.5: model under 54% → actual 0
✅ Tyler Allgeier rec yds 9.5: model under 54% → actual 6
✅ Matthew Golden tds 0.5: model under 54% → actual 0
❌ J.J. McCarthy rush yds 14.5: model over 54% → actual -8
❌ AJ Barner receptions 2.5: model under 54% → actual 3
❌ Mitchell Evans receptions 1.5: model under 54% → actual 3
❌ Emeka Egbuka receptions 3.5: model over 54% → actual 2
✅ Dak Prescott completions 23.5: model under 54% → actual 15
✅ Denzel Boston receptions 2.5: model under 54% → actual 1
❌ Travis Etienne rec yds 9.5: model over 54% → actual 8
❌ Tank Dell rec yds 30.5: model under 54% → actual 68
✅ AJ Barner rec yds 19.5: model over 54% → actual 48
✅ Austin Ekeler rec yds 9.5: model under 54% → actual 0
❌ Khalil Shakir receptions 4.5: model under 54% → actual 5
❌ Brock Purdy pass yds 264.5: model under 54% → actual 327
❌ Mike Gesicki receptions 1.5: model over 54% → actual 0
✅ Harrison Wallace III receptions 4.5: model over 54% → actual 5
❌ Juwan Johnson rec yds 24.5: model under 54% → actual 55
✅ Aaron Jones rush yds 32.5: model under 54% → actual 32
✅ Blake Corum receptions 1.5: model over 54% → actual 2
✅ Chuba Hubbard rec yds 20.5: model under 54% → actual 10
✅ Chig Okonkwo receptions 3.5: model under 53% → actual 1
❌ Tony Pollard tds 0.5: model over 53% → actual 0
✅ Xavier Hutchinson receptions 2.5: model over 53% → actual 4
✅ Jonathan Taylor tds 0.5: model under 53% → actual 0
❌ George Kittle receptions 3.5: model under 53% → actual 4
✅ Mason Rudolph rush yds 5.5: model over 53% → actual 19
❌ Andy Dalton rush yds 0.5: model over 53% → actual -1
❌ Cam Ward pass tds 1.5: model under 53% → actual 2
❌ Javonte Williams tds 0.5: model over 53% → actual 0
✅ Emeka Egbuka rec yds 43.5: model under 53% → actual 21
❌ Bryce Young pass yds 258.5: model under 53% → actual 340
❌ Geno Smith rush yds 4.5: model over 53% → actual -1
❌ RJ Harvey receptions 3.5: model under 53% → actual 6
❌ Jordan Love rush yds 1.5: model under 53% → actual 47
❌ Austin Ekeler receptions 1.5: model over 53% → actual 0
❌ Shedeur Sanders completions 19.5: model over 53% → actual 15
✅ Cam Ward pass yds 239.5: model over 53% → actual 249
❌ Quentin Johnston receptions 2.5: model under 53% → actual 6
❌ Devaughn Vele receptions 2.5: model over 53% → actual 0
❌ Cam Skattebo rec yds 6.5: model over 53% → actual 5
✅ Baker Mayfield completions 20.5: model under 53% → actual 17
✅ Kenneth Walker III tds 0.5: model over 53% → actual 2
✅ Greg Dulcich rec yds 20.5: model over 53% → actual 22
✅ Parker Washington receptions 3.5: model over 53% → actual 5
❌ Jared Goff pass yds 238.5: model over 53% → actual 167
❌ Harold Fannin Jr. receptions 4.5: model under 53% → actual 7
❌ Tommy DeVito pass tds 0.5: model under 53% → actual 2
✅ Tutu Atwell receptions 1.5: model under 53% → actual 0
✅ Jalen McMillan receptions 1.5: model over 53% → actual 2
✅ Jahan Dotson receptions 1.5: model over 53% → actual 4
✅ Jared Goff completions 21.5: model under 53% → actual 19
❌ Christian McCaffrey receptions 3.5: model under 53% → actual 7
✅ Darnell Washington rec yds 14.5: model under 53% → actual 10
❌ Tyler Higbee rec yds 37.5: model over 53% → actual 4
✅ Isaac TeSlaa rec yds 9.5: model under 53% → actual 8
✅ Dak Prescott pass tds 1.5: model under 53% → actual 0
❌ Jordan Mason receptions 0.5: model under 53% → actual 1
✅ D'Andre Swift rec yds 14.5: model over 53% → actual 40
❌ Sam Darnold pass tds 1.5: model under 53% → actual 2
❌ Mason Taylor rec yds 21.5: model under 53% → actual 47
❌ Kalif Raymond rec yds 29.5: model under 52% → actual 46
✅ Jaxon Smith-Njigba tds 0.5: model over 52% → actual 1
❌ Kevin Coleman Jr. rec yds 14.5: model under 52% → actual 43
✅ Jayden Daniels rush yds 29.5: model under 52% → actual 21
✅ Jaylen Warren rush yds 59.5: model under 52% → actual 19
✅ Matthew Stafford pass tds 1.5: model over 52% → actual 2
❌ Joe Milton III pass tds 0.5: model under 52% → actual 1
✅ Josh Allen pass tds 1.5: model over 52% → actual 4
❌ Andy Dalton completions 20.5: model under 52% → actual 24
❌ D'Andre Swift receptions 2.5: model under 52% → actual 4
✅ Andrei Iosivas receptions 1.5: model under 52% → actual 1
❌ Rome Odunze rec yds 62.5: model under 52% → actual 102
❌ Marvin Harrison Jr. rec yds 24.5: model under 52% → actual 58
❌ Tetairoa McMillan rec yds 65.5: model under 52% → actual 171
✅ Rico Dowdle receptions 1.5: model over 52% → actual 3
✅ Baker Mayfield rush yds 14.5: model over 52% → actual 32
❌ Geno Smith pass tds 1.5: model under 52% → actual 2
✅ Tutu Atwell rec yds 19.5: model under 52% → actual 0
❌ Kevin Coleman Jr. receptions 1.5: model under 52% → actual 2
✅ Gunnar Helm rec yds 24.5: model over 52% → actual 56
❌ Elic Ayomanor receptions 2.5: model under 52% → actual 6
✅ George Pickens receptions 4.5: model over 52% → actual 5
❌ Deebo Samuel Sr. rec yds 39.5: model under 52% → actual 51
❌ Luther Burden III receptions 4.5: model under 52% → actual 6
❌ Rome Odunze receptions 4.5: model under 52% → actual 5
✅ C.J. Stroud pass yds 239.5: model under 52% → actual 235
✅ Tyler Higbee receptions 3.5: model under 52% → actual 1
✅ Mark Andrews rec yds 19.5: model over 52% → actual 23
✅ Geno Smith completions 19.5: model under 52% → actual 18
❌ Elic Ayomanor rec yds 29.5: model under 52% → actual 70
✅ RJ Harvey rec yds 26.5: model over 52% → actual 39
❌ Xavier Worthy rec yds 14.5: model over 52% → actual 10
❌ Keon Coleman rec yds 19.5: model under 52% → actual 23
✅ Ashton Dulin rec yds 14.5: model under 52% → actual 7
❌ Mark Andrews receptions 2.5: model under 52% → actual 3
❌ Tony Pollard receptions 2.5: model over 52% → actual 2
✅ Antonio Williams rec yds 29.5: model over 52% → actual 46
❌ George Pickens rec yds 59.5: model under 52% → actual 90
❌ Cam Ward completions 21.5: model under 52% → actual 25
✅ Carnell Tate receptions 5.5: model under 52% → actual 3
✅ Omarion Hampton rush yds 54.5: model under 51% → actual 44
❌ Christian Watson receptions 4.5: model under 51% → actual 6
✅ Jameson Williams rec yds 49.5: model over 51% → actual 78
✅ Sam Darnold completions 17.5: model over 51% → actual 21
❌ Justice Hill receptions 2.5: model under 51% → actual 6
✅ Devaughn Vele rec yds 29.5: model under 51% → actual 0
✅ Cade Otton receptions 3.5: model under 51% → actual 2
❌ Colby Parkinson receptions 3.5: model under 51% → actual 8
❌ Bryce Young pass tds 1.5: model under 51% → actual 4
✅ Tommy DeVito completions 16.5: model over 51% → actual 23
❌ Xavier Worthy receptions 1.5: model over 51% → actual 1
❌ Fernando Mendoza rush yds 14.5: model under 51% → actual 70
❌ Josh Jacobs tds 0.5: model under 51% → actual 1
✅ Charlie Kolar rec yds 8.5: model over 51% → actual 52
❌ Rashid Shaheed rec yds 17.5: model over 51% → actual 0
❌ Jordan Mason rush yds 39.5: model over 51% → actual 26
❌ Isaiah Likely receptions 4.5: model over 51% → actual 2
❌ Malachi Fields rec yds 29.5: model over 51% → actual 5
❌ Rashod Bateman receptions 1.5: model over 51% → actual 0
❌ Ashton Jeanty rec yds 29.5: model under 51% → actual 86
✅ Jameson Williams receptions 3.5: model over 51% → actual 6
✅ C.J. Stroud pass tds 1.5: model under 51% → actual 1
❌ Tank Dell receptions 2.5: model under 51% → actual 5
✅ Cam Skattebo receptions 1.5: model under 51% → actual 1
✅ Mike Washington Jr. rush yds 24.5: model over 51% → actual 64
❌ Jaylen Warren rec yds 14.5: model over 51% → actual 10
❌ Jacory Croskey-Merritt tds 0.5: model over 51% → actual 0
✅ Mack Hollins receptions 2.5: model over 51% → actual 5
✅ Courtland Sutton rec yds 21.5: model over 51% → actual 26
❌ Caleb Williams pass tds 1.5: model over 51% → actual 1
❌ Caleb Williams completions 21.5: model under 51% → actual 26
✅ Jacory Croskey-Merritt rec yds 2.5: model under 50% → actual 0
✅ Bo Nix pass yds 233.5: model over 50% → actual 326
✅ Jaxon Smith-Njigba receptions 6.5: model under 50% → actual 5
❌ Blake Corum rec yds 11.5: model over 50% → actual 5
✅ Zach Charbonnet receptions 1.5: model under 50% → actual 1
✅ Brock Purdy rush yds 19.5: model under 50% → actual 15
