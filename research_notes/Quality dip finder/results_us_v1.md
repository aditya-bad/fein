# Quality dip finder: US backtest v1 results

**Date:** 12-Dec-2026 · **Pre-registration:** `prereg_v1.md` (frozen before any outcome was seen) · **Author:** Claude (cloud subagent)
**Stage:** 3 (signals). **Code:** `tools/backtests/quality_dip_us/s1–s5` (+ `common.py`). **Events:** `events_us_v1.csv` (30% threshold).
**Raw outputs:** `_runs/s5_30_us.txt`, `_runs/s5_25_us.txt`, `_runs/s5_40_us.txt`, `_runs/funnel_30_us.json`.
Research, not SEBI-registered advice.

## Verdict: **Weak by the letter of the rule. Right sign, small, not significant, and not robust**

- In the **test period (2019 to mid-2025)** the sign is right. Intact + Cheap beat Falling by **+4.7 pts** at 12 months and beat the
  S&P 500 by **+2.6 pts** (monthly cohorts). Neither is significant (t = 0.74 and 0.64; both CIs include 0). The pre-registered rule
  calls that **Weak**.
- It is better behaved than India, but still not an edge:
  - The **train period (2012–18)** also has H1 positive (+5.8 pts, t 0.56). H2 is about zero there (−1.6 pts, t −0.27), so it isn't
    "same sign in train" for H2.
  - **No momentum penalty, unlike India.** Against size-matched stocks from the same sample, test Intact + Cheap was **+5.0 pts**
    (t 1.30). In India it was −9 pts.
  - **The typical event roughly matches the index.** In test, the median Intact + Cheap event beat the S&P by 4.0 pts and 55%
    beat it. In train the median trailed by 11.8 pts and 39% beat it.
  - **Thresholds:** at 25% H1 and H2 both turn negative in test (rule: **Fails**). At 40% H1 is positive but H2 is negative (rule:
    **Weak/mixed**). A real edge should not flip with a 5-point change of threshold.

**Plain conclusion:** in the US, "quality company, 30% off its high, cheap against its own history" gives market-like returns. You
are not punished as in India, but there is no reliable excess return either. Like India, the filter separates **businesses** well
(intact stays intact 76% of the time vs 9% for Falling). It does not separate **prices** within 12 months.

## 1. Funnel (30% threshold)
| Step | Count |
|---|---|
| CIKs in SEC `dei:EntityPublicFloat` frames 2011Q1–2025Q2 | 14,027 |
| … with a public float ≥ $1bn at least once (prefilter), shuffled with seed 20261212 | 3,802 |
| Walked in shuffled order | 1,629 |
| Dropped: financials / utilities (SIC 6000–6799, 4900–4999) | 411 |
| Dropped: no current ticker (mostly delisted or acquired; survivorship) | 488 |
| Dropped: no quarterly XBRL revenue (≥ 8 quarters) | 22 |
| Dropped: no Yahoo prices / no share count | 7 / 3 |
| Dropped: market cap never inside $2bn–$1tn in 2012–mid-2025 | 98 |
| **Usable companies** | **600** |
| Raw triggers (≥ 30% below the 252-day high, 126-day cooldown, events 2012-01-01 to 2025-06-30) | 5,325 |
| Dropped: market cap outside $2bn–$1tn at the event | 2,731 |
| Dropped: no result for a quarter ending within 200 days | 267 |
| Dropped: not enough history (16 consecutive quarters; XBRL starts 2009–11) | 363 |
| Dropped: failed the quality gate | 1,436 |
| Dropped: class not computable | 11 |
| **Events** | **517** (310 intact, 177 falling, 30 middle) |
| Intact + Cheap | 271 (train 54, test 217) |

The test period has 217 Intact + Cheap events, well above the 40 needed for a verdict.

Train is thinner than planned. XBRL history only starts in 2009–11, and the gate needs 16 quarters, so 2012 and 2013 have just 4
events each. The calm year 2017 also has only 4. In practice the train period is **2014–2018**, with 54 Intact + Cheap events.

## 2. Main results: 12-month excess return after 1% cost (cohort mean, t across months)
| | Train 2012–18 | Test 2019–mid-25 |
|---|---|---|
| **H1** Intact+Cheap minus Falling | +5.8 pts (t +0.56), CI −14.4 to +25.9 | **+4.7 pts (t +0.74)**, CI −8.3 to +17.5 |
| **H2** Intact+Cheap vs S&P 500 | −1.6 pts (t −0.27), CI −13.1 to +10.6 | **+2.6 pts (t +0.64)**, CI −5.1 to +10.6 |
| H2 median event | −11.8 pts | +4.0 pts |
| H2 share of events beating the index | 39% | 55% |
| H2 vs size-matched control | −1.3 pts (t −0.21) | +5.0 pts (t +1.30) |
| **H3** market-wide minus idiosyncratic | +9.7 pts (t +0.64) | +9.7 pts (t +1.34) |
| Falling class vs S&P 500 | −7.4 pts | −2.1 pts |
| Intact+Cheap raw 12-m return, net of cost (cohort) | +8.6% | +16.3% (t 3.5) |
| Paired months (H1, both groups present) | −10.2 pts (9 months, t −1.07) | +5.3 pts (39 months, t +0.78) |

The raw return is clearly positive in test (+16% a year), but the S&P 500 made nearly as much over the same windows. The dips
were not a disaster, but they gave no edge.

**Independent re-computation.** A separate script that shares no code with s5 read `events_us_v1.csv`:

| Group | Count | Mean (per event) | Cohort mean |
|---|---|---|---|
| Train Intact+Cheap | 54 | +0.0080 | −0.0161 (28 months) |
| Train Falling | 27 | | −0.0739 |
| Test Intact+Cheap | 217 | +0.0577 | +0.0260 (52 months) |
| Test Falling | 150 | | −0.0213 |

- H1 comes out at +0.0578 in train and +0.0473 in test.
- Intact+Cheap vs control (cohort) is −0.0130 in train and +0.0496 in test.
- The share beating the index is 0.39 in train and 0.55 in test.

All of these match the analysis output.

**6-month horizon.** Test H1 is +0.8 pts (t 0.19) and H2 +2.0 pts (t 0.84). Train H1 is +3.7 pts (t 0.62) and H2 −4.5 pts (t −1.27).
The picture is the same: nothing significant.

**H3 leans on crash months.** Of the 103 market-wide Intact + Cheap test events, 29 fell in March 2020 and 31 in May–September
2022. Market-wide dips did better (event mean +13.2 pts vs −0.9 pts for idiosyncratic ones), but only 19 distinct months carry that
result, and t = 1.34.

**Event clustering matters.** Per-event means look better than cohort means: test H2 is +5.8 pts per event vs +2.6 pts per cohort,
and at 40% it is +14.4 pts vs −1.4 pts. Many events bunch in a few crash months (e.g., March 2020). Averaging by month, as
pre-registered, stops one rebound from counting as dozens of independent wins.

## 3. Robustness (thresholds, reported but not used for the verdict)
| Threshold | Test IC events | Test H1 | Test H2 | Test vs control | Train H1 / H2 | Rule would say |
|---|---|---|---|---|---|---|
| 25% | 290 | −2.1 pts (t −0.42) | −4.8 pts (t −1.38) | −2.0 pts (t −0.62) | +1.3 / +2.5 | Fails |
| **30% (primary)** | 217 | +4.7 pts (t 0.74) | +2.6 pts (t 0.64) | +5.0 pts (t 1.30) | +5.8 / −1.6 | Weak |
| 40% | 112 | +4.3 pts (t 0.51) | −1.4 pts (t −0.24) | +0.4 pts (t 0.08) | +5.4 / +1.1 | Weak/mixed (H1 > 0, H2 ≤ 0) |

## 4. Risk and persistence (30%)
- **Further fall after entry (median max drawdown within 12 months, Intact + Cheap):** −20.5% in train and −20.1% in test. Half the
  entries (50% in both periods) fell more than another 20%. Falling-class entries fared a bit worse: −22.7% (train) and −24.3%
  (test), with 56% and 59% falling more than another 20%.
- **Does "intact" persist?** The next quarter was still intact for **76%** of test Intact+Cheap events vs **9%** of Falling ones
  (train: 69% vs 12.5%). The business label is sticky. The price reward is small and noisy.

## 5. Deviations from the pre-registration (none changes a threshold or a hypothesis)
1. **Candidate prefilter:** only CIKs that ever had a public float of $1bn or more in the `dei:EntityPublicFloat` frames
   (2011Q1–2025Q2). Float is never above market cap, so a firm that never reached $1bn float rarely reached the $2bn band.
   Controlled companies with small floats can be missed.
2. **Prices need a current ticker** (SEC submissions → Yahoo). Firms without one (488 of 1,629 walked, mostly delisted or acquired)
   are unusable. This is survivorship, as in India, and larger here.
3. "Usable" means all of these:
   - at least 8 quarters with XBRL revenue;
   - at least 300 price days;
   - market cap inside $2bn–$1tn on some trading day in 2012–mid-2025.
4. **Point-in-time:**
   - Each fiscal period uses its **first-filed** XBRL value.
   - A quarter counts as known only after the **latest `filed` date among the figures used** (strictly before the event).
   - A period first seen as a prior-year comparative is therefore known only from that later filing.
5. **Quarter mapping:** a quarter is keyed by the calendar quarter of (period end − 45 days). This handles 52/53-week and
   non-calendar fiscal years.
6. **Revenue:** per period, the largest value among `Revenues`, `RevenueFromContractWithCustomer{Ex,In}cludingAssessedTax`,
   `SalesRevenueNet`, `SalesRevenueGoodsNet`, `SalesRevenueServicesNet`, `RevenuesNetOfInterestExpense` and `RevenueNet`. Firms
   switched tags around ASC 606 in 2018, and the total is the largest.
7. **Net income and EPS tags:** `NetIncomeLoss`, else `ProfitLoss`, else `NetIncomeLossAvailableToCommonStockholdersBasic`. EPS is
   `EarningsPerShareDiluted`, else `…BasicAndDiluted`, else `…Basic`.
8. **Derived quarters:**
   - Fiscal Q4 (no 10-Q) = FY − 9M year-to-date with the same start, else FY − (Q1+Q2+Q3).
   - Q2 = H1 − Q1 and Q3 = 9M − H1 where only year-to-date figures were tagged.
   - Derived EPS is the difference of split-adjusted EPS values. This is approximate, because share counts differ across the year.
   - Counts are in `funnel_30_us.json`, summed over the revenue, net income and EPS series of all 600 firms (Q4 from FY − 9M:
     21,095).
9. **Unit fixes:**
   - A first-filed value was replaced by the median of its later versions when **every later version differed by 30x or more**.
     This catches scale slips the firm corrected later, e.g. II-VI's Mar-2020 EPS was filed as 60 instead of 0.06. The original
     filed date is kept (860 period values).
   - Weighted diluted shares 300x or more off their neighbours were rescaled by a power of 10 (385 cases); revenue the same way
     (20 cases).
   - EPS more than 3x off net income ÷ weighted diluted shares was replaced by the implied value (811). Missing EPS was filled the
     same way (285).
   - EPS is split-adjusted with Yahoo splits dated after each value's filing date.
10. **Market cap:**
    - Split-adjusted close × cover-page shares (`dei:EntityCommonStockSharesOutstanding`, last filed before the day, on today's split
      basis). This keeps market cap correct across splits.
    - Weighted diluted shares are used instead when cover shares are missing or outside 0.6–3x of them. This covers multi-class
      firms that tag one class, and unit slips: 33 of 517 events.
    - Q4 weighted diluted shares = the FY figure.
11. **Carried over from India (deviations 8–11 there):**
    - The cooldown counts raw triggers.
    - The latest quarter must have ended within 200 days of the event.
    - Negative-EPS days are excluded from the 5-year median P/E, and at least 3 years of P/E history are needed.
    - Returns run over 182/365 calendar days. The 1% cost is on the stock leg only.
    - Welch t across monthly cohorts plus a paired-month version.
    - s5 is the India code, with only the period split changed.
12. **Effective train period is 2014–2018.** XBRL starts in 2009–11 and the gate needs 16 quarters. The prereg's 2012–18 window
    stands as written. This is a fact about the data, not a rule change.
13. SEC was called with the repo's standard generic User-Agent (as `tools/sec_fetch.py`) at about 6–7 requests/s. Yahoo was called
    at 1.1 s or more per call. There were no blocks or rate limits.

## 6. Caveats
- **Survivorship is large.** 30% of walked candidates had no current ticker. Delisted firms include both failures (which would make
  dips look worse) and takeovers (often at a premium, which would make them look better). So the direction of the bias is less
  clear than in India. Group **comparisons** (H1) are the main result.
- **Trailing P/E stands in for forward P/E.** Almost all intact dips were "cheap": 271 of 310 intact events, with only 19
  intact-not-cheap and 20 NA. So the cheap filter barely bites in the US, and the test is close to "intact vs falling".
- **Two regimes:** 2014–18 (a calm, steadily rising market) and 2019–25 (COVID crash and rebound, the 2022 bear market, mega-cap
  leadership). The 12-month benchmark is the cap-weighted S&P 500, which was hard to beat in 2023–24.
- **Spot checks of parsed financials** matched reported figures:

  | Company | FY revenue | Diluted EPS |
  |---|---|---|
  | Kimberly-Clark FY2019 | $18.45bn | $6.24 |
  | Celanese FY2022 | $9.67bn | $17.36 |
  | Middleby FY2019 | $2.96bn | $6.33 |

  Apple's quarters through 2026 were also checked. Other XBRL quirks may remain.
- Price-only returns: dividends are ignored for both the stock and the S&P 500 (`^GSPC` is a price index), so the comparison is
  roughly even.

## 7. India vs US
India and US agree on the business side and differ on the price side.

| | India (test 2022–mid-25) | US (test 2019–mid-25) |
|---|---|---|
| Verdict | Weak, with right-sign H1/H2 only at 30% | Weak, with right-sign H1/H2 only at 30% |
| H1 | +5.3 pts | +4.7 pts |
| H2 | +4.2 pts | +2.6 pts |
| Both significant? | No | No |
| Fails at 25%? | Yes | Yes |
| Next quarter still intact (Intact+Cheap / Falling) | 64% / 14% | 76% / 9% |
| Vs size-matched peers | −9 pts | +5.0 pts |
| Median event vs index | −11 pts | +4 pts |
| Train sign | Reversed (−26 pts H1) | H1 positive, H2 about zero |

India shows strong short-term momentum against 30% dips. The US doesn't: a US quality dip is roughly a market-weight bet with an
extra −20% drawdown along the way. Neither market shows a reliable edge from the mechanical filter. Whatever edge exists has to come
from the parts this test can't see: forward estimates, the reason for the fall, and timing.

## 8. What this means for the goal
1. **The mechanical v1 filter is not a buy signal in either market.** Keep it as a **candidate generator** for stage 4 (deep dive),
   not a decision rule.
2. The US result makes **timing** (v2) more promising than in India. Entries don't suffer a momentum penalty, the intact label
   persists 76% of the time, and half of entries still fall another 20%. Candidates to pre-register in a new frozen v2, without
   re-tuning v1:
   - buy after the next intact quarter is reported;
   - buy on recovery above the 50/100-day average;
   - a staged buy.
3. H3 (market-wide dips) has the right sign in both US periods (+9.7 pts each) but is not significant and rests on a few crash
   months. It is a hypothesis for v2, not a finding.
