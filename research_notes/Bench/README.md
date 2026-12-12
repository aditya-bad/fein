# The dip-ready bench (v1)

**Date:** 12-Dec-2026 · **Author:** Claude (cloud subagent) · Research, not SEBI-registered advice.
**Roadmap:** stage 4 (deep dive) → stage 5 (valuation) → stage 6 (decision prep). **Unlocks:** fast, pre-written decisions when a
studied company falls, and the prospective judgement log (the only way FEIN can measure "business unchanged" foresight).
**Why it exists:** `research_notes/Quality dip finder/connect_the_dots.md` §4. Short version:
- "Buy any quality stock that fell" had no edge (v1/v2).
- Even with hindsight, the reported numbers did not separate good dips from bad ones (hindsight check). With perfect foresight of
  the next four quarters, they did (side foresight check).
- P/E still at or above the stock's own 5-year median after a fall means the earnings are more likely to hold. "Suddenly cheap vs
  history" is more often trouble (v3: India 19% vs 49% held, US 30% vs 46%). But the market prices this in (no return gap).

So any edge has to come from **our own forward judgement on a few companies we know deeply**, written down before the outcome,
with staged, small sizes. The bench is where that work is done in calm times.

## 1. Entry criteria (v1)
A company joins the bench only if all four hold on the card's as-of date:
1. **v1 quality gate:**
   - net profit positive in ≥ 10 of the last 12 quarters;
   - TTM revenue ≥ 1.3× the TTM revenue 3 years (12 quarters) earlier.
   India: consolidated NSE XBRL. US: SEC XBRL, with Q4 derived as FY minus 9M.
2. **A business we can explain** in one paragraph: what it sells, why customers pay, what drives earnings.
3. **India: a promise ledger exists** (management execution vs its own guidance), with a resolved hit rate we can quote. US: a
   ledger is preferred but not required in v1 (only 4 US ledgers exist, and only one of those companies passes the gate).
4. **Not in a current "business changed" state.** Examples that keep a company off: a transformative acquisition not yet
   closed, a carve-out of part of the business, a guidance cut that changes the multi-year path, a scandal or a forced CEO exit.
   Such names go on the **watch list** (§5) and can come back two clean quarters after the change.

## 2. Card template (`cards/<TICKER>.md`)
Each card has these sections, in this order:
1. **Thesis**: one paragraph.
2. **3 things that would break it**: observable, with a threshold where possible.
3. **Earnings path**:
   - the last 8 quarters (EPS, revenue, profit; two sources where available);
   - our forward 4-quarter EPS view: the TTM four quarters after the latest reported one;
   - probabilities for **held** (≥ +10%), **flat**, and **broke** (≤ −10%);
   - the evidence: guidance, the promise-ledger hit rate on that metric, consensus as a cross-check only, and the v3 tercile.
4. **Scored EPS basis.** Reported EPS, unless the company itself quantified a one-off (US "special items", Microsoft's OpenAI line,
   Titan's customs-duty gains). Then it is "core" EPS = reported minus the quantified item, with the adjustment written on the
   card. Held/flat/broke is scored on the stated basis only.
5. **Own-history P/E band.** Daily price ÷ the TTM EPS known on that day (filing date), over the last 5 years. Shows the median,
   25th and 75th percentiles, and the current trailing P/E. A forward P/E is shown only where a sourced estimate exists (Yahoo
   consensus, single source, dated); otherwise the card says so.
6. **Buy zone**, two prices:
   - top = core TTM EPS × 5-year median P/E;
   - bottom = core TTM EPS × 25th-percentile P/E.

   A close **below the bottom** is the v3 warning ("suddenly cheap vs own history"). It needs a written reason why the market is
   wrong before any step. When EPS has just spiked, the zone moves down mechanically: a lower P/E then says nothing about price
   discipline, and the card must say so.
7. **Staged plan** (3–5 steps of about 1 portfolio point each). Sizes follow `strategy:position-sizing`:
   - satellites 3.5–4%, max 5% at cost, total satellites ≤ 25%;
   - staggered tranches;
   - cash never to zero.

   No step is taken without (a) a judgement-log entry dated before the step, and (b) a stage-6 decision card. The decision card
   still sizes 0 when its gates fail; the bench plan is a pre-commitment, not an order.
8. **One number to watch at the next result.**
9. **Case against.**
10. **Sources with dates.**

## 3. How calls are scored
- **Earnings view (every card):**
  - On the first result date after the forward window ends, compute the scored EPS basis for the four quarters and classify it
    held/flat/broke.
  - Brier score of our three probabilities, against a naive base rate. Base rate = FEIN side-foresight shares for Intact dips: India
    held 35% / broke 45%; US similar (`side_foresight_upper_bound.md`). Use the v3 tercile rate when the card names a tercile.
- **Judgement-log calls** (only for names that fall ≥ 20% from their 52-week high; `judgement_log.md`):
  - scored at 6 and 12 months: price return vs the bench names not called, and vs the index;
  - the "business changed" call scored against what the next 2–4 results show (guidance kept or cut, the card's break conditions
    hit or not).
- **Bench quality, after ≥ 20 calls:** do our "business unchanged, P ≥ 0.7" calls beat the uncalled names? If not after 12 months
  and 20 calls, the bench is an organiser, not an edge, and we say so.

## 4. Files
| File | What |
|---|---|
| `bench.json` | One entry per name: ticker, market, Yahoo symbol, buy zone, core TTM EPS, 5-y median P/E, card path |
| `cards/<TICKER>.md` | The card (template above) |
| `monitor_YYYY-MM-DD.md` | Output of `python3 tools/bench/monitor.py` (prices, % from 52-w high, zone position, flags) |
| `judgement_log.md` | Dated calls written before the outcome |
| `tools/bench/monitor.py` | The monitor (`--selftest` runs offline) |

Run the monitor weekly, and after any market fall of 5% or more. Refresh the card's TTM EPS, zone and probabilities within a week of
each result. Then update `bench.json` and keep the old values in git history.

## 5. First batch (12-Dec-2026): 8 names, and how they were chosen
**India (5):** LAURUSLABS, POLYCAB, MARICO, TITAN, KPIL. **US (3):** WTS, MSFT, MA.

**India selection.** Candidates were the companies with a promise ledger and a resolved hit rate. Gate results (consolidated NSE XBRL, TTM to Sep-2026):

| Company | Profit-positive quarters | TTM rev ÷ 3y earlier | Ledger (resolved) | Decision |
|---|---|---|---|---|
| LAURUSLABS | 11/12 | 1.47× | 21 kept / 2 partly / 4 missed of 27 (~81% credit) | **In** |
| POLYCAB | 12/12 | 2.14× | 10 / 2 / 3 of 15 (~73%); misses only on dates and working capital | **In** |
| MARICO | 12/12 | 1.52× | 17 / 5 / 4 of 26 (~75%) | **In** |
| TITAN | 13/13 positive (screener; not in our NSE XBRL cache) | only 13 quarters on hand: TTM ₹94,306 cr vs FY23 ₹40,575 cr (2.3×) and vs TTM Jun-2024 ₹52,453 cr (1.8× in 2.25 years); passes on either proxy | 13 / 3 / 2 of 18 (~81%) | **In** |
| KPIL | 12/12 | 1.58× | weighted delivery 76.7%, grade B+ (63 scored) | **In** |
| PERSISTENT | 12/12 | 1.83× | 18 / 3 / 4 of 25; IT calibration 100% (n=4) | **Watch list**: Nagarro acquisition (EV EUR 1.27 bn) pending, USD 450 m equity raise, Q2 FY27 EPS −27% QoQ on deal costs. Business changing |
| KPITTECH | 12/12 | 1.58× | 20 / 15 / 11 of 46 (~60%) | **Watch list**: price ₹558.5, −55% from its 52-w high. H1 FY27 EBITDA 17.2–17.8% vs a 20.5–21.2% guide. Needs a judgement-log call, not a bench slot |
| COFORGE | 10/12 (two quarters missing in the cache, not losses) | 1.62× | IT calibration 85% (n=10); the full ledger job got only cover letters | **Watch list**: revenue +24% QoQ in Jun-2026 looks acquisition-driven (not verified); Sep-2026 quarter missing in our data |
| SONACOMS | 12/12 | 1.81× | auto calibration 83% (n=6) | **Watch list**: two Denso JV carve-outs pending (Jan and Jun 2027) |
| ENDURANCE | 12/12 | 1.80× | 26% (n=9), worst in its peer set | Out (execution) |
| SANSERA, MPHASIS, KEC | | 1.20×, 1.28×, 1.23× | | Out (gate) |
| NTPC | data not cached | | 16 / 12 / 19 of 47 | Out: utility; dated milestones mostly late |

**US selection.**
- Of the four US ledger companies, only **WTS** passes the gate (TTM ~1.4×, ledger 100% delivery as a "sandbagger").
- Lincoln Electric (9M 2026 ÷ 9M 2023 = 1.14×), Simpson (1.11×) and A. O. Smith (flat; FY2026 guide cut three times) fail.
- The other two US slots went to explainable franchises with clean GAAP EPS in SEC XBRL that pass the gate:
  - **MSFT**: FY26 revenue $331.8 bn vs FY23 $211.9 bn. It is also Capital Growth's own example of a buy-zone stock (fair ~$450 at 22×).
  - **MA**: 2025 revenue $32.8 bn vs 2022 $22.2 bn; TTM ≈ 1.39× three years earlier.
- **Visa was the first choice for the second slot but was dropped:** its EPS is reported by share class and is not in the SEC
  companyfacts feed, so a two-source EPS history was not possible.
- Alphabet's GAAP EPS is distorted by equity-investment gains (Q2-2026 net income $112 bn).
- Intuit (−59% from its high) and Intuitive Surgical (−33%) are falling now. That makes them judgement-log questions, not
  calm-time bench entries.

**What this batch is not:** a buy list. On 12-Dec-2026:
- **2 of 8 names sit inside their zone** (KPIL and MA, both near the bottom of the band, not after a crash).
- **3 sit below it with the v3 warning** (POLYCAB, TITAN, MSFT).
- **3 sit above it** (LAURUSLABS, MARICO, WTS).

See `monitor_2026-12-12.md`.

*Signed: Claude (cloud subagent).*
