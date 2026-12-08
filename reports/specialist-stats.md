# Specialist stats report: UCL matchday, 2026-12-08 (IMD PICKS, stage 1 of 3)

Role: statistics specialist. This stage comes **before odds**: no prices were observed or used here, so there is no EV, tier or BET/NO BET verdict in this file. Every price is **not observed** at this stage. The later stages own price, availability and settlement checks.

## Method (inference, reproducible)

- **Data (fact):** all 90 completed UCL 2026-27 league-phase matches (2026-09-08 to 2026-11-25, five per team), from the ESPN scoreboard API `https://site.api.espn.com/apis/site/v2/sports/soccer/uefa.champions/scoreboard?dates=YYYYMMDD`, fetched 2026-12-08T10:36Z. A copy is in `reports/ucl-2026-league-phase-results.json`. Standings come from `.../apis/v2/sports/soccer/uefa.champions/standings`, and last-five form from `.../summary?event=<id>`. All were fetched at the same time.
- **Opponent adjustment:** a Poisson attack/defence model (log-linear) fitted on those 90 matches, so each team's goals for and against are scaled by the strength of the opponents faced.
- **Shrinkage:** a ridge penalty (λ=10) pulls every team rating toward the league baseline, because each team has only five matches. Home advantage is pulled toward ×1.20 and fitted at ×1.28. The fitted baseline is 1.58 goals per team per match. Without shrinkage (λ=2) the model gave implausible results, e.g. Barcelona 4.3 xG against City, which is why the stronger prior is used.
- **Scenarios for the key unknown:** base case; the home side's expected goals cut by 15% (rotation or key absence); the away side's cut by 15%; both cut by 15% (cagey game); both raised by 15% (open game). The p ranges are the min–max over these five.
- **Full-win p for push markets:** whole lines (−1, −2) are shown as win/push probabilities. DNB p is P(win)/(P(win)+P(loss)), i.e. the probability excluding the push.
- **Code:** `reports/ucl_poisson_model.py` (run as `python3 model.py games.json fixtures.json out.json 10`).
- **Known model gaps:** no domestic-league strength, no xG or shot data, no player availability, and an independent-Poisson score model (which tends to underrate draws and 0-0/1-1 results). Goalscorer markets were **not assessed**: no player-level data was collected.
- Confidence labels reflect evidence quality, not p. The settled-record calibration figures in the brief (main picks hit 61.9% vs 64.6% forecast) suggest a slight overconfidence. They were not used as evidence.

## 1. Slavia Prague vs Bayern Munich

Kick-off 2026-12-08T20:00Z (ESPN event 401915284, https://www.espn.com/soccer/match/_/gameId/401915284), venue per ESPN: Allianz Arena. Bayern Munich at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): Bayern Munich 2-2-1 13-7; Slavia Prague 0-1-4 5-10. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Bayern (ESPN abbr. MUN) D1-1 v KOE (Bundesliga 11-20), L2-1 at LILL (UCL 11-25), D0-0 at HSV (Bundesliga 11-28), W6-1 v BSC (German Cup 12-01), W1-0 v SCP (Bundesliga 12-04). Slavia: ESPN lists only UCL games: L3-2 v RCL, L2-0 at SAB, D2-2 at FEN, L2-1 v ARS, L1-0 v VIL (no domestic games listed).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals Bayern Munich 2.89 – Slavia Prague 1.09.

| Market (full time) | base p | scenario range |
|---|---|---|
| Bayern Munich win | 0.74 | 0.67–0.77 |
| Draw | 0.14 | 0.12–0.18 |
| Slavia Prague win | 0.11 | 0.09–0.15 |
| Bayern Munich DNB (push on draw; p = win share excluding draws) | 0.87 | 0.82–0.90 |
| Slavia Prague DNB (same basis) | 0.13 | 0.10–0.18 |
| Over 2.5 | 0.76 | 0.66–0.83 |
| Over 3.5 | 0.56 | 0.44–0.67 |
| BTTS yes | 0.63 | 0.55–0.69 |
| Bayern Munich −1.5 | 0.54 | 0.45–0.59 |
| Bayern Munich −2.5 | 0.34 | 0.26–0.40 |
| Slavia Prague −1.5 | 0.04 | 0.03–0.05 |
| Bayern Munich −1 (win / push) | 0.54 / 0.20 | 0.45/0.18–0.59/0.22 |
| Bayern Munich −2 (win / push) | 0.34 / 0.20 | 0.26/0.19–0.40/0.21 |
| Slavia Prague −1 (win / push) | 0.04 / 0.07 | 0.03/0.06–0.05/0.10 |

Scenarios tested for the key unknown (Bayern rotation after a Bundesliga game on 12-04; Slavia lineup): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: Bayern Munich win, p 0.74 (range 0.67–0.77), confidence MODERATE.
- Alternative: Over 2.5 goals, p 0.76 (0.66–0.83), confidence LOW.
- Key evidence: Slavia have 1 point and a −5 goal difference from five UCL games and have lost four in a row there; Bayern's attack rates well above the UCL average after opponent adjustment.
- Limitation: Only five UCL games per team, and the model has no domestic data. Shrinkage probably understates Bayern's real edge, and Bayern's last-five form (two wins, two draws, one loss) is mixed.
- Unanswered: Bayern's injuries and rotation; Slavia's domestic form (ESPN did not list it).

## 2. Manchester City vs Barcelona

Kick-off 2026-12-08T20:00Z (ESPN event 401915285, https://www.espn.com/soccer/match/_/gameId/401915285), venue per ESPN: Spotify Camp Nou. Barcelona at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): Barcelona 4-0-1 18-7; Manchester City 3-1-1 14-9. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Barcelona W3-2 v VIL (LaLiga 11-22), W4-1 at SAB (UCL 11-25), W5-1 at DEP (LaLiga 11-29), W2-1 v ATM (LaLiga 12-02), W4-1 v CEL (LaLiga 12-05). Man City D1-1 v FUL, D2-2 v NAP (UCL), D2-2 at ARS, W2-0 v LEE, D1-1 at BRE (Premier League except UCL).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals Barcelona 3.13 – Manchester City 1.67.

| Market (full time) | base p | scenario range |
|---|---|---|
| Barcelona win | 0.67 | 0.59–0.71 |
| Draw | 0.15 | 0.14–0.18 |
| Manchester City win | 0.18 | 0.14–0.23 |
| Barcelona DNB (push on draw; p = win share excluding draws) | 0.79 | 0.72–0.83 |
| Manchester City DNB (same basis) | 0.21 | 0.17–0.28 |
| Over 2.5 | 0.86 | 0.77–0.91 |
| Over 3.5 | 0.71 | 0.58–0.80 |
| BTTS yes | 0.78 | 0.71–0.83 |
| Barcelona −1.5 | 0.48 | 0.39–0.53 |
| Barcelona −2.5 | 0.31 | 0.22–0.35 |
| Manchester City −1.5 | 0.08 | 0.06–0.11 |
| Barcelona −1 (win / push) | 0.48 / 0.19 | 0.39/0.17–0.53/0.20 |
| Barcelona −2 (win / push) | 0.31 / 0.18 | 0.22/0.17–0.35/0.19 |
| Manchester City −1 (win / push) | 0.08 / 0.10 | 0.06/0.08–0.11/0.12 |

Scenarios tested for the key unknown (City's lineup and tempo; Barcelona's defensive line under pressure): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: Over 2.5 goals, p 0.86 (0.77–0.91), confidence MODERATE.
- Alternative: Barcelona win, p 0.67 (0.59–0.71), confidence LOW.
- Key evidence: Barcelona have scored 18 in five UCL games and won all five of their latest games, scoring 2–5 each time; City have drawn four of their last five, conceding in four.
- Limitation: The UCL-only model rates City only from five games and almost certainly understates them, so read the Barcelona win p as an upper bound. The totals lean rests on a high-scoring UCL season baseline (1.58 goals per team per game).
- Unanswered: Lineups and injuries for both sides.

## 3. Paris Saint-Germain vs Aston Villa

Kick-off 2026-12-08T20:00Z (ESPN event 401915286, https://www.espn.com/soccer/match/_/gameId/401915286), venue per ESPN: Villa Park. Aston Villa at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): Aston Villa 3-0-2 12-7; Paris Saint-Germain 4-1-0 22-7. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Aston Villa D0-0 v SUN (PL 11-21), L1-0 at GAL (UCL 11-24), D2-2 at IPS (PL), W2-1 v EVE (PL), D3-3 v CRY (PL 12-05). PSG W1-0 v TRY, W3-2 at NICE, D2-2 v ROMA (UCL 11-25), W2-0 v LOR, W2-0 at TOU (Ligue 1 12-04).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals Aston Villa 2.02 – Paris Saint-Germain 2.23.

| Market (full time) | base p | scenario range |
|---|---|---|
| Aston Villa win | 0.36 | 0.30–0.42 |
| Draw | 0.20 | 0.18–0.22 |
| Paris Saint-Germain win | 0.44 | 0.37–0.50 |
| Aston Villa DNB (push on draw; p = win share excluding draws) | 0.45 | 0.38–0.53 |
| Paris Saint-Germain DNB (same basis) | 0.55 | 0.47–0.62 |
| Over 2.5 | 0.80 | 0.70–0.87 |
| Over 3.5 | 0.61 | 0.49–0.72 |
| BTTS yes | 0.77 | 0.70–0.83 |
| Aston Villa −1.5 | 0.20 | 0.15–0.23 |
| Aston Villa −2.5 | 0.09 | 0.06–0.11 |
| Paris Saint-Germain −1.5 | 0.26 | 0.20–0.30 |
| Aston Villa −1 (win / push) | 0.20 / 0.17 | 0.15/0.15–0.23/0.19 |
| Aston Villa −2 (win / push) | 0.09 / 0.11 | 0.06/0.09–0.11/0.12 |
| Paris Saint-Germain −1 (win / push) | 0.26 / 0.18 | 0.20/0.17–0.30/0.20 |

Scenarios tested for the key unknown (PSG rotation and Villa's home intensity): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: Both teams to score: yes, p 0.77 (0.70–0.83), confidence LOW.
- Alternative: PSG draw-no-bet, p 0.55 (0.47–0.62), confidence LOW.
- Key evidence: PSG are top-two in UCL attack (22 GF) and Villa have scored in 3 of their last 5; the model has both sides near 2 expected goals.
- Limitation: The side markets are close to a coin flip, and Villa's recent form is draw-heavy (three draws in five), which the UCL-only model does not see.
- Unanswered: Team news for both sides.

## 4. Club Brugge vs Napoli

Kick-off 2026-12-08T20:00Z (ESPN event 401915287, https://www.espn.com/soccer/match/_/gameId/401915287), venue per ESPN: Stadio Diego Armando Maradona. Napoli at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): Napoli 1-1-3 8-13; Club Brugge 3-0-2 11-10. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Napoli D1-1 v LAZ, W1-0 v TOR, D2-2 at MNC (UCL 11-24), D0-0 at SAS, L1-0 v LEC (Serie A 12-05). Club Brugge W2-1 at PSV (UCL), D1-1 v AND, W5-1 at KVM, L3-0 v LIV (UCL 11-25), L3-1 at STL (Belgian league 11-29).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals Napoli 2.06 – Club Brugge 2.03.

| Market (full time) | base p | scenario range |
|---|---|---|
| Napoli win | 0.40 | 0.34–0.46 |
| Draw | 0.20 | 0.19–0.22 |
| Club Brugge win | 0.39 | 0.33–0.45 |
| Napoli DNB (push on draw; p = win share excluding draws) | 0.51 | 0.43–0.58 |
| Club Brugge DNB (same basis) | 0.49 | 0.42–0.57 |
| Over 2.5 | 0.78 | 0.68–0.85 |
| Over 3.5 | 0.58 | 0.46–0.69 |
| BTTS yes | 0.76 | 0.68–0.82 |
| Napoli −1.5 | 0.23 | 0.17–0.26 |
| Napoli −2.5 | 0.11 | 0.07–0.13 |
| Club Brugge −1.5 | 0.22 | 0.16–0.25 |
| Napoli −1 (win / push) | 0.23 / 0.18 | 0.17/0.17–0.26/0.20 |
| Napoli −2 (win / push) | 0.11 / 0.12 | 0.07/0.10–0.13/0.14 |
| Club Brugge −1 (win / push) | 0.22 / 0.18 | 0.16/0.16–0.25/0.19 |

Scenarios tested for the key unknown (Napoli's scoring drought domestically versus their UCL leakiness): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: No supported side. Statistical lean: Over 2.5 goals, p 0.78 (0.68–0.85), confidence LOW.
- Alternative: Both teams to score: yes, p 0.76 (0.68–0.82), confidence LOW. This is strongly correlated with the primary, so it is not independent support.
- Key evidence: Napoli conceded 13 in five UCL games and Brugge conceded 10, so both defences rate below average after opponent adjustment.
- Limitation: Napoli's domestic form points the other way: one goal in their last three Serie A games, and no more than two total goals in any of their last four Serie A games. That conflicts with the UCL-only totals estimate, hence LOW confidence.
- Unanswered: Napoli's injuries; whether the draw-heavy domestic pattern carries over.

## 5. Sporting CP vs AS Roma

Kick-off 2026-12-08T20:00Z (ESPN event 401915288, https://www.espn.com/soccer/match/_/gameId/401915288), venue per ESPN: Olimpico. AS Roma at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): AS Roma 1-2-2 12-10; Sporting CP 3-1-1 10-6. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Roma W3-0 v SAS, W5-1 at PAR, D2-2 at PSG (UCL 11-25), W4-0 v MON, L1-0 at BOL (Serie A 12-04). Sporting W1-0 v MFC, W4-0 v UDS (cup), D2-2 v MAN (UCL 11-25), L2-0 at FCP, W3-2 v MAR (Portuguese league 12-04).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals AS Roma 2.02 – Sporting CP 1.52.

| Market (full time) | base p | scenario range |
|---|---|---|
| AS Roma win | 0.49 | 0.43–0.54 |
| Draw | 0.21 | 0.20–0.24 |
| Sporting CP win | 0.29 | 0.24–0.34 |
| AS Roma DNB (push on draw; p = win share excluding draws) | 0.63 | 0.56–0.69 |
| Sporting CP DNB (same basis) | 0.37 | 0.31–0.44 |
| Over 2.5 | 0.69 | 0.58–0.77 |
| Over 3.5 | 0.47 | 0.35–0.58 |
| BTTS yes | 0.68 | 0.59–0.74 |
| AS Roma −1.5 | 0.29 | 0.22–0.32 |
| AS Roma −2.5 | 0.14 | 0.10–0.16 |
| Sporting CP −1.5 | 0.13 | 0.10–0.16 |
| AS Roma −1 (win / push) | 0.29 / 0.21 | 0.22/0.20–0.32/0.22 |
| AS Roma −2 (win / push) | 0.14 / 0.15 | 0.10/0.13–0.16/0.16 |
| Sporting CP −1 (win / push) | 0.13 / 0.16 | 0.10/0.14–0.16/0.18 |

Scenarios tested for the key unknown (Roma home edge versus Sporting's better UCL defence): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: AS Roma draw-no-bet, p 0.63 (0.56–0.69), confidence LOW.
- Alternative: Both teams to score: yes, p 0.68 (0.60–0.74), confidence LOW.
- Key evidence: Roma have scored 12 in five UCL games (including 2-2 at PSG) and won 3 of their last 4 Serie A games, with a +10 goal difference over those four; Sporting conceded only 6 in the UCL.
- Limitation: Sporting lead the UCL table by 5 points over Roma, and the model's Roma lean comes mainly from home advantage plus Roma's UCL attack rate.
- Unanswered: Lineups for both sides.

## 6. Galatasaray vs AEK Athens

Kick-off 2026-12-08T20:00Z (ESPN event 401915289, https://www.espn.com/soccer/match/_/gameId/401915289), venue per ESPN: OPAP Arena. AEK Athens at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): AEK Athens 1-0-4 5-12; Galatasaray 3-0-2 9-9. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): AEK L3-2 v RMA (UCL), W2-1 v LEV, W1-0 at KAL, L1-0 at COMO (UCL 11-24), W3-2 v PAOK (Greek league 11-29). Galatasaray W4-3 v AMED, W2-1 v SAM, W1-0 v AVL (UCL 11-24), D1-1 at BES, W3-2 v CAY (Turkish league 12-04).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals AEK Athens 1.62 – Galatasaray 1.70.

| Market (full time) | base p | scenario range |
|---|---|---|
| AEK Athens win | 0.37 | 0.31–0.42 |
| Draw | 0.23 | 0.21–0.25 |
| Galatasaray win | 0.40 | 0.34–0.45 |
| AEK Athens DNB (push on draw; p = win share excluding draws) | 0.48 | 0.41–0.55 |
| Galatasaray DNB (same basis) | 0.52 | 0.45–0.59 |
| Over 2.5 | 0.64 | 0.54–0.73 |
| Over 3.5 | 0.42 | 0.31–0.53 |
| BTTS yes | 0.66 | 0.57–0.73 |
| AEK Athens −1.5 | 0.18 | 0.14–0.21 |
| AEK Athens −2.5 | 0.07 | 0.05–0.09 |
| Galatasaray −1.5 | 0.21 | 0.16–0.24 |
| AEK Athens −1 (win / push) | 0.18 / 0.19 | 0.14/0.17–0.21/0.21 |
| AEK Athens −2 (win / push) | 0.07 / 0.11 | 0.05/0.09–0.09/0.12 |
| Galatasaray −1 (win / push) | 0.21 / 0.20 | 0.16/0.18–0.24/0.21 |

Scenarios tested for the key unknown (Galatasaray's away level versus AEK's weak UCL attack): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: Both teams to score: yes, p 0.66 (0.57–0.73), confidence LOW.
- Alternative: Galatasaray draw-no-bet, p 0.52 (0.45–0.59), confidence LOW. No real edge.
- Key evidence: Galatasaray (9-9 UCL) and AEK have both scored in 4 of their last 5 games; four of Galatasaray's last five finished with both teams scoring.
- Limitation: Both outcome markets are close to 50/50, and AEK's UCL attack (5 goals) is weak, which could keep this low-scoring.
- Unanswered: Team news; the away travel factor.

## 7. Feyenoord Rotterdam vs Viking FK

Kick-off 2026-12-08T17:45Z (ESPN event 401915290, https://www.espn.com/soccer/match/_/gameId/401915290), venue per ESPN: Viking Stadion. Viking FK at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): Viking FK 1-1-3 9-12; Feyenoord Rotterdam 1-0-4 4-12. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Viking W5-1 v KFUM, L3-2 at TRO, L2-0 at ATM (UCL 11-25), W7-2 v VAL, W5-3 at MOL (Norwegian league 12-04). Feyenoord L5-3 at HEE, L3-2 v EXC, L1-0 v FCP (UCL 11-24), D1-1 v AJA, L1-0 at WIL (Eredivisie 12-05).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals Viking FK 2.23 – Feyenoord Rotterdam 1.43.

| Market (full time) | base p | scenario range |
|---|---|---|
| Viking FK win | 0.56 | 0.49–0.60 |
| Draw | 0.20 | 0.18–0.22 |
| Feyenoord Rotterdam win | 0.24 | 0.20–0.29 |
| Viking FK DNB (push on draw; p = win share excluding draws) | 0.70 | 0.63–0.75 |
| Feyenoord Rotterdam DNB (same basis) | 0.30 | 0.25–0.37 |
| Over 2.5 | 0.71 | 0.60–0.79 |
| Over 3.5 | 0.50 | 0.38–0.61 |
| BTTS yes | 0.68 | 0.60–0.75 |
| Viking FK −1.5 | 0.34 | 0.27–0.38 |
| Viking FK −2.5 | 0.18 | 0.13–0.21 |
| Feyenoord Rotterdam −1.5 | 0.11 | 0.08–0.13 |
| Viking FK −1 (win / push) | 0.34 / 0.21 | 0.27/0.20–0.38/0.23 |
| Viking FK −2 (win / push) | 0.18 / 0.17 | 0.13/0.15–0.21/0.18 |
| Feyenoord Rotterdam −1 (win / push) | 0.11 / 0.14 | 0.08/0.12–0.13/0.16 |

Scenarios tested for the key unknown (December conditions in Stavanger (weather and pitch not verified) and how sharp Viking are late in their domestic season): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: Viking FK draw-no-bet, p 0.70 (0.63–0.75), confidence LOW.
- Alternative: Over 2.5 goals, p 0.71 (0.60–0.79), confidence LOW.
- Key evidence: Feyenoord have one point from their last five games in all competitions and the worst UCL attack of these 18 teams (4 GF); Viking score heavily at home domestically.
- Limitation: Viking conceded 12 in five UCL games, the step up from Norwegian league opponents is large, and the weather and pitch were not observed.
- Unanswered: Venue conditions; Feyenoord's injury list.

## 8. RB Leipzig vs Manchester United

Kick-off 2026-12-08T20:00Z (ESPN event 401915371, https://www.espn.com/soccer/match/_/gameId/401915371), venue per ESPN: Old Trafford. Manchester United at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): Manchester United 2-1-2 10-10; RB Leipzig 2-0-3 8-12. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Man United (ESPN abbr. MAN) L4-0 at LIV, D2-2 at SCP (UCL 11-25), L4-0 v BRE, L2-1 at NEW, W3-1 v COV (PL 12-05). RB Leipzig W5-1 at FCU, W3-1 v RCL (UCL 11-24), D2-2 at SCF, W5-4 at B04 (cup), L3-1 v M05 (Bundesliga 12-05).
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals Manchester United 2.33 – RB Leipzig 1.43.

| Market (full time) | base p | scenario range |
|---|---|---|
| Manchester United win | 0.58 | 0.51–0.62 |
| Draw | 0.19 | 0.18–0.22 |
| RB Leipzig win | 0.23 | 0.19–0.28 |
| Manchester United DNB (push on draw; p = win share excluding draws) | 0.72 | 0.65–0.77 |
| RB Leipzig DNB (same basis) | 0.28 | 0.23–0.35 |
| Over 2.5 | 0.73 | 0.62–0.81 |
| Over 3.5 | 0.52 | 0.40–0.63 |
| BTTS yes | 0.69 | 0.61–0.75 |
| Manchester United −1.5 | 0.37 | 0.29–0.40 |
| Manchester United −2.5 | 0.20 | 0.14–0.23 |
| RB Leipzig −1.5 | 0.10 | 0.07–0.12 |
| Manchester United −1 (win / push) | 0.37 / 0.21 | 0.29/0.20–0.40/0.23 |
| Manchester United −2 (win / push) | 0.20 / 0.17 | 0.14/0.15–0.23/0.18 |
| RB Leipzig −1 (win / push) | 0.10 / 0.13 | 0.07/0.11–0.12/0.15 |

Scenarios tested for the key unknown (Man United's defensive form (11 goals conceded in their last 4 Premier League games, per ESPN)): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: Over 2.5 goals, p 0.72 (0.62–0.81), confidence LOW.
- Alternative: Both teams to score: yes, p 0.69 (0.61–0.75), confidence LOW. Correlated with the primary.
- Key evidence: Leipzig's last five games averaged 5.4 total goals and United's averaged 3.8 (from ESPN last-five scores); both sides concede regularly.
- Limitation: The model's United-win lean (0.58) conflicts with United's poor recent form, so no side is supported. Totals at 3.5 are close to 50/50 (0.52).
- Unanswered: United's lineup and injuries.

## 9. Sabah FK vs Villarreal

Kick-off 2026-12-08T17:45Z (ESPN event 401915372, https://www.espn.com/soccer/match/_/gameId/401915372), venue per ESPN: Estadio de la Cerámica. Villarreal at home.

**Facts (confirmed, ESPN, fetched 2026-12-08T10:36Z):**

- UCL league phase (W-D-L, GF-GA): Villarreal 2-0-3 9-14; Sabah FK 1-0-4 5-14. Source: https://site.api.espn.com/apis/v2/sports/soccer/uefa.champions/standings
- Last five, all competitions as listed by ESPN (summary endpoint `lastFiveGames`): Villarreal L3-2 at BAR, W1-0 at SLP (UCL 11-25), W2-1 at CEL, W2-1 at SES (cup), W3-1 v RSO (LaLiga 12-05). Sabah: ESPN lists only UCL games: L4-0 at MAN, W2-0 v SLP, L2-1 v DOR, L4-1 at VFK, L4-1 v BAR.
- Lineups, goalkeeper, injuries/suspensions: **unknown**. Not in the ESPN summary for this event and not verified elsewhere in this stage.

**Model (inference):** opponent-adjusted, shrunk Poisson from the 90 UCL league-phase matches. Expected goals Villarreal 2.52 – Sabah FK 1.47.

| Market (full time) | base p | scenario range |
|---|---|---|
| Villarreal win | 0.60 | 0.53–0.65 |
| Draw | 0.18 | 0.17–0.21 |
| Sabah FK win | 0.21 | 0.17–0.26 |
| Villarreal DNB (push on draw; p = win share excluding draws) | 0.74 | 0.67–0.79 |
| Sabah FK DNB (same basis) | 0.26 | 0.21–0.33 |
| Over 2.5 | 0.76 | 0.66–0.84 |
| Over 3.5 | 0.56 | 0.44–0.67 |
| BTTS yes | 0.71 | 0.63–0.77 |
| Villarreal −1.5 | 0.40 | 0.32–0.44 |
| Villarreal −2.5 | 0.22 | 0.16–0.26 |
| Sabah FK −1.5 | 0.09 | 0.07–0.12 |
| Villarreal −1 (win / push) | 0.40 / 0.21 | 0.32/0.19–0.44/0.22 |
| Villarreal −2 (win / push) | 0.22 / 0.17 | 0.16/0.16–0.26/0.19 |
| Sabah FK −1 (win / push) | 0.09 / 0.12 | 0.07/0.11–0.12/0.15 |

Scenarios tested for the key unknown (Villarreal rotation after the 12-05 league game; Sabah lineup): base; home side −15% xG; away side −15% xG; both −15% (cagey); both +15% (open). The range column is the min–max across these.

**Statistical lean (not a bet; odds are not part of this stage):**
- Primary: Villarreal win, p 0.60 (0.53–0.65) from the model; probably understated (see limitation). Confidence MODERATE.
- Alternative: Over 2.5 goals, p 0.76 (0.66–0.84), confidence LOW.
- Key evidence: Sabah have conceded 14 in five UCL games, conceding four in three of those five; Villarreal have won four of their last five.
- Limitation: Villarreal's own UCL record (9-14) drags down their rating in a five-game sample. The model has no domestic-league strength term, so the gap in squad quality is not captured.
- Unanswered: Sabah's domestic form (ESPN did not list it); Villarreal team news.

## Agent

- **Role:** statistics specialist (stage 1 of 3). Only this agent ran in this stage. No odds, market, or scout agents ran here, and no agent output beyond this file is claimed.
- **Model:** Claude Opus 5.5 (`claude-opus-5-5`), via Claude Code.
- **Sources used:** the ESPN public site API only (standings, scoreboard and per-event summaries), fetched 2026-12-08T10:36Z. No paywalled, login-gated or geo-blocked source was used.
- **Gaps:**
  - No confirmed lineups, injuries, suspensions or goalkeeper news for any event; all are **unknown**.
  - No domestic-league strength in the model.
  - No xG or shot data.
  - Weather and pitch were not checked (most relevant to event 7, in Stavanger).
  - Scorer markets were not assessed.
  - ESPN lists no domestic games for Slavia Prague or Sabah FK.
  - All p values come from five UCL matches per team, even after shrinkage. Treat them as rough and verify them against market prices in the next stage.
- **Facts vs inference:** the "Facts" bullets are copied from ESPN data. The model p values, ranges, leans and confidence labels are this agent's inferences. "Unanswered" lists what is still open.
