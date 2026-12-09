# Test #22 — Mutual-fund selling → future returns: RESULT (09-Dec-2026)

Pre-registration: `mf_selling_prereg.md` (frozen 07-Dec-2026, last commit 88347d4), run exactly as written incl. Amendments 1–2.
Data: NSE quarterly SHP XBRL, 1,544 of 1,547 companies (FLEXITUFF parse error; LAL, MAHSCOOTER empty at NSE), quarter-end
filings Jun-2018…Dec-2025; Yahoo split-adjusted prices. Output: `mf_selling_outputs/results.json`, `full_run.log`.
Research, not SEBI-registered advice.

## Verdict: **NOT ADOPTED** (both arms)

| Primary (gated) | Estimate (event − same-quarter control, excess vs index) | 95% CI (company bootstrap, 10k) | Halves (2018–21 / 2022–25) | Events / companies |
|---|---|---|---|---|
| Sell (MF stake −2 pp or more in a quarter), 12 m | **−2.4 pp** | −8.4 … +3.9 | +1.0 / −5.9 | 411 / 246 |
| Sell, 6 m | −2.5 pp | −5.8 … +0.9 | −0.5 / −4.4 | 427 / 254 |

- "Selling → further falls" needed ≤ −5 pp at 12 m with the CI below 0, the 6-m sign agreeing and both halves agreeing: the point
  estimate is half the bar, the CI spans zero, and the halves disagree in sign. **Not adopted.**
- "Selling → rebound" needed ≥ +5 pp: the estimate has the wrong sign. **Not adopted.**
- Momentum check (decides label only): within-tercile −2.9 pp, so the small effect is not just momentum — but it is too small and
  too unstable to use.

## Reported, not gated (exploratory — do not act on these; each is a fork of the data)
- Buy arm (MF stake +2 pp or more), 12 m: +4.1 pp (550 events; halves +7.4 / +2.3); 6 m: +0.8 pp, gone within momentum terciles.
- Stricter sell threshold (−3 pp), 12 m: −6.5 pp on 188 events (halves −5.3 / −8.1). Looser (−1.5 pp): −1.5 pp. The dose-response
  is in the expected direction, but −3 pp was one of several reported cuts; it would need its own pre-registered test on fresh
  data (e.g. 2026+ quarters) before it could count.
- Size terciles: small +0.6, mid −5.4, large −1.6 pp. Sector cuts are too small (14–56 events) to read.

## What it means for us
Heavy quarterly MF selling in the ₹1,000–20,000 cr band is, at most, a weak negative (≈ −2 pp a year) that we cannot separate
from noise with 8 years of public data. It does not earn a place as a stage-3 flag or a card note. One more public-data idea
retired (L76). The −3 pp "dose" pattern is logged as a candidate for a future out-of-sample test, not as a finding.
