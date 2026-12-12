# Quality dip finder: v2 (entry timing), Stage A results

**Date:** 12-Dec-2026 · **Pre-registration:** `prereg_v2_entry_timing.md` (frozen at commit 183789f, before any v2 number) ·
**Author:** Claude (cloud subagent)
**Stage:** 3 (signals) → would have fed stage 6 (when to act). **Code:** `tools/backtests/quality_dip_v2/` (`entries.py`, `stats.py`,
`stageA.py`, `verify_stageA.py`). **Per-event entries:** `entries_v2_stageA_india.csv`, `entries_v2_stageA_us.csv`.
**Raw output:** `_runs/v2_stageA.txt`. Research, not SEBI-registered advice.

## Result: **no timing rule found. v2 ends here, and Stage B is not run** (prereg section 4.3)

- **No rule qualifies.** Rule 4.1 needs a positive cohort-mean 12-month excess vs the index in **all 4 cells**. No rule E1 to E5
  manages that. The best two still fail:
  - **E2 (trend)** is positive in 2 of 4 cells.
  - **E5 (staged)** is positive in 1 of 4 cells.
  - Both beat E0 in 3 of 4 cells on the paired comparison, so they pass that half of the rule, but not the first.
- **India train (2019–21) is negative for every rule:** E0 −10.6 pts, E1 −7.4, E2 −8.8, E3 −13.3, E4 −2.6, E5 −6.8.
- **US test (2019–mid-25):** no rule beats E0's +0.3 pts. E4 ties it at +0.3 pts; E1, E2, E3 and E5 are negative.
- So the outcome **does not depend on any implementation choice** listed below. Condition 4.1 fails for every rule on the
  excess-return half alone, whatever "paired" means.

**Plain conclusion:** waiting doesn't rescue the intact quality dip. None of these improves the 12-month result against the index
in a way that holds in both markets and both periods:
- waiting for the next result;
- waiting for the trend to turn;
- waiting for a 15% bounce;
- buying in thirds.

The v1 finding stands: an intact dip is a **candidate for a deep dive**, not a mechanical buy at any of these times.

## 1. Selection (prereg section 4, applied mechanically)
| Rule | ex12 > 0 in all 4 cells | Paired > 0 cells | Qualifies | Average t (4 cells) |
|---|---|---|---|---|
| E1 | False | 1/4 | False | -0.79 |
| E2 | False | 3/4 | False | -0.27 |
| E3 | False | 1/4 | False | -2.01 |
| E4 | False | 1/4 | False | -0.74 |
| E5 | False | 3/4 | False | -0.19 |
E0 can't be chosen. **Chosen rule: none.**

## 2. All rules × 4 cells (12-month excess vs Nifty 500 / S&P 500 after 1% cost; cohorts by entry month; t across months)
Notes on the columns:
- **Paired vs E0** = cohort mean of (rule − E0) on the same events.
- **Hit** = share of entered events that beat the index.
- **Further DD** = median of the minimum close in the 12 months after entry ÷ entry − 1.
- Values are in percentage points.

| Rule | Cell | Events | Entered | Never | Cohort mean ex12 | t | 95% CI | Months | Median | Hit | Paired vs E0 (cohort) | Paired t | Paired (event mean) | 6-m cohort (t) | Median further DD | Median wait (days) |
| E0 | india_train | 105 | 105 | 0 (0%) | -10.6 | -2.08 | -19.1 to -0.1 | 22 | -18.7 | 28% | - | - | - | -8.6 (-3.04) | -39.8 | 0 |
| E0 | india_test | 208 | 208 | 0 (0%) | +4.8 | +0.59 | -8.2 to +22.3 | 39 | -15.1 | 32% | - | - | - | -1.2 (-0.39) | -21.8 | 0.0 |
| E0 | us_train | 66 | 66 | 0 (0%) | -3.0 | -0.57 | -13.2 to +7.3 | 33 | -15.6 | 38% | - | - | - | -4.2 (-1.33) | -19.7 | 0.0 |
| E0 | us_test | 244 | 244 | 0 (0%) | +0.3 | +0.08 | -6.4 to +7.1 | 55 | +2.7 | 54% | - | - | - | +1.3 (+0.55) | -21.1 | 0.0 |
| E1 | india_train | 105 | 55 | 50 (48%) | -7.4 | -1.09 | -19.5 to +5.8 | 13 | -23.3 | 24% | -0.6 | -0.16 | -1.1 | -9.0 (-2.03) | -50.5 | 38 |
| E1 | india_test | 208 | 133 | 75 (36%) | -1.6 | -0.28 | -12.1 to +9.8 | 27 | -11.5 | 33% | -2.8 | -0.96 | +0.8 | +2.0 (+0.56) | -19.7 | 32 |
| E1 | us_train | 66 | 43 | 23 (35%) | -8.3 | -1.43 | -19.0 to +3.2 | 27 | -16.0 | 35% | +1.4 | +0.64 | +0.1 | -5.6 (-1.54) | -21.0 | 14 |
| E1 | us_test | 244 | 179 | 65 (27%) | -1.8 | -0.36 | -11.3 to +7.7 | 46 | -1.0 | 49% | -2.4 | -0.96 | -1.4 | +0.4 (+0.14) | -19.7 | 30 |
| E2 | india_train | 105 | 104 | 1 (1%) | -8.8 | -1.60 | -19.1 to +1.9 | 26 | -12.0 | 38% | +2.9 | +0.59 | +9.2 | -5.1 (-1.18) | -36.2 | 49.0 |
| E2 | india_test | 208 | 207 | 1 (0%) | +5.7 | +0.80 | -6.3 to +20.6 | 39 | -10.8 | 38% | +0.4 | +0.10 | +3.8 | -2.9 (-1.08) | -22.5 | 47 |
| E2 | us_train | 66 | 65 | 1 (2%) | +0.6 | +0.11 | -9.9 to +11.9 | 36 | -12.9 | 42% | +4.2 | +0.88 | -0.6 | -4.0 (-1.23) | -21.5 | 49 |
| E2 | us_test | 244 | 244 | 0 (0%) | -1.6 | -0.39 | -9.3 to +6.3 | 63 | -2.5 | 47% | -2.0 | -0.85 | -4.4 | -1.3 (-0.43) | -18.0 | 44.0 |
| E3 | india_train | 105 | 55 | 50 (48%) | -13.3 | -2.24 | -24.2 to -1.3 | 18 | -20.6 | 24% | +1.9 | +0.43 | +0.3 | -14.8 (-3.38) | -46.2 | 58 |
| E3 | india_test | 208 | 133 | 75 (36%) | -6.4 | -1.58 | -14.0 to +1.4 | 29 | -8.5 | 35% | -4.6 | -1.78 | +1.4 | +0.4 (+0.12) | -19.5 | 47 |
| E3 | us_train | 66 | 43 | 23 (35%) | -12.8 | -2.81 | -21.6 to -3.7 | 28 | -19.8 | 35% | -0.3 | -0.09 | -3.5 | -6.5 (-2.01) | -23.3 | 40 |
| E3 | us_test | 244 | 179 | 65 (27%) | -6.3 | -1.41 | -14.9 to +2.3 | 48 | -5.6 | 44% | -2.9 | -0.96 | -3.4 | -3.6 (-1.31) | -22.0 | 39 |
| E4 | india_train | 105 | 105 | 0 (0%) | -2.6 | -0.35 | -16.9 to +12.1 | 24 | -10.6 | 43% | +2.6 | +0.58 | +7.6 | -4.2 (-0.85) | -32.4 | 24 |
| E4 | india_test | 208 | 207 | 1 (0%) | -4.7 | -1.06 | -13.2 to +3.5 | 39 | -14.5 | 32% | -1.7 | -1.03 | +0.2 | -4.7 (-1.54) | -20.5 | 30 |
| E4 | us_train | 66 | 66 | 0 (0%) | -8.0 | -1.59 | -17.9 to +1.6 | 29 | -11.6 | 42% | -3.8 | -1.66 | -1.7 | -6.9 (-2.23) | -20.8 | 37.0 |
| E4 | us_test | 244 | 244 | 0 (0%) | +0.3 | +0.06 | -8.9 to +9.9 | 55 | -0.9 | 48% | -1.4 | -0.70 | +0.4 | -0.5 (-0.19) | -19.5 | 23.0 |
| E5 | india_train | 105 | 105 | 0 (0%) | -6.8 | -1.19 | -16.5 to +4.9 | 22 | -13.0 | 40% | +3.8 | +1.55 | +7.8 | -9.1 (-3.15) | -32.2 | 0 |
| E5 | india_test | 208 | 208 | 0 (0%) | +5.5 | +0.76 | -6.0 to +21.3 | 39 | -10.9 | 34% | +0.7 | +0.44 | +3.2 | -0.0 (-0.01) | -20.9 | 0.0 |
| E5 | us_train | 66 | 66 | 0 (0%) | -1.2 | -0.23 | -10.6 to +8.9 | 33 | -10.5 | 38% | +1.8 | +0.65 | -0.4 | -3.2 (-1.08) | -19.9 | 0.0 |
| E5 | us_test | 244 | 244 | 0 (0%) | -0.4 | -0.11 | -6.7 to +6.1 | 54 | +0.2 | 50% | -2.0 | -1.54 | -2.9 | +0.8 (+0.36) | -17.9 | 0.0 |

Whole-period rows (each market, both cells together) are in `_runs/v2_stageA.txt`.
- **India (all):**
  - E0 −0.8 pts (t −0.14);
  - E2 −0.5 (t −0.09), paired +0.4;
  - E5 +1.0 (t +0.21), paired +1.8 (t +1.36);
  - E3 −9.0 (t −2.57).
- **US (all):**
  - E0 −1.0 (t −0.32);
  - E2 −0.6, paired +0.2;
  - E5 −0.7, paired −0.5;
  - E3 −8.6 (t −2.58).

## 3. What the numbers say
1. **E1, the next result:**
   - **The filter works on the business side:**
     - Waiting for the next quarter removes 40% of Indian and 28% of US intact dips, because the business is no longer intact.
     - This matches v1's persistence result.
   - **It doesn't help the price:**
     - The survivors bought after the result did no better than buying them at once. The paired difference vs E0 is −2.2 pts in
       India and −0.9 pts in the US over the whole period.
     - Excess vs the index is negative in all 4 cells.
   - **The market seems to price an intact print quickly.**
2. **E3, result + above the 50-day average, is the worst rule:**
   - −9.0 pts (India) and −8.6 pts (US) over the whole period, t ≈ −2.6 in both.
   - It is negative in all 4 cells; in 2 of them significantly so (CI excludes 0).
   - Requiring both confirmations means buying after the relief rally, close to a short-term high.
3. **E2, trend, is the closest miss:**
   - It beats E0 in 3 of 4 cells.
   - Its excess is still negative in India train (−8.8) and US test (−1.6).
   - India's per-event paired mean (+5.6 pts) is much bigger than the cohort mean (+0.4). The per-event gain is concentrated in
     clustered months: E0 bought before the March-2020 bottom and E2 waited. Averaging by month, as pre-registered, removes most of
     it.
4. **E4, bounce, has no effect.** Paired vs E0 is −3.8 to +2.6 pts across the 4 cells, with nothing significant.
5. **E5, staged, smooths things but adds nothing:**
   - India (all) +1.0 pts vs E0's −0.8, with paired +1.8 pts (t 1.36).
   - US (all) −0.7 pts, with paired −0.5 pts.
6. **Further drawdown is barely reduced by waiting.**

   | Rule | India median further drawdown (all) | US median further drawdown (all) |
   |---|---|---|
   | E0 | −26.6% | −20.7% |
   | E2 | −24.5% | −18.7% |
   | E5 | −23.5% | −18.4% |

   About half of all entries still fall another 20% or more under every rule: 46–52% in the US and 55–60% in India.
7. **The hit rate stays below or near a coin flip:**
   - India 24–43% across rules and cells.
   - US 35–54%.

## 4. Independent re-check
`verify_stageA.py` shares no code with `entries.py` or `stats.py`.
- **Cohort means:** it recomputed the cohort mean, t, event count and month count for all 24 rule × cell combinations from the
  entries CSVs. All match the table, e.g. India train E2 −0.0879 (t −1.60), US test E2 −0.0157 (t −0.39), US train E3 −0.1282
  (t −2.81).
- **Entry dates:** it re-derived E2 and E4 entry dates from the raw Yahoo files for every 25th entered event (25 per market).
  There were 0 mismatches.
- **E0 vs v1:** E0's 12-month excess equals v1's `ret12 − 1% − bench12` for all 313 India and 310 US intact events (0 mismatches).
- **Class at the event:** the class recomputed with the v1 functions was "intact" for every base event.
- **E1 spot-check:** HINDOILEXP, event 28-Jan-2019. The Mar-2019 result was filed 15-May-2019, the trigger was 16-May and the
  entry 17-May.

## 5. Deviations and implementation choices (no frozen threshold was changed)
1. **Base events:**
   - All v1 events at 30% with class Intact (cheap not required, per prereg section 2): India 313, US 310. The cell counts are
     India train 105 and test 208; US train 66 and test 244.
   - The events come unchanged from `events_{india,us}_v1.csv`.
2. **Reuse:** the v1 functions (`load_px`, `load_quarters`, `fundamentals`, `classify`, `known_L`, …) and s5's
   `months`/`one`/`two` are pulled out of the v1 scripts with `ast` and run unchanged. Nothing was re-implemented.
3. **"Becomes known" (E1, E3):**
   - The trigger day is the first trading day on which a newer quarter than the one known at the event has a filing date strictly
     before that day. This is v1's "known" rule. Entry is at the next day's close.
   - India filing times are NSE broadcast timestamps, which can fall after the close. The strict rule avoids look-ahead at the
     cost of about a day.
4. **"Next result" (E1):**
   - Only the first newer result counts. If it is not Intact (or the class can't be computed), there is no trade, and the rule
     never waits for a later result.
   - No new result within 252 trading days also means no trade (US: 2 events).
5. **E3:**
   - Once E1's condition is met it stays met. A later non-intact result inside the window doesn't cancel it.
   - The above-SMA50 check starts on E1's trigger day.
6. **SMA:** the mean of the 100 (or 50) split-adjusted closes ending on, and including, the day.
7. **E4:** the lowest close is taken over [event day, current day], inclusive.
8. **E5:**
   - Leg 2 triggers at event + 63 trading days (entry at +64).
   - Leg 3 triggers on E2's trigger day, or at +252 if E2 never fires (entry the next day).
   - Each leg pays the 1% cost. Return, excess and drawdown are the mean of the three legs.
   - The cohort month is the first leg's entry month. The reported wait is 0.
9. **Maturity (new in v2, because late rules can enter after mid-2025):**
   - An outcome counts only if both the stock's and the index's data cover entry + 365 days (182 for 6 months), and the stock's
     last close is within 15 days of the window end.
   - Price data ends 18-Nov-2026 (India) and 11-Dec-2026 (US).
   - Excluded as not mature: India E4 2; US E2 1, E4 2, E5 1. E0 has none.
10. **Paired difference used for selection:**
    - Per event, rule − E0, on events where both have a mature 12-month outcome, averaged by the rule's entry month.
    - Per-event means and a Welch two-group difference (rule vs E0 cohorts) are also in `stageA.json` and `_runs`. Example,
      whole period: India E5 +1.8 pts (t 0.24), US E2 +0.3 pts (t 0.07).
    - The selection doesn't hinge on this choice (see the verdict).
11. **Carried over from v1:**
    - The 1% cost is on the stock leg only; the benchmark isn't charged.
    - Returns are price-only, over 182/365 calendar days.
    - Cells are split by **event** date.
    - The bootstrap uses 5,000 draws, seed 20261212.

## 6. Caveats
- **Stage A is in-sample:** these companies and periods were seen in v1. A rule passing here would still have needed Stage B; a rule
  failing here is a clean "no".
- **Survivorship (current lists; many delisted firms missing) and price-only returns** apply as in v1. They affect all rules
  roughly equally, so the comparison with E0 is the cleaner read.
- **Thin cells:**
  - India train has 105 events in 22 entry months and is dominated by the COVID crash.
  - US train has 66 events (2014–18 in practice).

## 7. What this means for the goal
1. **v2 is closed with "no timing rule found".** Stage B, the fresh-company fetch, was not run, as the prereg requires.
2. **Keep the intact dip as a stage-4 candidate generator.** The edge, if any, has to come from what this test can't see:
   - forward estimates;
   - the reason for the fall;
   - management credibility, from the promise ledger.
3. **Things to avoid as mechanical rules:**
   - Buying right after the "good result + price above the 50-day average" confirmation (E3) was the worst choice in both
     markets.
   - Waiting for the next result removes broken businesses, but it doesn't add return.
4. **Stage C** (live scoring of mid-2025+ dips) has no chosen rule to score. If wanted, E0 and E2 could be logged for the record as
   descriptive data, not as a test.
