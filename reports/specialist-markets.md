# Specialist markets report — IMD PICKS Stage 2 of 3

**UEFA Champions League, 8 December 2026 UTC · Tier 2 · Nine fixtures · Nine NO BET verdicts.** Each fixture has a primary forecast and a distinct runner-up. Current executable prices were **not observed**. The report retains publicly displayed snapshot prices for comparison and handoff.

## Method

- **Fixture and statistics checkpoint, 10:39–10:41 UTC.** UEFA confirmed the matchday, home/away assignments and kickoffs. The [Stage 1 statistics report](specialist-stats.md) supplies the ESPN form evidence and the priors. I reran its [Poisson model](ucl_poisson_model.py) with λ=10 over the [90 stored match results](ucl-2026-league-phase-results.json), using each fixture's exact home/away order. The ranges repeat Stage 1's five goal-rate scenarios. They measure scenario sensitivity. The model has five UCL games per team and omits domestic strength and team news. The settled main picks hit 61.9% against a 64.6% average forecast over 63 picks. That calibration reference is separate from the event evidence and EV inputs. [UEFA schedule and results](https://www.uefa.com/uefachampionsleague/news/02a8-2174c9e9019d-f909a77bd77a-1000--2026-27-champions-league-all-the-league-phase-fixtures-a/)
- **Primary market checkpoint, 10:40 UTC.** BV means BetVictor GB public indexed copies observed during this run. Standard 1X2 triplets come from event pages under **Match Betting**. The league-page triplets match **2 Up Early Payout** on several event pages and lack a usable quote timestamp. The listed totals on the selected indexed event pages were 3.5 or 4.5, so they could not price the requested 2.5 forecasts. The indexed AEK event page showed no selections. A direct BetVictor check on Viking returned HTTP 451 with a location restriction, ending direct access. The indexed quotes have an unknown operator quote time and were never confirmed as executable. [BetVictor league page](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/all)
- **One fallback, checked 10:40–10:41 UTC.** BB means the BengaBet Round 96 coupon, labeled 4–7 December and carrying a Tuesday 8 December slate. Page 13 has `3+` and `0–2` for the same full-match line, and page 94 confirms `3+` under Total Goals with matching prices. The coupon lists `GG` for AEK, with BTTS No **not observed**. The public sportsbook page exposed no match prices in the view checked. The coupon has no exact quote time or proof of continued availability. [Coupon p. 13](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13) · [Coupon p. 94](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=94) · [BengaBet sportsbook](https://bengabet.com/Bet)
- **Settlement.** Forecasts use normal time including stoppage time. 1X2 settles on home, draw or away. BTTS Yes requires at least one goal from each team. Over 2.5 needs at least three combined goals, and Under 2.5 wins on zero through two. DNB returns the stake on a draw. BetVictor's public guidance describes those standard mechanics. BengaBet's rules list total-goal ranges and GG/NG as separate markets and distinguish valid accepted odds from scheduled offers (Arts. 28–29). Its postponement and interruption rules can void unsettled markets (Arts. 35–36). BetVictor's event-specific disruption terms remain unverified. [BetVictor football guidance](https://www.betvictor.com/en-gb/sports/240?tab=1) · [BetVictor Champions League market guide](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/all#) · [BengaBet rules](https://bengabet.com/Rules)
- **Movement.** Opening and subsequent like-for-like quotes were **not observed** for any of the nine fixtures. The observations include different books, lines or payout terms, so they cannot establish price movement. The observation time applies to the research checkpoint. Each complete market below uses one book, one page or coupon row, one period, one line and one displayed snapshot.
- **Pricing and tier.** Raw implied probability is `1 / decimal odds`, with bookmaker margin included. Snapshot EV is the modeled net return per unit at the displayed price on normal completion, `p × odds − 1`. For pushes and split lines use `win × (odds − 1) + halfWin × (odds − 1)/2 − halfLoss/2 − loss`. DNB uses unconditional win and loss probabilities in that formula, with zero net return on draws. For DNB the forecast and tier use unconditional full-win p. The conditional p shown for comparison excludes draws and is the counterpart to `1 / odds`. Snapshot EV is withheld for an incomplete price set. HIGH PROBABILITY requires p ≥ 65% and EV ≥ +1%, with BEST VALUE requiring p ≥ 40% and EV ≥ +3%. Both require verified availability, settlement and sufficient evidence. Negative EV or any failed check yields NO BET. Confidence grades the supporting evidence. Loss risk is the probability of losing the stake, with draws separately shown for DNB. Value depends on price. The other market outcomes are shown for price comparison. Large model-to-price gaps on long shots, especially Sabah, expose sensitivity to the five-game, UCL-only strength estimates.

## 1. Slavia Prague at Bayern Munich

**Kickoff 20:00 UTC · NO BET.** Both forecasts are negative at the observed snapshot prices. [ESPN 401915284](https://www.espn.com/soccer/match/_/gameId/401915284) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201602) · [BB coupon, event 6005](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13)

- **Primary — Bayern Munich win.** p 74.3% (67.4%–77.5%). Confidence **MODERATE**.
- **Runner-up — Over 2.5 goals.** p 75.8% (65.6%–83.4%). Confidence **LOW**.

**Evidence.** Bayern scored 13 and Slavia conceded 10 in their first five Champions League matches. **Limitation.** Bayern’s recent form was mixed, and Slavia’s domestic form and both lineups remain unknown. [Stage 1, match 1](specialist-stats.md#1-slavia-prague-vs-bayern-munich)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BV | 1X2 | Bayern Munich | 1.1538 | 86.7% | 74.3% | -14.3% |
| BV | 1X2 | Draw | 7.50 | 13.3% | 14.4% | +7.8% |
| BV | 1X2 | Slavia Prague | 13.0 | 7.7% | 11.4% | +47.6% |
| BB | Total 2.5 | Over 2.5 | 1.25 | 80.0% | 75.8% | -5.3% |
| BB | Total 2.5 | Under 2.5 | 3.90 | 25.6% | 24.2% | -5.6% |

## 2. Manchester City at Barcelona

**Kickoff 20:00 UTC · NO BET.** Both forecast EVs are positive in the base case. Downside scenarios take each below the minimum tier EV, and current prices remain unverified. [ESPN 401915285](https://www.espn.com/soccer/match/_/gameId/401915285) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201315) · [BB coupon, event 6004](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13)

- **Primary — Over 2.5 goals.** p 85.7% (77.4%–91.2%). Confidence **MODERATE**.
- **Runner-up — Barcelona win.** p 66.7% (58.9%–71.4%). Confidence **LOW**.

**Evidence.** Barcelona and City scored 18 and 14 goals respectively in five Champions League games, and Barcelona scored at least twice in each of its last five in all competitions. **Limitation.** City’s true strength remains uncertain in a five-game sample, and the low-tempo scenario removes the apparent totals edge. [Stage 1, match 2](specialist-stats.md#2-manchester-city-vs-barcelona)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BB | Total 2.5 | Over 2.5 | 1.23 | 81.3% | 85.7% | +5.4% |
| BB | Total 2.5 | Under 2.5 | 4.10 | 24.4% | 14.3% | -41.5% |
| BV | 1X2 | Barcelona | 1.70 | 58.8% | 66.7% | +13.4% |
| BV | 1X2 | Draw | 4.50 | 22.2% | 15.3% | -31.0% |
| BV | 1X2 | Manchester City | 3.80 | 26.3% | 17.9% | -31.8% |

## 3. Paris Saint-Germain at Aston Villa

**Kickoff 20:00 UTC · NO BET.** The BTTS edge is scenario-sensitive and lacks a verified current quote, while PSG DNB is negative at the observed price. [ESPN 401915286](https://www.espn.com/soccer/match/_/gameId/401915286) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843203423)

- **Primary — Both teams to score — Yes.** p 77.4% (69.7%–83.2%). Confidence **LOW**.
- **Runner-up — PSG draw no bet.** full win 43.9% (37.1%–49.7%), push 19.9%, loss 36.1%, win given no draw 54.9%. Confidence **LOW**.

**Evidence.** PSG scored 22 in five Champions League games, and Villa scored in three of its last five overall. **Limitation.** Villa drew three of those five, and the low-tempo scenario takes BTTS Yes below break-even at the indexed quote. [Stage 1, match 3](specialist-stats.md#3-paris-saint-germain-vs-aston-villa)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BV | BTTS | Yes | 1.40 | 71.4% | 77.4% | +8.4% |
| BV | BTTS | No | 2.70 | 37.0% | 22.6% | -39.0% |
| BV | DNB | Aston Villa | 2.625 | 38.1% | 36.1% | +14.8% |
| BV | DNB | Paris Saint-Germain | 1.4444 | 69.2% | 43.9% | -16.6% |

## 4. Club Brugge at Napoli

**Kickoff 20:00 UTC · NO BET.** The positive snapshot EVs rely on the UCL scoring estimate despite conflicting domestic evidence, and neither quote is verified as current. [ESPN 401915287](https://www.espn.com/soccer/match/_/gameId/401915287) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201357) · [BB coupon, event 6009](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13)

- **Primary — Over 2.5 goals.** p 77.5% (67.5%–84.8%). Confidence **LOW**.
- **Runner-up — Both teams to score — Yes.** p 75.8% (67.9%–81.9%). Confidence **LOW**.

**Evidence.** Napoli conceded 13 and Brugge conceded 10 in their first five Champions League matches. **Limitation.** Napoli scored once in its last three Serie A games, and these two selections depend on much of the same scoring evidence. [Stage 1, match 4](specialist-stats.md#4-club-brugge-vs-napoli)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BB | Total 2.5 | Over 2.5 | 1.43 | 69.9% | 77.5% | +10.8% |
| BB | Total 2.5 | Under 2.5 | 2.80 | 35.7% | 22.5% | -37.0% |
| BV | BTTS | Yes | 1.40 | 71.4% | 75.8% | +6.1% |
| BV | BTTS | No | 2.70 | 37.0% | 24.2% | -34.7% |

## 5. Sporting CP at AS Roma

**Kickoff 20:00 UTC · NO BET.** Both forecast EVs are negative at the snapshot prices, and a current quote was not verified. [ESPN 401915288](https://www.espn.com/soccer/match/_/gameId/401915288) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201605)

- **Primary — Roma draw no bet.** full win 49.4% (42.7%–54.3%), push 21.5%, loss 29.1%, win given no draw 63.0%. Confidence **LOW**.
- **Runner-up — Both teams to score — Yes.** p 67.7% (59.5%–74.4%). Confidence **LOW**.

**Evidence.** Roma scored 12 in five Champions League matches and earned a 2–2 draw at PSG. **Limitation.** Sporting conceded just six in five and sits five points above Roma, which limits confidence in the home side. [Stage 1, match 5](specialist-stats.md#5-sporting-cp-vs-as-roma)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BV | DNB | AS Roma | 1.25 | 80.0% | 49.4% | -16.7% |
| BV | DNB | Sporting CP | 3.60 | 27.8% | 29.1% | +26.2% |
| BV | BTTS | Yes | 1.4706 | 68.0% | 67.7% | -0.4% |
| BV | BTTS | No | 2.45 | 40.8% | 32.3% | -20.9% |

## 6. Galatasaray at AEK Athens

**Kickoff 20:00 UTC · NO BET.** The indexed event page showed no selections, the fallback coupon lacked BTTS No, and the published Over 2.5 price gives negative model EV. [ESPN 401915289](https://www.espn.com/soccer/match/_/gameId/401915289) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201074) · [BB coupon, event 6003](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13)

- **Primary — Both teams to score — Yes.** p 65.5% (57.1%–72.5%). Confidence **LOW**.
- **Runner-up — Over 2.5 goals.** p 64.4% (53.6%–73.4%). Confidence **LOW**.

**Evidence.** Both teams scored in four of Galatasaray’s last five games, and AEK conceded 12 times across five Champions League games. **Limitation.** AEK scored just five in those European games, making its contribution uncertain and leaving Galatasaray to carry the total if AEK blanks. [Stage 1, match 6](specialist-stats.md#6-galatasaray-vs-aek-athens)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BB | BTTS | Yes | 1.46 | 68.5% | 65.5% | — |
| BB | BTTS | No | not observed | — | 34.5% | — |
| BB | Total 2.5 | Over 2.5 | 1.52 | 65.8% | 64.4% | -2.0% |
| BB | Total 2.5 | Under 2.5 | 2.50 | 40.0% | 35.6% | -11.1% |

## 7. Feyenoord Rotterdam at Viking FK

**Kickoff 17:45 UTC · NO BET.** Viking DNB has the largest positive snapshot EV among the forecast selections, but the direct page returned a location restriction and the price is unverified as current. [ESPN 401915290](https://www.espn.com/soccer/match/_/gameId/401915290) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201356) · [BB coupon, event 6001](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13)

- **Primary — Viking draw no bet.** full win 55.7% (48.6%–60.4%), push 20.1%, loss 24.2%, win given no draw 69.7%. Confidence **LOW**.
- **Runner-up — Over 2.5 goals.** p 70.9% (60.2%–79.2%). Confidence **LOW**.

**Evidence.** Feyenoord scored four in five Champions League games, while Viking scored three or more in each of its three UEFA home games this season. **Limitation.** Viking also conceded 12 in five league-phase games, and the Stavanger pitch and weather are unverified. [Stage 1, match 7](specialist-stats.md#7-feyenoord-rotterdam-vs-viking-fk) · [UEFA matchday preview](https://www.uefa.com/uefachampionsleague/news/02ac-2239f7c406c6-21d2b427ccbd-1000--champions-league-matchday-6-key-stats-and-what-to-look-o/)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BV | DNB | Viking FK | 2.00 | 50.0% | 55.7% | +31.5% |
| BV | DNB | Feyenoord Rotterdam | 1.75 | 57.1% | 24.2% | -37.6% |
| BB | Total 2.5 | Over 2.5 | 1.37 | 73.0% | 70.9% | -2.9% |
| BB | Total 2.5 | Under 2.5 | 3.05 | 32.8% | 29.1% | -11.1% |

## 8. RB Leipzig at Manchester United

**Kickoff 20:00 UTC · NO BET.** Both forecast EVs are negative at the observed snapshot prices. [ESPN 401915371](https://www.espn.com/soccer/match/_/gameId/401915371) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201358) · [BB coupon, event 6007](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13)

- **Primary — Over 2.5 goals.** p 72.5% (62.0%–80.6%). Confidence **LOW**.
- **Runner-up — Both teams to score — Yes.** p 68.7% (60.7%–75.2%). Confidence **LOW**.

**Evidence.** Leipzig’s last five games averaged 5.4 goals and United’s averaged 3.8. **Limitation.** Lineups remain unverified, and both forecasts depend heavily on the same scoring assumptions. [Stage 1, match 8](specialist-stats.md#8-rb-leipzig-vs-manchester-united)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BB | Total 2.5 | Over 2.5 | 1.34 | 74.6% | 72.5% | -2.8% |
| BB | Total 2.5 | Under 2.5 | 3.20 | 31.2% | 27.5% | -12.1% |
| BV | BTTS | Yes | 1.2857 | 77.8% | 68.7% | -11.7% |
| BV | BTTS | No | 3.25 | 30.8% | 31.3% | +1.7% |

## 9. Sabah FK at Villarreal

**Kickoff 17:45 UTC · NO BET.** Both forecast EVs are negative at the observed snapshot prices. [ESPN 401915372](https://www.espn.com/soccer/match/_/gameId/401915372) · [BV indexed event source](https://www.betvictor.com/en-gb/sports/240/meetings/724920510/events/2843201604) · [BB coupon, event 6002](https://bengabet.com/content/Documents/Round%2096%20BENGABET.pdf#page=13)

- **Primary — Villarreal win.** p 60.4% (53.0%–65.0%). Confidence **MODERATE**.
- **Runner-up — Over 2.5 goals.** p 76.1% (65.9%–83.6%). Confidence **LOW**.

**Evidence.** Sabah conceded four goals in three of five Champions League games, and Villarreal won four of its last five overall. **Limitation.** Villarreal also conceded 14 in five European games, and Sabah’s domestic form is missing from the Stage 1 evidence. [Stage 1, match 9](specialist-stats.md#9-sabah-fk-vs-villarreal)

| Source | Market | Outcome | Snapshot decimal | Implied | Model full win | Snapshot EV |
|---|---|---|---:|---:|---:|---:|
| BV | 1X2 | Villarreal | 1.1538 | 86.7% | 60.4% | -30.3% |
| BV | 1X2 | Draw | 7.50 | 13.3% | 18.4% | +37.7% |
| BV | 1X2 | Sabah FK | 13.0 | 7.7% | 21.2% | +176.0% |
| BB | Total 2.5 | Over 2.5 | 1.25 | 80.0% | 76.1% | -4.9% |
| BB | Total 2.5 | Under 2.5 | 3.90 | 25.6% | 23.9% | -6.6% |

## Agent

- **Role and execution.** Markets specialist, Stage 2 of 3, completed by one Codex agent. Stage 1's accepted report and model were inputs. No parallel research agents, scout or independent reviewer ran in this stage.
- **Sources used.** UEFA fixture and preview pages, Stage 1's ESPN evidence and fitted model, public indexed BetVictor GB market pages and guidance, and BengaBet's public coupon, sportsbook page and rules. Market checks ran in one Champions League batch, with one fallback and no retry after the access restriction. No geo, login or paywall access control was bypassed.
- **Facts, estimates and gaps.** Fixture details, team results, displayed quotes and published market definitions are sourced facts. Forecast ranking, confidence, p, scenario sensitivity and EV are estimates. Current price availability, comparable opening or later quotes, team news and Stavanger conditions remain unknown. Scorers and other lines outside the forecast pairs were not evaluated.
- **Changes to the handoff.** AEK–Galatasaray's Over 2.5 replaces the original Galatasaray DNB runner-up, whose conditional win estimate was 52.4% and whose scenario range crossed 50%. The new runner-up is a separate, correlated goals forecast. Match 8 uses the rerun model's Over 2.5 estimate of 72.5%; Stage 1's rounded table and prose differed.
