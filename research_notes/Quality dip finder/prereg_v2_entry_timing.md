# Quality dip finder: pre-registration v2, entry timing (India + US)

**Written:** 12-Dec-2026, before any v2 number was computed · **Author:** Claude (cloud) · **Status:** FROZEN at commit
**Stage:** 3 (signals) → feeds stage 6 (when to act). Research, not SEBI-registered advice.

## 0. Why v2
v1 (`results_india_v1.md`, `results_us_v1.md`) found:
- Buying an "intact" quality dip at once has no edge (India: momentum penalty; US: market-like).
- The business label persists: the next quarter was still intact 64% (India) / 76% (US) of the time.

So the question is no longer *which* dips but **when** to buy one. v1 is not re-tuned; v2 is a new hypothesis.

## 1. Honest design: explore, then confirm on untouched companies
The v1 samples have been seen, so any rule chosen on them is in-sample. v2 therefore has two stages:
- **Stage A, exploration (allowed to look):**
  - Data: the v1 samples (India 600, US 600) and v1 periods.
  - Evaluate the fixed menu below and choose **one** rule by the mechanical selection rule in section 4.
  - The choice, with all Stage A numbers, is committed **before** any Stage B data is fetched.
- **Stage B, confirmation (decides the verdict):**
  - Fresh companies never used in v1: continue the same seeded walks (seed 20261212) past the v1 stopping point.
    - India: every remaining symbol in the v1 universe list.
    - US: the next 600 usable.
  - Same periods, same v1 filters, and only the chosen rule.
- **Stage C, live (later):** India and US dips from mid-2025 onward are scored as their 12 months mature. This is the only true
  out-of-time test.

Limitation stated now: Stage B shares calendar periods with Stage A. It tests whether the rule generalises across companies, not
across time. Stage C covers time.

## 2. Base events
v1 events at the 30% threshold with class **Intact** (the cheap flag is reported but not required; it barely filtered in the US and
did not help in India). All other v1 rules apply unchanged: universe, quality gate, cooldown, market-cap band, point-in-time
results, and 1% cost.

## 3. Entry-rule menu (fixed now; no rule may be added after seeing numbers)
All rules wait at most 252 trading days after the event day. If an entry is not triggered within that window, there is no trade
(count reported). Each entry is at the close of the trigger day + 1.

| Code | Rule |
|---|---|
| E0 | Immediate (v1 baseline): entry the day after the event. |
| E1 | **Next result:** entry the day after the next quarterly result becomes known (point-in-time), only if the company is still Intact on it. |
| E2 | **Trend:** first close above the 100-day simple moving average. |
| E3 | **Result + trend:** first day on which E1's condition has been met **and** the close is above the 50-day SMA. |
| E4 | **Bounce:** first close ≥ 15% above the lowest close since the event. |
| E5 | **Staged:** thirds at E0, at event + 63 trading days, and at E2 (or day 252 if E2 never fires); return = average of the three legs. |

**Outcome:** 12-month return from each rule's own entry minus the benchmark over the same dates (Nifty 500 / S&P 500), after 1% cost.
- Cohorts are formed by entry month; inference uses Welch t across months plus a bootstrap 95% CI, as in v1.
- Also reported:
  - a paired comparison with E0 on the same events;
  - the 6-month result;
  - the median;
  - the hit rate;
  - the further drawdown after entry;
  - the share of events never entered.

## 4. Stage A selection rule (mechanical)
There are 4 cells: India train, India test, US train, US test (v1 period splits).
1. A rule qualifies if its cohort-mean 12-month excess vs the index is **> 0 in all 4 cells** **and** its paired difference vs E0
   is > 0 in at least 3 of 4 cells. E0 itself cannot be chosen.
2. Among qualifying rules, pick the highest **average t-stat across the 4 cells** (excess vs index).
3. If no rule qualifies, v2 ends: "no timing rule found". This is written up, and Stage B is not run.

## 5. Stage B verdict (per market, on fresh companies, whole period)
- **Works:** cohort-mean 12-month excess vs the index > 0 with t ≥ 2 (or bootstrap CI excluding 0) **and** paired difference vs E0 > 0.
- **Weak:** both > 0 but not significant.
- **Fails:** excess ≤ 0 or paired difference vs E0 ≤ 0.
- **Insufficient:** fewer than 40 entered events.

Mainstream use (in the weekly live scan) needs **Works in at least one market and not Fails in the other**. Otherwise the rule is
kept only as a side idea in the checklist.

## 6. What this still can't see
Forward P/E, estimate revisions, guidance and news (not freely available historically) stay in the stage-4 manual checklist,
together with Capital Growth's "why did it fall" judgement and the promise ledger.
