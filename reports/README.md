# IMD PICKS: stage 1 statistics specialist (UCL, 2026-12-08)

**Question:** for 9 UCL league-phase matches on 2026-12-08 (UTC), give pre-odds, opponent-adjusted statistical probabilities. Each event gets a full-win p and a scenario range for the candidate lines (1X2, DNB, totals, BTTS, handicaps), plus a primary lean and a distinct alternative. Facts are labelled confirmed, expected or unknown, with a URL and a UTC fetch time.

**Files:**
- `specialist-stats.md`: the report. A copy is written to `artifacts/specialist-stats.md` as requested, but that copy is not committed.
- `ucl_poisson_model.py`: the shrunk Poisson model used.
- `ucl-2026-league-phase-results.json`: the 90 ESPN league-phase results the model was fitted on.

**Limits:**
- No odds were observed: no EV, tiers or bet verdicts are given in this stage.
- No lineups, injuries or weather data.
- The model uses UCL matches only (five per team) and has no domestic strength term.
- Scorer markets were not assessed.
- This is a statistical estimate, not a guarantee of any outcome.
