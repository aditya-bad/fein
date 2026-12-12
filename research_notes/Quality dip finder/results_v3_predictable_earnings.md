# Quality dip v3 results: which dips' earnings hold up? (India exploration + US confirmation)

**Date:** 12-Dec-2026 · **Pre-registration:** `prereg_v3_predictable_earnings.md` (frozen at 101446e) · **Author:** Claude (cloud subagent)
**Stage:** 3 (signals) → picks the stage-4 "dip-ready bench". **Code:** `tools/backtests/quality_dip_v2/v3_traits.py`
(+ independent check `verify_v3.py`). **India stage** (chosen traits, committed and pushed before the US run): `results_v3_stage_india.md`,
commit ffb6aef. **Raw output:** `_runs/v3/` (`v3_india.txt`, `v3_us.txt`, `verify_v3.txt`, JSON, event-level trait CSVs).
Research, not SEBI-registered advice.

## Verdict: **Confirmed by the letter of the rule, but only for earnings, not for returns**

- **Earnings:** in the US, dips trading **above** their usual P/E (top tercile of P/E ÷ own 5-year median) had earnings that held
  **46%** of the time, against **30%** for the cheapest-looking tercile. Gap **+16.5 pts, z +2.36**. That clears the ≥ 10 pts,
  z ≥ 2 bar.
- **Returns:** the 12-month excess gap is **+0.3 pts** (Welch t +0.03, 95% CI −15.6 to +15.8). It is positive, so the rule's
  "positive excess gap" condition is met, but only just: in practice it is **zero**. The median event of the "likely to hold" group
  did *worse* (−6.4 vs +2.3 pts).
- So the trait finds **dips whose earnings are more likely to hold**, in both markets, but the market already seems to know: those
  stocks are the ones still priced for it, and buying them did not beat buying the cheap-looking ones.

## 1. India exploration (summary; details in `results_v3_stage_india.md`)
271 labelled Intact events, 95 held (35%). Held rate, bottom vs top tercile, and logistic z (9 traits, standardised, n = 264):

| Trait | Bottom → top held rate | Gap | z | Chosen |
|---|---|---|---|---|
| Earnings stability (share of rising TTM EPS, 12 q) | 35% → 29% | −5.7 | −1.35 | |
| EPS volatility (CV, 12 q) | 34% → 34% | +0.0 | −0.67 | |
| Revenue consistency (quarters up YoY, of 8) | 39% → 30% | −9.6 | −0.64 | |
| Margin sd (12 q) | 39% → 37% | −2.2 | −0.46 | |
| ln market cap | 33% → 36% | +2.2 | −0.23 | |
| Drawdown (top = shallowest) | 27% → 42% | +15.6 | +1.94 | missed z |
| Market-wide fall | 30% → 41% | +11.3 | +1.76 | missed z |
| **P/E ÷ own 5-y median** | **19% → 49%** | **+29.5** | **+2.76** | **yes** |
| TTM EPS YoY | 38% → 31% | −7.4 | −0.86 | |

**Chosen (frozen before the US):** P/E ÷ own 5-year median P/E only, higher = better. Score = its tercile.
None of the "predictable earnings" traits proper (stable EPS, low volatility, steady revenue, stable margins) predicted anything.

## 2. US confirmation (310 labelled Intact events, 113 held; 290 with a P/E-relative)
Terciles formed on the US events' own distribution (top ≥ 0.755, bottom ≤ 0.574; most US dips traded below their 5-y median P/E).

| Score tercile | n | Held | Held rate | 12-m excess, cohort mean | t | Median event |
|---|---|---|---|---|---|---|
| Top (dearest vs own history) | 97 | 45 | **46.4%** | +3.3 | +0.57 | −6.4 |
| Middle | 96 | 35 | 36.5% | −3.9 | −0.88 | +4.3 |
| Bottom (cheapest vs own history) | 97 | 29 | **29.9%** | +3.0 | +0.51 | +2.3 |
| **Top − bottom** | | | **+16.5 pts, z +2.36** | **+0.3 pts, Welch t +0.03** (CI −15.6 to +15.8) | | −8.7 |

**By period (descriptive only, terciles re-formed within each period; not part of the verdict):**
- US train 2012–18: held 12/21 vs 1/15, gap +50.5 (z +3.11); excess gap −9.6 (t −0.49). Thin.
- US test 2019–mid-25: held 33/76 vs 28/82, gap +9.3 (z +1.20); excess gap +2.8 (t +0.30).
So the whole-period earnings result leans on the small train period; in the bigger test period it is the right sign but weaker.

## 3. What it means for bench selection
By the prereg, "Confirmed" makes the score a **bench entry criterion (mainstream)**. What it can and cannot do:
- **It can:** raise the odds that a dipped company's earnings hold over the next year. That was the question asked (the side check
  showed that knowing "held" is worth +20 to +40 pts in hindsight).
- **It cannot (on this evidence):** turn into excess return by itself. The market seems to price the same information. A dip that
  still looks expensive against its own history is one the market expects to recover; you get the better earnings odds, but you pay
  for them.
- **It contradicts v1's "Cheap" filter.** v1 bought Intact + Cheap (P/E below its own 5-year median). That is the bottom of this
  score: the dips whose earnings broke most often (India 19%, US 30% held). Part of why v1 found no edge is probably that "cheap vs
  history" was the market correctly flagging trouble.
- **Practical use:** on bench cards, treat "P/E still at or above its own median after the fall" as a point *for* the earnings
  holding, and "suddenly cheap vs history" as a warning that needs a written reason why the market is wrong. The return edge, if
  any, still has to come from our own forward-earnings judgement (the prospective judgement log), not from this score.

## 4. Deviations and implementation choices
1. The prereg did not define tercile tie handling, the binary market-wide "tercile", missing-data rules for T1–T4, how the logistic
   handles missing values, or which 3 to keep if more passed. These were fixed in the code's docstring **before the first run**,
   but committed together with the India results (ffb6aef), not separately in advance. Listed in `results_v3_stage_india.md`.
2. **Weak** was implemented as "held gap > 0 and excess gap > 0 without meeting the Confirmed bar" (the prereg says "right sign,
   not significant").
3. Excess gap uses the labelled events of each tercile (US: all Intact events are labelled).
4. Market cap: India in ₹ cr, US in $ bn; terciles are within-market, so the unit does not matter.
5. The India drawdown trait would have passed under the mean-imputed sensitivity fit (z +2.05) but not under the pre-fixed
   complete-case fit (z +1.94); it was not chosen.

## 5. Limits
- **One trait chosen out of nine** in India (z +2.76 ≈ p 0.006 alone, ≈ 0.05 after nine tries). The US result (z +2.36) is a real
  out-of-market check, but from the **same calendar era**, so not out-of-time.
- The US earnings result **leans on the thin train period** (36 events in its two outer terciles); the larger test period alone is
  +9.3 pts, z +1.20.
- **P/E-relative has a mechanical side:** a low P/E vs history often means TTM EPS just spiked (one-offs, a cyclical peak), and
  spikes tend to fall back. Part of the "held" effect may be mean reversion of reported EPS rather than business quality.
- Reported earnings only (no guidance or consensus); India standalone results; price-only returns; survivorship (today's listings),
  as in v1. India: 42 of 313 events unlabelled (no four forward quarters); 7 more lack a P/E history. US: 20 lack a P/E history.
- Some T2/T4 values are extreme (EPS CV up to 62, margin sd up to 44 from near-zero quarters); with z-scoring they could weaken
  those traits' logistic z. Their terciles (robust to outliers) were flat anyway.

## 6. Re-verification
`verify_v3.py` shares no code with `v3_traits.py`, `stats.py` or `s5`. It recomputes P/E-relative from the v1 event files, takes
labels and ex12 from `side_foresight_events.csv`, forms terciles with pandas average ranks, and recomputes the two-proportion z,
the cohort means and its own Welch t. All match:
- India: top 43/88 vs bottom 17/88, gap +29.5, z +4.13; excess +2.4, t +0.21.
- US: top 45/97 vs bottom 29/97, gap +16.5, z +2.36; excess top +3.3, bottom +3.0, diff +0.3, t +0.03.

*Signed: Claude (cloud subagent).*
