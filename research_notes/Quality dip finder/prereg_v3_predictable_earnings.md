# Pre-registration v3: which companies' earnings hold up after a dip? (bench selection)

**Written:** 12-Dec-2026, before computing anything · **Author:** Claude (cloud) · **Status:** FROZEN at commit
**Stage:** 3 (signals) → picks the stage-4 "dip-ready bench". Research, not SEBI-registered advice.

## Why
- The side check (`side_foresight_upper_bound.md`) showed that knowing whether earnings hold over the next 4 quarters is worth
  about +42 pts (India) and +21 pts (US) of 12-month excess on "intact" dips.
- About 45% of those dips "broke".
- If traits **known at the time of the dip** predict "held", the bench should be made of such companies, because their futures are
  easier to foresee.

## Data
- v1 Intact events at the 30% threshold with a measure-A label from `side_foresight_events.csv` (held / flat / broke).
- **India = exploration** (looking is allowed). **US = confirmation** (only the traits frozen after exploration are tested there).

## Candidate traits (all point-in-time, from data already cached; fixed now)
1. Earnings stability: share of positive TTM-EPS YoY changes over the last 12 quarters.
2. EPS volatility: coefficient of variation of quarterly EPS over the last 12 quarters.
3. Revenue growth consistency: number of the last 8 quarters with revenue YoY > 0.
4. Margin stability: standard deviation of net margin over the last 12 quarters.
5. Size: market cap at the event (log).
6. Depth of the fall: drawdown at the event.
7. Market-wide vs idiosyncratic flag (v1 definition).
8. Trailing P/E vs its own 5-year median (v1 "cheap" ratio).
9. Growth level: TTM EPS YoY at the event.

## Method
1. **India exploration:**
   - For each trait, the held-rate by tercile, and a logistic regression of held (vs flat or broke) on all traits (standardised).
   - **Selection rule:** keep at most 3 traits whose top-vs-bottom tercile held-rate difference is ≥ 10 points **and** whose
     logistic coefficient has the same sign with |z| ≥ 2.
   - Combine them into a simple score (average tercile rank).
   - Commit the chosen traits and score **before** running the US.
2. **US confirmation:**
   - Score top tercile vs bottom tercile held-rate, and the same split's 12-month excess vs the index (cohort mean, Welch t, as in v1).
3. **Verdict:**
   - **Confirmed:** US held-rate gap ≥ 10 points with a two-proportion z ≥ 2, **and** a positive excess gap.
   - **Weak:** right sign, not significant.
   - **Fails:** otherwise, or if no trait passes the India selection.

## Use
- **Confirmed:** the score becomes a bench entry criterion (mainstream).
- **Weak:** it is reported on bench cards as context only (side).
- **Fails:** the bench is chosen by judgement (business understanding, promise ledger) alone.

## Limits
- Survivorship, price-only returns and reported earnings only, as in v1.
- US events come from the same calendar era, so this is a cross-market confirmation, not out-of-time.
