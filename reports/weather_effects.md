# Weather effects (NFL)

_Measured Nov 26, 2026. Each team-game is compared with its leave-one-out expectation (the team's offense × the opponent's defense that season). Fit on 2013–2021, checked on held-out 2022–2026._

## Team stats vs. expectation, by wind

| Wind | Games (fit / held-out) | Pass yds | Completions | Attempts | Carries |
|---|---|---|---|---|---|
| Dome / closed | 1157 / 804 | +2.6% / +1.9% | +1.4% / +1.3% | +0.6% / +0.7% | −0.7% / −0.4% |
| 0–9 mph | 2106 / 866 | +0.7% / −0.4% | +0.6% / −0.7% | +0.2% / −0.8% | 0% / +0.2% |
| 10–14 mph | 706 / 294 | −2.5% / −0.9% | −1.6% / −0.2% | −0.5% / −0.2% | 0% / +0.2% |
| 15–19 mph | 278 / 96 | −7.2% / −9.3% | −4.8% / −4.6% | −1.7% / −2.5% | +1.5% / +2.5% |
| 20+ mph | 89 / 22 | −8.9% / −14.1% | −6.0% / −15.5% | −4.0% / −11.1% | +7.4% / +8.0% |

Continuous fit: **pass yards −0.66% per mph above 8 mph** (held-out: −0.64%).
Cold (outdoor, wind under 10): 25°F or below → pass yds −6% (74 games; small sample, model uses −4%). 26–40°F: −2%.

## Game totals vs. the closing line

| Wind | Fit: pts vs close / unders | Held-out: pts vs close / unders |
|---|---|---|
| 0–9 mph | +0.6 / 48% | +1.2 / 46% |
| 10–14 mph | −1.6 / 59% | −0.2 / 57% |
| 15–19 mph | −1.6 / 55% | −2.2 / 56% |
| 20+ mph | −0.8 / 50% | +4.8 / 45% (11 games) |

The market prices extreme wind but under-reacts to moderate (10–19 mph) wind.

## What the model applies (weather.py)
- Wind above 8 mph: attempts −0.2%/mph, completions −0.5%/mph, pass yds −0.65%/mph (completion % and yards per catch fall too). Capped at 30 mph.
- Wind above 12 mph: carries +0.4%/mph (max +8%).
- 25°F or below: yards per catch −4%.
- Domes / closed roofs: yards per catch +1.5%.
- 10–19 mph: game total −1.5 points (game model and props' implied team totals).
- Rain and snow are shown in reports but **not** adjusted for. No historical data to measure them yet.

Forecast: Open-Meteo hourly at the stadium, averaged over kickoff to +2.5 h. Retractable roofs count as closed. Neutral-site games get no weather.
