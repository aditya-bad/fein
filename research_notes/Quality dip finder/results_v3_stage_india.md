# Quality dip v3, India exploration stage: traits chosen (frozen BEFORE any US outcome is looked at)

**Date:** 12-Dec-2026 · **Pre-registration:** `prereg_v3_predictable_earnings.md` (frozen at 101446e) · **Author:** Claude (cloud subagent)
**Stage:** 3 (signals), choosing the stage-4 "dip-ready bench". **Code:** `tools/backtests/quality_dip_v2/v3_traits.py` (`india` mode).
**Raw output:** `_runs/v3/v3_india.txt`, `_runs/v3/v3_selection.json`, event-level traits `_runs/v3/v3_traits_india.csv`.
Research, not SEBI-registered advice.

> This file is committed and pushed **before** the US confirmation is run. The US step reads the chosen traits from
> `_runs/v3/v3_selection.json` and nothing else from India.

## Sample
- v1 India Intact events (30% threshold) with a measure-A label: **271** (of 313; 42 had no four forward quarters, as in the side
  check). Held = **95** (35%); flat or broke = 176.
- Every event's latest known quarter matched the side check's `L_qe` (0 mismatches). P/E-relative is missing for 7 events (no 5-year
  P/E history); every other trait is present for all 271.

## Implementation choices (written into the code's docstring before the run; the prereg did not specify them)
- **T1 earnings stability:** share of the last 12 quarters where TTM EPS beat TTM EPS four quarters earlier (needs ≥ 8 computable).
- **T2 EPS volatility:** sample sd / |mean| of the last 12 quarterly EPS (needs ≥ 8 quarters).
- **T3 revenue consistency:** of the last 8 quarters, how many had revenue above the same quarter a year earlier (all 8 needed).
- **T4 margin stability:** sample sd of quarterly net margin over the last 12 quarters (needs ≥ 8).
- **T5–T9** come straight from the v1 event file: ln(market cap), drawdown, market-wide flag, P/E ÷ own 5-year median P/E, TTM EPS
  YoY.
- **Terciles** by average rank, so tied values share a tercile (T3 is an integer, so its terciles are uneven: 79 / 67 / 125).
  The market-wide flag is binary, so "bottom" = not market-wide and "top" = market-wide.
- **Logistic:** all 9 traits z-scored, complete cases (n = 264), own IRLS fit, Wald z. A mean-imputed fit (n = 271) is shown only as
  a sensitivity check and is not used for selection.
- **At most 3:** if more than 3 traits passed, the 3 with the largest |z| would be kept (not needed: only one passed).

## India held rate by tercile (held = TTM EPS up ≥ 10% over the next 4 quarters)
| Trait | Bottom tercile (range) | Middle | Top tercile (range) | Top − bottom | Logistic z | Passes? |
|---|---|---|---|---|---|---|
| T1 earnings stability | 27/77 = 35% (0.25–0.64) | 41/102 = 40% | 27/92 = 29% (0.89–1.0) | −5.7 | −1.35 | no |
| T2 EPS volatility (CV) | 31/90 = 34% | 33/91 = 36% | 31/90 = 34% | +0.0 | −0.67 | no |
| T3 revenue consistency | 31/79 = 39% (2–6 of 8) | 27/67 = 40% | 37/125 = 30% (8 of 8) | −9.6 | −0.64 | no |
| T4 margin sd | 35/90 = 39% | 27/91 = 30% | 33/90 = 37% | −2.2 | −0.46 | no |
| T5 ln market cap | 30/90 = 33% | 33/91 = 36% | 32/90 = 36% | +2.2 | −0.23 | no |
| T6 drawdown (top = shallowest) | 24/90 = 27% (−65% to −34%) | 33/91 = 36% | 38/90 = 42% (−31% to −30%) | +15.6 | +1.94 | no (z < 2) |
| T7 market-wide | 45/150 = 30% (no) | — | 50/121 = 41% (yes) | +11.3 | +1.76 | no (z < 2) |
| **T8 P/E ÷ own 5-y median** | **17/88 = 19% (0.02–0.73)** | **30/88 = 34%** | **43/88 = 49% (1.02–5.34)** | **+29.5** | **+2.76** | **YES** |
| T9 TTM EPS YoY | 35/91 = 38% | 32/90 = 36% | 28/90 = 31% | −7.4 | −0.86 | no |

Logistic intercept −0.90. Mean-imputed sensitivity z: drawdown +2.05, market-wide +1.94, P/E-relative +2.75, others |z| < 1.2.
Drawdown would just pass under that fit; under the pre-fixed complete-case fit it misses (z +1.94), so it is **not** chosen.

## Chosen trait and score (FROZEN for the US step)
- **Chosen: T8 only, P/E at entry ÷ the stock's own 5-year median P/E (v1 "cheap" ratio), sign +** (higher = more likely held).
- **Score** = average oriented tercile over the chosen traits = the P/E-relative tercile itself (1, 2 or 3), with terciles formed
  on the US events' own distribution. **US test:** top score tercile vs bottom score tercile.

### Plain reading (exploratory, India in-sample)
- The "predictable earnings" traits proper (T1–T4: stable EPS, low EPS volatility, steady revenue growth, stable margins) did
  **not** predict which Indian dips' earnings held. If anything, the most consistent growers held slightly *less* often.
- What did predict it is the **opposite of "cheap"**: dips that still traded **above** their own 5-year median P/E held 49% of
  the time; dips that looked cheapest against their history held only 19%. A low P/E vs history often meant the market was
  already pricing an earnings fall that then came.
- But in India the price did not reward the expensive group: top-tercile 12-month excess −4.4 pts vs bottom −6.8 pts (difference
  +2.4, t +0.21; descriptive, in-sample). Earnings holding and the stock beating the index were not the same thing here.
- One trait out of nine, picked in the same data that measured it: z +2.76 is p ≈ 0.006 alone, but only borderline (≈ 0.05)
  after allowing for nine tries. The US step is what decides.

*Signed: Claude (cloud subagent).*
