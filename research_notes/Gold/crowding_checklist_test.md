# Gold crowding checklist — honest test (backlog #13)

## Results (computed 2026-11-29, after the pre-registration below) — plain language first
**Verdict: the checklist FAILS its pre-registered test.** In plain words: when the testable gauges said "uncrowded"
(2 of 3 on), gold did *worse* than average over the next 12 and 24 months (+8.3% vs +11.4%; +17.0% vs +22.6%). It did
light up near the 2015, 2018 and 2022 lows, but it also lit up through most of 2011–14 as gold kept falling (5 of 15
episodes were false alarms). Only 3 of the 5 gauges could be tested at all (India premium and bank targets have no
public history), the test covers only 2008-06 → 2026-10, and overlapping monthly returns mean the real sample is a
handful of cases. So: **demote the checklist to colour, not a rule.** Research, not SEBI-registered advice.

**Three things the data says loudly:**
1. **The "real yields must turn down first" gauge is backwards for timing.** At all three named lows (Dec-2015,
   Sep-2018, Oct-2022) the 10-yr real yield was *at* its 24-month peak (drop = 0.00pp). Gold bottomed *before* real
   yields turned, so waiting for a 0.5pp fall meant buying months after the low (2015: caught only in Apr-2016; 2018 and
   2022: missed). Alone it fails (1/3 lows, on-months −2.4pp / −6.3pp vs average). Our addendum line "every past recovery
   began here" is **not supported** for 2015/2018/2022.
2. **Hedge funds actually net short was the one clean marker** (a sensitivity, NOT the pre-registered rule, so treat as a
   new hypothesis): CFTC managed money net ≤ 0 happened in only 12 months, in 4 episodes — Jul-2015, Nov/Dec-2015,
   Jun–Nov-2018, Jul–Oct-2022 — every one near a named low, 0 false alarms, 12m forward +16.4% avg (100% positive), 24m
   +43%. It did not fire in 2013 (funds never went net short as gold fell). The threshold comes from the checklist's own wording
   ("net short / washed out"), but it was not the pre-registered rule and n is tiny → pre-register it for forward
   scoring; don't trust it yet.
3. **The ETF gauge, as we can test it, is broken.** GLD tonnes have been ≥10% below their Dec-2012 peak (1,353 t) for
   most of 2013–2026, so the gauge is "on" almost permanently (3/3 episodes false alarms). GLD is not global ETF holdings
   (global is near a record), so the addendum's ETF reading and this proxy disagree — the proxy is not usable.

### Scores (window 2008-06 → 2026-10; fwd returns use datahub/WB monthly averages)
| Rule | Lows caught (2015-12 / 2018-09 / 2022-10) | On-months fwd12 vs all | fwd24 vs all | False alarms | Pass? |
|---|---|---|---|---|---|
| **Checklist ≥2 of 3 (pre-registered)** | 3/3 | 8.3% vs 11.4% (−3.1pp) | 17.0% vs 22.6% (−5.6pp) | 5/15 | **FAIL** (rule 2) |
| G1 real yield ↓≥0.5pp alone (2005→) | 1/3 | 10.9 vs 13.3 (−2.4) | 20.1 vs 26.4 (−6.3) | 2/9 | fail |
| G2 managed money bottom-20% of 3y alone | 3/3 | 4.6 vs 11.4 (−6.8) | 12.7 vs 22.6 (−9.9) | 5/13 | fail |
| G3 GLD ≥10% below peak alone | 3/3 (always on) | 11.9 vs 13.2 (−1.4) | 25.2 vs 26.5 (−1.3) | 3/3 | fail |
| Sensitivity: all 3 on | 0/3 | n=4 | — | 2/3 | fail |
| Sensitivity: managed money net short | 3/3 | 16.4 vs 11.4 (+5.0) | 43.0 vs 22.6 (+20.4) | 0/4 | passes, but post-hoc, n=12 |

### Today's reading (latest public data)
| Gauge | Reading | Uncrowded? |
|---|---|---|
| G1 US 10-yr real yield (DFII10, Nov-2026 avg to 25-Nov) | 2.76% vs 24m peak 2.78% → down 0.02pp | ❌ |
| G2 CFTC managed money (report 17-Nov-2026) | net long +25.2% of OI; 25th percentile of 3y | ❌ (net-short marker: far off) |
| G3 GLD tonnes (25-Nov-2026) | 1,027.9 t, −24% vs Dec-2012 peak | ✅ by rule, but the gauge is broken (see above) |
| G4 India premium, G5 bank targets | no history → not testable | — |
**Score: 1/3 testable gauges, and the 1 is the broken one → effectively 0/2 meaningful.** Same practical answer as the
28-Nov addendum (not washed out), but for a different reason: the useful thing to watch is hedge funds going net short,
not real yields turning.

Files: code `tools/gold/crowding_test.py`; data + `sources.json` + `results.json` (per-month gauges) in
`research_notes/Gold/crowding_test_data/` (CFTC zips reduced to verbatim gold rows to keep the repo small).

## Pre-registration (written 2026-11-29, BEFORE any test data was fetched or any number computed)
Changes after this point go in "Deviations" at the bottom with a date, never edited in place. Research, not
SEBI-registered advice.

**Roadmap fit:** stage 5 context (valuation/timing context for gold, our defence asset) + stage 7 scorekeeping (turn a
rule of thumb into a scored rule). Unlocks: a monthly gauge reading in the gold monitor that we either trust (passes)
or demote to "colour only" (fails). Tests `insight:gold-crowding-checklist-2026-11` (5 gauges, untested).

### Which gauges can be tested (public monthly history, no logins / CAPTCHA)
| Gauge | Public history? | Plan |
|---|---|---|
| G1 US 10-yr real yield turned down | **Yes** — FRED DFII10 (daily, 2003-01→), already cached in the gold study | keep |
| G2 CFTC managed money (COMEX gold) | **Yes, probably** — CFTC public Disaggregated COT history files (2006-06→), `cftc.gov/files/dea/history/` | keep if downloadable |
| G3 Gold ETF holdings vs peak | **Partly** — SPDR GLD public archive CSV (tonnes, 2004-11→) is the only free long history; WGC global ETF data needs a login → GLD used as the proxy (GLD ≈ a third-plus of global ETF gold) | keep if downloadable, else drop |
| G4 India premium/discount | **No** systematic free monthly history (dealer quotes appear only in news) | **dropped — untestable** |
| G5 Bank targets vs price | **No** systematic dated archive of consensus targets | **dropped — untestable** |
So at most 3 of the 5 gauges are testable, and only from mid-2008 (CFTC needs 2 years of history before its percentile
works). This is a small test: about 16 years, three named lows. Say so in the results.

### Definitions (monthly, month m)
- **Gold price:** datahub/World Bank monthly average USD/oz (same series as the gold study).
- **G1 real yield turned down:** DFII10 monthly average. Uncrowded if `max(DFII10 over months m-23..m) − DFII10[m] ≥ 0.50pp`.
- **G2 managed money washed out:** COMEX gold (CFTC code 088691), managed money long − short, as % of open interest,
  last report of month m. Uncrowded if that value is in the **bottom 20%** of its own trailing 156 weekly reports
  (3 years; needs ≥104 reports). Sensitivity only (not the rule): net short (≤ 0).
- **G3 ETF holdings washed out:** GLD tonnes at month-end m. Uncrowded if ≥10% below the running all-time high to date.
- **Signal ("uncrowded"):** if 3 gauges usable: **≥2 of 3**; if only 2 usable: **both**. Each gauge is also reported alone.
- **Outcome:** gold forward return from month m average to month m+12 and m+24 averages (USD).
- **Named lows:** the month of the lowest monthly average within 2015-01..2016-06 ("2015 low"), 2018-01..2019-03 ("2018
  low"), 2022-01..2023-03 ("2022 low"). A low is **caught** if the signal is on in any month within ±6 months of it.
- **Episode:** a run of consecutive signal-on months (a gap of ≤2 off-months does not end it). **False alarm:** an
  episode whose first month has a negative 12-month forward return.
- **Test window:** months where all usable gauges are defined, up to the last month with a 12m (24m) forward return.

### Pass rule (all three must hold)
1. Catches **≥2 of the 3** named lows.
2. Signal-on months beat all months in the window: mean 12m forward return by **≥5pp** and mean 24m by **≥10pp**.
3. False alarms are **≤1/3** of episodes.
Otherwise: **fail** → the checklist is demoted to colour, not a rule. Overlapping monthly returns mean the effective
sample is a handful of independent cases; even a pass is "weak support", not proof.

### Today's reading
Compute each usable gauge at the latest available month and report it with the date of the data.

## Deviations (dated)
- 2026-11-29: SPDR's old archive CSV URL now serves a PDF bar list; used SPDR's own public API link
  (`api.spdrgoldshares.com/.../historical-archive`, xlsx) found on its historical-data page. Same data, no login.
- 2026-11-29: DFII10 and gold monthly reused from the gold study cache (as_of 2026-11-28), not re-fetched.
