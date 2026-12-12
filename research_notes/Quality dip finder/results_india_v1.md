# Quality dip finder: India backtest v1 results

**Date:** 12-Dec-2026 · **Pre-registration:** `prereg_v1.md` (frozen before any outcome was seen) · **Author:** Claude (cloud)
**Stage:** 3 (signals). **Code:** `tools/backtests/quality_dip_india/s1–s5`. **Events:** `events_india_v1.csv` (30% threshold).
Research, not SEBI-registered advice.

## Verdict: **Weak by the letter of the rule, no usable edge in practice**

- The **test period (2022 to mid-2025)** shows the right sign: Intact + Cheap beat Falling by +5.3 pts at 12 months, and beat the
  Nifty 500 by +4.2 pts (monthly cohorts). Neither is significant (t = 0.70 and 0.74). The pre-registered rule calls that **Weak**.
- It does not hold up:
  - In the **train period (2019–21)** the sign is the opposite (−26 pts vs Falling, −10 pts vs the index).
  - At the **25% and 40% thresholds** H1 turns negative in test, so the rule would give **Fails** there.
  - The **typical event loses money**: the median Intact + Cheap event trailed the index by 11 pts in test and 19 pts in train. Only
    38% (test) and 27% (train) beat the index.
  - **Similar-size stocks did better.** Against the size-matched control, the dips trailed by 9 pts in test and by 19 pts in train
    (t = −3.7). This is the Indian momentum effect named as the main risk in the plan: stocks 30% off their high keep lagging.

**Plain conclusion:** "a quality company, 30% off its high, cheap against its own history" is **not by itself** an Indian buy
signal. The good outcomes are a few big winners that pull the average up, not something the filter finds reliably.

## 1. Funnel (30% threshold)
| Step | Count |
|---|---|
| Random sample of NSE companies (seed 20261212) walked | 818 |
| Usable (results + prices + market cap in band) | 600 |
| Raw triggers (≥ 30% below the 252-day high, 126-day cooldown) | 3,971 |
| Dropped: market cap outside ₹1,000–2,00,000 cr at the event | 1,615 |
| Dropped: not enough results history (NSE data starts in 2015) | 813 |
| Dropped: failed the quality gate | 920 |
| Dropped: no result in the last 200 days | 14 |
| **Events** | **609** (313 intact, 260 falling, 36 middle) |
| Intact + Cheap | 203 (train 92, test 111) |

The test period has 111 Intact + Cheap events, above the 40 needed for a verdict.

## 2. Main results: 12-month excess return after 1% cost (cohort mean, t across months)
| | Train 2019–21 | Test 2022–mid-25 |
|---|---|---|
| **H1** Intact+Cheap minus Falling | −26.3 pts (t −1.81) | **+5.3 pts (t +0.70)**, CI −9.5 to +19.9 |
| **H2** Intact+Cheap vs Nifty 500 | −9.9 pts (t −1.64) | **+4.2 pts (t +0.74)**, CI −6.0 to +15.9 |
| H2 median event | −19.2 pts | −10.8 pts |
| H2 vs size-matched control | −19.4 pts (t −3.69) | −9.2 pts (t −1.57) |
| **H3** market-wide minus idiosyncratic | +35.9 pts (t +2.05) | −10.3 pts (t −1.32) |
| Falling class vs Nifty 500 | +16.4 pts | −1.1 pts |

I re-computed these from the event file with a separate script: train IC −0.085 mean / −0.099 cohort, Falling cohort +0.164; test IC
+0.009 mean / +0.042 cohort, Falling cohort −0.011. All match the analysis output.

**6-month horizon:** test H1 +1.8 pts (t 0.36), H2 +1.3 pts (t 0.40). Train H1 −13.6 pts (t −2.35). Same picture.

**H3 is a COVID artefact.** 24 of the 38 market-wide train events fell in March 2020, so the train result is one crash and its
rebound. In test it reverses.

## 3. Robustness (thresholds, reported but not used for the verdict)
| Threshold | Test IC events | Test H1 | Test H2 | Test vs control | Rule would say |
|---|---|---|---|---|---|
| 25% | 144 | −1.3 pts (t −0.21) | +0.8 pts (t 0.16) | −12.5 pts (t −2.24) | Fails |
| **30% (primary)** | 111 | +5.3 pts (t 0.70) | +4.2 pts (t 0.74) | −9.2 pts (t −1.57) | Weak |
| 40% | 61 | −11.7 pts (t −0.73) | −5.6 pts (t −0.82) | −20.8 pts (t −3.18) | Fails |

A real edge should not flip sign with a 5-point change of threshold. This one does.

## 4. Risk and persistence
- **Further fall after entry (median max drawdown, Intact + Cheap):** −42% in train (bought before the March 2020 bottom), −17% in
  test. 78% (train) and 42% (test) of entries fell more than another 20%.
- **Does "intact" persist?** The next quarter was still intact for 64% of test Intact+Cheap events vs 14% of Falling ones. The
  **business** label persists, but the **price** didn't reward it within 12 months.

## 5. Deviations from the pre-registration (none changes a threshold or a hypothesis)
1. **No pledge gate.** Only a current snapshot of pledges exists, not history.
2. **Standalone results only** (consolidated isn't consistently available back to 2015).
3. "Usable" = results + prices + market cap touching ₹1,000–2,00,000 cr at some point in 2019–mid-2025.
4. Companies whose current shares × past price never reached ₹700 cr were skipped without calling NSE.
5. Old cached PEAD result files flagged "out_of_range" (unit errors, e.g. RCF) were re-fetched.
6. **Unit fixes:**
   - share counts 30x or more off today's (split-adjusted) were rescaled by a power of 10 (139 cases);
   - single-quarter revenue/profit about 300x off its neighbours was rescaled (6 cases);
   - the latest share count is used unless it is more than 3x off the median of the last 3;
   - non-positive share counts were treated as missing (found during the run: one bad filing crashed s4).
7. **EPS:** split-adjusted by later splits. Profit ÷ shares was used where reported EPS was more than 3x off (524) or missing
   (327). EPS YoY is measured against |prior TTM EPS|.
8. The cooldown counts raw triggers. The latest quarter must have ended within 200 days of the event.
9. Negative-EPS days are excluded from the 5-year median P/E, and at least 3 years of P/E history are needed.
10. Returns run over 182/365 calendar days. The 1% cost is on the stock leg only. The benchmark is the Nifty 500 (^CRSLDX).
11. Inference uses Welch t across monthly cohorts, plus a paired-month version.

## 6. Caveats
- **Survivorship:** the sample is today's NSE list, so companies that delisted are missing. That makes dips look *better* than they
  were, so the true result is probably worse.
- **Trailing P/E stands in for forward P/E** (no free history of estimates). Capital Growth's actual edge, if real, is in forward
  estimates, guidance and judging the reason for the fall. This test can't see any of that.
- Two short periods with very different regimes (COVID crash then rebound; 2022–25 small/mid-cap boom).
- I spot-checked the parsed financials for ITC, TATACHEM, STLTECH, RATNAMANI and MANGLMCEM; they looked sane. Other parsing errors
  may remain.

## 7. What this means for the goal ("find quality stocks that crashed for no business reason, near the bottom")
1. A **fixed drawdown plus trailing cheapness doesn't find the bottom** in India. Momentum dominates for 6–12 months.
2. The bit we *can* measure that persists is the **business** label (intact stays intact 64% of the time). So the next question
   becomes *when* to buy an intact dip, not *which* dips. That is a **new hypothesis (v2), not a re-tune of v1**:
   - Candidate entry triggers to pre-register: buy after the next intact quarter is reported; buy after price recovers above its
     50/100-day average; or a staged buy (his pattern).
   - These must go into a new frozen prereg with a fresh hold-out (e.g., the US data, or India events after mid-2025 as they mature).
3. The US half of v1 runs next under the same frozen rules, so we see if the US (weaker short-term momentum, longer history) differs.
