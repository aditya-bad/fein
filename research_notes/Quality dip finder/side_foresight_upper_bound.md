# Quality dip finder: SIDE check, "foresight upper bound" (HINDSIGHT, NOT A TRADABLE STRATEGY)

**Date:** 12-Dec-2026 · **Author:** Claude (cloud subagent) · **Stage:** 3 (signals), side check feeding the stage-4 "dip-ready bench"
design. **Code:** `tools/backtests/quality_dip_v2/foresight.py` (+ `verify_foresight.py`). Research, not SEBI-registered advice.

> **This is a hindsight test.** Every group below is formed with earnings that were reported **after** the entry date. Nobody could
> have traded these groups. The point is to measure an **upper bound**: if even perfect knowledge of the next four reported quarters
> does not separate winning dips from losing ones, then judging "the business is unchanged" from reported numbers cannot add much.
> If it does separate them, the gap tells us roughly what that foresight is worth.

## 0. Definitions (written and committed BEFORE any outcome was computed; not changed afterwards)
**Base sample.** v1 Intact events at the 30% threshold (`events_india_v1.csv`, `events_us_v1.csv`, `class == intact`; Cheap or not).
Entry = E0 = the v1 entry (close of the day after the event). Outcome = v1's 12-month excess: `ex12 = ret12 − 1% − bench12`
(Nifty 500 `^CRSLDX` / S&P 500 `^GSPC`, price-only), taken unchanged from the v1 event files.

**Quarters.** L = the latest quarter known at the event (v1 `known_L`: filing strictly before the event date). EPS = v1 `eps_a`
(split-adjusted to today's share basis, v1 sanity rules), loaded with the v1 `load_quarters` functions (pulled out with `ast`, as
`entries.py` does). TTM_0 = EPS(L−3..L). TTM_fwd = EPS(L+1..L+4), i.e. the TTM ending at the 4th quarter after L. All four forward
quarters must exist in the cached data (consecutive quarter keys) with non-missing EPS, otherwise the event is **excluded** from
measures A and B (count reported). Filing dates of the forward quarters are ignored on purpose (hindsight).

- **Measure A (earnings path).** `g_fwd = (TTM_fwd − TTM_0) / |TTM_0|`.
  Groups: **held** if g_fwd ≥ +10%; **broke** if g_fwd ≤ −10%; **flat** otherwise.
- **Measure B (growth pace).** `pace = g_fwd − ttm_eps_yoy_at_event` (v1 `ttm_eps_yoy`, recomputed with the same functions and
  checked against the event file). **pace kept** if pace ≥ −10 pts; **slowed** otherwise.
- **Measure C (revenue path).** `g_rev = sum rev(L+1..L+4) / sum rev(L−3..L) − 1`, same four forward quarters, all needed, base > 0.
  **rev ≥ +5%** vs **rev < +5%**. Excluded separately if its quarters are missing.

**Cells.** Per market and per v1 period split: India train = events 2019–2021, test = 2022-01-01 to 2025-06-30; US train =
2012–2018, test = 2019-01-01 to 2025-06-30. Plus each market's whole period.

**Statistics per group** (v1 `s5_analyze.py` functions `one` / `two`, reused via `stats.py`): n; cohort mean of ex12 (mean of
**event-month** means); t across months; per-event median; hit rate (share with ex12 > 0); share of the cell's Intact events in the
group (of those with the measure computable). **Differences:** held − broke (A), kept − slowed (B), rev ≥ 5% − rev < 5% (C) =
difference of cohort means, Welch t across months, bootstrap 95% CI (5,000 draws, seed 20261212, months resampled per group).

**Reading rule (fixed in advance).** "Foresight separates" in a market if held − broke is positive in both of its periods and its
whole-period CI excludes 0. "Doesn't separate" if the whole-period difference's CI includes 0 or the sign flips between periods.

---
*Everything below was computed after the definitions above were committed (d146a73). Raw output: `_runs/side_foresight.txt`.
Event-level groups: `side_foresight_events.csv` (623 Intact events: India 313, US 310).*

## 1. Result: **with perfect foresight of reported earnings, the dips DO separate, in both markets**
By the reading rule fixed above, foresight **separates** in India and in the US: held − broke is positive in all four
market × period cells, and the whole-period CI excludes 0 in both markets.

But foresight mostly tells you **which dips to avoid**, not which ones win big:
- About **45% of "Intact" dips had earnings that broke** (TTM EPS down 10% or more a year later). Only about **35% held**.
- The held group's **median** event still trailed the index in India (−7 pts, 45% hit rate). In the US it beat it by about 5 pts.
- The held group's India cohort mean (+24 pts) leans on a few big winners: the mean is far above the median.

**This is an upper bound, not a strategy.** No investor knows the next four quarters at the entry date. Also, those four results
are reported **inside** the 12-month holding window, so part of the gap is just the price reacting to the earnings we sorted on.

## 2. Measure A: earnings path over the next 4 quarters (12-m excess vs index after 1% cost, pts)
Cohort mean = mean of event-month means. t is across months. Share = share of the cell's Intact events with the measure computable.

| Cell | Group | n | Share | Cohort mean | t | Median | Hit |
|---|---|---|---|---|---|---|---|
| India train 2019–21 | held | 25 | 26% | +9.6 | +0.86 | −3.7 | 44% |
| | flat | 22 | 23% | −17.8 | −3.74 | −19.5 | 18% |
| | broke | 48 | 51% | −16.0 | −2.35 | −22.8 | 23% |
| India test 2022–mid-25 | held | 70 | 40% | +32.3 | +2.24 | −7.0 | 46% |
| | flat | 30 | 17% | −6.5 | −1.40 | −15.1 | 27% |
| | broke | 76 | 43% | −18.5 | −3.81 | −21.7 | 17% |
| **India all** | held | 95 | 35% | +24.1 | +2.38 | −6.9 | 45% |
| | flat | 52 | 19% | −10.1 | −2.80 | −19.0 | 23% |
| | broke | 124 | 46% | −17.6 | −4.48 | −22.1 | 19% |
| US train 2012–18 | held | 19 | 29% | +5.5 | +0.64 | −8.1 | 47% |
| | flat | 16 | 24% | −4.3 | −0.52 | −13.7 | 38% |
| | broke | 31 | 47% | −8.0 | −1.06 | −21.4 | 32% |
| US test 2019–mid-25 | held | 94 | 39% | +11.7 | +1.82 | +6.4 | 60% |
| | flat | 43 | 18% | +9.6 | +1.37 | +8.5 | 70% |
| | broke | 107 | 44% | −10.9 | −3.24 | −9.2 | 42% |
| **US all** | held | 113 | 36% | +10.5 | +1.93 | +5.2 | 58% |
| | flat | 59 | 19% | +4.5 | +0.82 | +6.0 | 61% |
| | broke | 138 | 45% | −10.0 | −3.02 | −10.6 | 40% |

**Held − broke** (difference of cohort means; Welch t across months; bootstrap 95% CI):

| Cell | Held − broke | t | 95% CI | Event-mean diff | Median diff |
|---|---|---|---|---|---|
| India train | +25.7 | +1.96 | +1.2 to +50.6 | +18.8 | +19.0 |
| India test | +50.9 | +3.34 | +24.3 to +81.6 | +27.6 | +14.7 |
| **India all** | **+41.7** | **+3.84** | **+22.6 to +64.3** | +24.7 | +15.2 |
| US train | +13.5 | +1.18 | −8.5 to +34.7 | +20.3 | +13.4 |
| US test | +22.6 | +3.12 | +9.0 to +37.3 | +22.6 | +15.6 |
| **US all** | **+20.5** | **+3.23** | **+8.2 to +32.7** | +22.5 | +15.8 |

**For reference, all Intact events (no foresight):**

| Cell | Intact events | Cohort mean | t |
|---|---|---|---|
| India train | 105 | −10.4 | −2.04 |
| India test | 208 | +5.8 | +0.69 |
| India all | 313 | −0.1 | −0.02 |
| US train | 66 | −3.9 | −0.73 |
| US test | 244 | +2.9 | +0.76 |
| US all | 310 | +0.4 | +0.13 |

These match v1/v2 E0, with small differences: v1 used Intact+Cheap only, and v2 grouped cohorts by entry month.

**Excluded (no 4 forward quarters with EPS in the cache):**
- India: 42 of 313. 19 were 2022 events (gaps in NSE quarterly filings) and 9 were 2025 events (forward quarters not yet in the
  cache).
- US: 0.

## 3. Measures B and C (headline)
**Measure B (growth pace kept, g_fwd ≥ trailing EPS YoY − 10 pts).** Only about **20% of Intact dips kept their growth pace**:
India 22%, US 20%.

| Cell | Kept − slowed | t | 95% CI |
|---|---|---|---|
| India train | +26.4 | +1.89 | +1.3 to +53.2 |
| India test | +6.8 | +0.51 | −19.8 to +33.0 |
| India all | +14.1 | +1.43 | −5.5 to +32.1 |
| US train | +18.5 | +1.08 | −15.4 to +46.8 |
| US test | +22.5 | +2.42 | +4.5 to +41.1 |
| US all | +22.3 | +2.77 | +6.6 to +38.0 |

Kept-pace dips did well: India all +10.5 pts, US all +17.0 pts (median +14.5, 65% hit). B adds little over A, because most
"slowed" events are the A-broke ones. India test is weak on B: many "slowed" names there still grew, just more slowly than their
very high trailing growth.

**Measure C (forward TTM revenue ≥ +5%).** Revenue held up for 48% of India dips and 58% of US dips.

| Cell | Rev ≥ 5% minus < 5% | t | 95% CI |
|---|---|---|---|
| India train | +23.0 | +2.02 | +2.4 to +45.0 |
| India test | +21.5 | +1.72 | −5.5 to +43.1 |
| India all | +22.4 | +2.49 | +3.5 to +38.3 |
| US train | +20.0 | +1.99 | +0.4 to +38.2 |
| US test | +9.4 | +1.38 | −3.9 to +22.7 |
| US all | +12.7 | +2.25 | +1.7 to +23.7 |

Same sign everywhere, smaller than the EPS split. Revenue foresight is worth less than earnings foresight.

## 4. Exploratory (not in the frozen definitions): does the *next* quarter hint at the 4-quarter path?
Cross-tab of v1 `next_q_intact` (known a few months after the event) against group A:

| | Share held, if next quarter intact | Share held, if next quarter not intact | Share broke, if next quarter intact | Share broke, if next quarter not intact |
|---|---|---|---|---|
| India | 44% (76/172) | 19% (19/99) | 35% (61/172) | 64% (63/99) |
| US | 45% (99/218) | 16% (12/76) | 35% (76/218) | 68% (52/76) |

So one quarter is a real but loose clue: a third of dips whose next quarter looked fine still ended up "broke". This fits the
earlier hindsight check (next-quarter health didn't separate returns): the value sits in the **full-year path**, which one more
reported quarter only partly reveals.

## 5. Re-verification
`tools/backtests/quality_dip_v2/verify_foresight.py` shares no code with `foresight.py`, `stats.py` or `s5`. It:
- re-derives every A and C label from the raw TTM columns;
- re-derives ex12 from the v1 event files;
- recomputes n, shares, cohort means and held − broke with its own Welch t.

All six cells match to the decimal. Example: India all held − broke +0.417 (t +3.84); US all +0.205 (t +3.23).
Also: `ttm_eps_yoy` recomputed with the v1 functions matched the v1 event files for all 623 events (0 mismatches).

## 6. Caveats (read before using any number)
- **Hindsight.** The groups use results reported up to about 15 months after entry. Not tradable. An upper bound.
- **Reported earnings only.** No guidance and no consensus estimates; Capital Growth's rule uses guidance. Reported EPS includes
  one-offs, e.g. ASTERDM's divestment gain and ALGN's tax benefit; the groups are coarse buckets so a few such cases don't move
  them much.
- **Mechanical overlap.** The forward results land inside the 12-month window, so the price reaction to them is partly what we
  measure. A judge who knew the path *only at the event* would capture less than this gap.
- **Survivorship.** Today's listings only (India NSE list; US firms with a current ticker). Delisted failures are missing from
  "broke". That likely makes "broke" look *less* bad, so the true gap could be bigger.
- **Price-only returns** for stock and index (dividends ignored on both sides). Standalone results for India (v1 deviation 2).
- **Thin cells:** US train (66 events, 19 held) and India train (25 held) have wide CIs. India test held's mean is skewed by a few
  big winners (median −7 pts).
- **India exclusions** (42, mostly 2022 data gaps and 2025 not-yet-reported quarters) could bias India test slightly.

## 7. What it means for the dip-ready bench
Perfect knowledge of the next year's reported earnings is worth a lot:
- about **+20 pts (US) to +40 pts (India)** of 12-month excess between "held" and "broke" dips;
- about **+15 pts on the median** in both markets.

Most of that value is in **avoiding the ~45% of "Intact" dips whose earnings break**. A trailing screen can't see them: they looked
just as intact as the winners on the day of the fall.

So the bench's job is a **forward-earnings call**, not a "business unchanged on the last report" check:
- a written 4-quarter EPS path for each name;
- a dated "held / flat / broke" probability when it falls 20% or more (the prospective judgement log);
- scoring against this hindsight bar.

The bar is high, and only reachable with real foresight. Even perfect foresight left the median "held" Indian dip behind the
Nifty 500. So the plan should still be staged buying and small sizes, never "intact means buy".

*Signed: Claude (cloud subagent).*
