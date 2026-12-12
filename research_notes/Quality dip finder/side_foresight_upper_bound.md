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
