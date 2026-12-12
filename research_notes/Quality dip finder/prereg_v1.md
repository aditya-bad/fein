# Quality dip finder: backtest pre-registration v1 (India + US)

*Frozen 12-Dec-2026, before any outcome data is computed. Written by Claude (cloud). Changes after this point go in a dated "Deviations" section; they never silently replace a rule.*
*The question (user, 12-Dec): when a good company's stock crashes but the business is intact and the stock is cheap against its own history, does buying beat (a) the market and (b) the crashes where the business is breaking?*

## 1. Universe
| | India | US |
|---|---|---|
| Source | Current NSE EQ/BE list, seeded shuffle (seed 20261212), listed by 30-Jun-2018 | SEC filers via EDGAR frames, seeded shuffle (seed 20261212); excludes SIC 6000–6799 (financials) and 4900–4999 (utilities) |
| Size at event | Market cap ₹1,000–2,00,000 cr | Market cap $2bn–$1tn |
| Sample | Walk the shuffled list until 600 usable companies | Walk until 600 usable companies |
| Prices | Yahoo daily, split-adjusted (reuse `~/fein-data/prices` where it covers the period) | Yahoo daily, split-adjusted |
| Fundamentals | NSE quarterly standalone results (`india_pead/s3_results.py` method); consolidated where standalone is missing | SEC companyfacts: quarterly revenue, diluted EPS, net income |
| Period | Events 2019-01-01 to 2025-06-30 (12-month outcomes end by mid-2026) | Events 2012-01-01 to 2025-06-30 |
| Benchmark | Nifty 500 (^CRSLDX), plus an equal-weight size-matched control from the sample | S&P 500 (^GSPC), plus an equal-weight size-matched control |

**Known bias, accepted and reported:** survivorship. Current lists miss delisted companies, and Yahoo often lacks their prices. This flatters all groups. The **comparisons between groups** (intact vs falling) are the main result, not the absolute returns.

## 2. Quality gate (only information available before the event)
- Net profit positive in at least 10 of the 12 quarters before the event, and in the latest trailing 4 quarters (TTM).
- TTM revenue at least 1.3x its level 3 years earlier (about 9% CAGR or better).
- India only: promoter pledge below 25% at the last shareholding filing before the event, if available (otherwise not applied, and the count is reported).

## 3. Event (the trigger)
- The first trading day the close is **≥ 30% below the highest close of the previous 252 trading days**.
- One event per stock per 126 trading days (cooldown).
- Entry = the **next day's close** (no look-ahead).
- Robustness (reported, not used for the verdict): thresholds 25% and 40%.

## 4. Classification at the event (only results announced before the event date)
- **Intact:** TTM revenue YoY > 0 **and** TTM EPS YoY > 0 **and** latest-quarter revenue YoY > 0.
- **Falling:** TTM EPS YoY ≤ −10% **or** latest-quarter revenue YoY < 0.
- **Middle:** everything else (reported, not tested).
- **Cheap:** trailing P/E at entry below the stock's own median P/E over the previous 5 years (at least 3 years of history needed). Historical forward estimates aren't freely available, so trailing P/E is the proxy (a documented limitation).
- **Market-wide:** benchmark ≥ 10% below its own 252-day high on the event date; otherwise **idiosyncratic**.

## 5. Outcomes
- Return at 6 and 12 months from entry, minus the benchmark's return over the same period (primary: 12-month excess vs the benchmark index).
- Also: excess vs the size-matched control, maximum further drawdown after entry, and whether the next reported quarter is still "intact" (does intact persist?).
- Cost: 1% round trip deducted.

## 6. Hypotheses and verdict rules (decided now)
- **H1 (main):** Intact + Cheap beats Falling on 12-month excess return.
- **H2:** Intact + Cheap beats the benchmark after the 1% cost.
- **H3:** Within Intact + Cheap, market-wide events beat idiosyncratic ones.

Inference: average by event-month cohort, t-stat across months (events cluster in crashes), bootstrap 95% CI.

**Train / test split:**
- India: train events 2019–2021, test events 2022–mid-2025.
- US: train events 2012–2018, test events 2019–mid-2025.

Thresholds stay as written. The train period is used only to report; there is no tuning.

**Verdict per market (decided on the TEST period):**
- **Works:** H1 and H2 both positive with t ≥ 2 (or a CI excluding 0), and the same sign in train.
- **Weak:** right sign, but not significant.
- **Fails:** H1 ≤ 0. "Crashed for no reason" can't be told apart from a falling knife with these filters; the finder is not built on this signal alone.

At least 40 Intact + Cheap test events per market are needed for a verdict; below that the result is **insufficient**.

## 7. What this test cannot show
- Forward P/E, guidance and news (we can't rebuild them historically for free): those stay in the human or Claude checklist (stage 4).
- Promise-ledger credibility (only 21 companies, all recent): tested later as an overlay.
- Whether the staged-buy pattern beats a single buy: a secondary analysis if time allows.
