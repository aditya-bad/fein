# JK Paper (NSE JKPAPER, BSE 532162) — promise ledger 2018–2026 and management credibility

**Date:** 2026-12-04 · **Built by:** Claude (cloud), by hand — the Pi was down, so agy did not do the first read (deviation from L61; agy's
`promises-jkpaper-2026-12` job stays queued and will be scored against this ledger as a non-blind second opinion).
**Roadmap:** stage 4 (deep dive) → feeds the credibility input of the JKPAPER card (`JKPAPER_live.md` §8, plan step 5). It unlocks: a 10+ item
credibility score for dd12 (the live dive's 9-item ledger was under-powered, L49) and ground truth for scoring agy's JKPAPER promise list (L65/L67).
Research, not SEBI-registered advice.

Files: `promises.csv` (76 rows, one per promise statement) · `build_ledger.py` (the hand-built rows + a checker that finds every quote and
every evidence snippet verbatim in the PDF text and writes the PDF page; run `python3 -I build_ledger.py <docs_dir> promises.csv`; the
text files sit in the session scratchpad `jkpaper_promises/docs/`, not committed).

## 1. Sources and method
| Source | What | Where from |
|---|---|---|
| 11 management Q&A documents | calls 16-May-2018, 14-Nov-2018; minutes 06-Nov-2020; calls 04-Feb-2021, 18-Feb-2021, 10-Jun-2021, 12-Aug-2021, 18-May-2022, 02-Aug-2022, 19-May-2023, 21-May-2024 | jkpaper.com investor page (2018–2024) + BSE filings (May/Aug-2022) |
| Annual reports FY23, FY24, FY25, FY26 (revised) | outcomes, AR forward statements, AOC-1 subsidiary data | BSE |
| BSE Reg-30 filings | BCTMP 24-Jul-2023, 29-Sep-2025, 30-Mar-2026, 30-Jun-2026; RE project 05-Feb-2026; press releases FY26, Q1/Q2 FY27 | BSE |
| Investor presentation May-2023 | consolidated net debt series Mar-18…Mar-23 (slide 10, PDF p.12) | BSE |
| screener.in consolidated (04-Dec-2026) | borrowings by year (single source where used; flagged in the CSV) | screener |
| Scheme projections (Dec-2024 BDO valuation) | FY26/FY27 revenue and EBITDA | read by the live dive from the scanned scheme notice (`JKPAPER_live.md` §5); not re-read here |

- **Not obtained:** the Aug-2017 transcript (NSE lists it as a zip; NSE refuses the cloud and we did not work around it; the BSE attachment
  `ef8eaba5-…pdf` returns an HTML page). FY19–FY22 annual reports were not read (2018–2021 outcomes come from later calls, the May-2023
  presentation and screener).
- **Pipeline:** `tools/promise_tracker/pipeline/turns.py` (fixed roster logic) + `candidates.py` ran on all 11 documents (258 candidate
  sentences). Three documents did not split into turns (Nov-2020 minutes, Jun-2021 bullet format, May-2022 OCR layout) → read by hand. Every
  row in the ledger was then extracted, scored and page-referenced by hand; the script only verifies that each quote is verbatim.
- **Rules:** a promise = forward-looking, checkable statement by management (or a board/company filing). Pure market views (pulp price bands,
  industry growth) are excluded. Numeric: within ±5% = delivered, 5–15% off or part met = partly, worse = missed. Restated dates count as
  separate rows (`promise_type = reaffirmed`); results are shown with and without them. Speakers per the transcript label, checked against
  the roster (L67): A.S. Mehta (President & Director) gave ~80% of the statements; CFOs V. Kumaraswamy (to 2021) and K.R. Veerappan (2022–24);
  Ashok Gupta (VP/Sr VP F&A).

## 2. Counts and rates
| Set | n | delivered | partly | missed | unverifiable | not yet due | delivery rate (strict) | with partly = ½ | on time (dated) |
|---|---|---|---|---|---|---|---|---|---|
| All rows | 76 | 30 | 14 | 25 | 4 | 3 | **43%** (30/69) | 54% | **46%** (26/57) |
| Unique promises (no reaffirmations) | 62 | 28 | 10 | 17 | 4 | 3 | **51%** (28/55) | 60% | 53% (24/45) |
| 2018–2021 statements | 30 | 8 | 7 | 13 | 2 | 0 | 29% | 41% | 32% |
| 2022–May-2024 statements | 38 | 19 | 7 | 9 | 2 | 1 | 54% | 64% | 55% |
| Filings after the calls stopped (Dec-2024→) | 8 | 3 | 0 | 3 | 0 | 2 | 50% | 50% | 50% |

**By type of promise** (all rows): volume/utilisation 7 of 9 scored delivered (78%); wood sourcing/plantation 3/3; debt 6/10 (60%);
**project dates (capacity, pulp mill, BCTMP, Sirpur restart, Ludhiana) 2 of 17 delivered, 12 missed — 12% on time**; packaging-business
numbers 2/9; capital-allocation restraint 0/4 fully kept (3 partly).

The live dive's 9-item hand ledger scored 6/9 = 0.67 (`JKPAPER_live.md` §8). The fuller ledger is lower because it adds the 2018–2021 project
history and the corrugated-box targets; the two agree on the BCTMP slips and the scheme EBITDA miss. We score Aug-2022 "no capex for volume"
as **partly** (the live dive: met, narrow) because Rs ~590 cr of corrugated-box capacity was bought four months later.

## 3. Biggest misses
1. **Every big project date slipped — and the public date was not the internal one.** Songadh board line: "two years" (Nov-2018) → Diwali-2020 →
   May-2021 → mid-2021 → Q2 FY22 → actual **14-Jan-2022** (JKP-09/11/16/19/22). In Nov-2020 management said the Diwali-2020 date "was only an
   deadline given to people. In fact, our target was sometime April/May 2021" `[minutes 06-Nov-2020 p.4]` — COVID explains ~4 months of the
   ~14-month slip, not the gap between the public and internal dates. BCTMP: Q2 FY26 (Jul-2023) → "next financial year" (AR24) → H2 FY26 "as per
   the schedule" (AR25, filed Aug-2025, when the date had already moved) → Q4 FY26 (Sep-2025) → Q1 FY27 → **30-Jun-2026**, three quarters late
   (JKP-59/61/68/73/74/75). Only the last restatement, three months ahead, was met — on the last day of the quarter.
2. **Sirpur turnaround: ~20 months late and over budget.** "Q1 of next year onwards" (Nov-2018) → consistent production only from Dec-2020
   after a failed first restart (JKP-05/07); refurbishment "Rs 400 to 425 Crores" on top of the settlement → total "around Rs 900–950 Cr" (JKP-08);
   100% utilisation promised for Q1 FY23 and FY23 → 90% (FY23), 94% (FY24) (JKP-24/27).
3. **Corrugated boxes: every number missed.** FY24 turnover "INR1,000 to 1,100 crores" and EBITDA "INR100 to 120 crores" (May-2023) →
   subsidiaries' turnover ~Rs 815 cr even after adding a new acquisition, EBITDA "around 10%" (~Rs 80 cr), PBT ~Rs 45 cr on ~Rs 800 cr invested
   (JKP-46/47/63); Ludhiana "Rs 150–160 crores" turnover → Rs 54 cr in FY25 (JKP-30); utilisation 70%+ → 65% (AR) or 55–60% (call) (JKP-56).
4. **Margin floor and projections.** "20% to 25% is sustainable… It should not [break below 20%]" (May-2023) → 14.6% FY25, 13.0% FY26 (JKP-57).
   The scheme's FY26 EBITDA projection (Rs 1,204.76 cr, made Dec-2024 with nine months of FY25 known) → Rs 984.11 cr, −18% (JKP-71); FY27
   projection Rs 1,497 cr needs ~Rs 925 cr in H2 after ~Rs 573 cr in H1 (JKP-72, open).
5. **Capital-allocation restraint was not kept.** "No major CapEx for next 2–3 years" (Nov-2020, Jun-2021, Aug-2022) and "INR1,500 crores of
   the war chest before we do anything" (May-2023) → corrugated acquisitions Dec-2022, BCTMP Rs 650 cr approved two months after the war-chest
   remark, Manipal, Radhesham, Borkar, Quadragen (JKP-13/25/36/52).
6. **Cost and growth calls in May-2024 both wrong:** raw-material cost "5% here or there" → "A significant increase in raw material cost"
   (AR25); "double digit plus" growth → +1.7% (FY25), +7% (FY26) (JKP-64/65).

**What was delivered:** operating promises about the existing mills — sales volume (7.6 → 7.76, 8.0 aspiration → 7.94 lakh t), new board
machine utilisation (80%+ year 1, 90% FY23, 100% by FY24), Sirpur 90% (FY23), plantation >40,000 acres a year (55,700 → 90,239),
debt repayment and the net-debt path FY22–FY25 (2,496 → 1,936 → net-debt ≤2,000 by Mar-23 met), and two downside warnings (FY24 margin below
FY23; "coming year is likely to be tougher"). Management is reliable on running mills and on direction; unreliable on dates, project costs,
new businesses and anything it projects upward.

## 4. What management stopped talking about
- **Corrugated-box numbers.** After the May-2023 targets were missed, the May-2024 call gave only "around 10%" and an analyst noted "this recent
  presentation also does not cover any our corrugated businesses" `[TR May-24 p.10]`. The box business is still not a reported segment.
- **The Rs 1,500 cr war chest** and the **20–25% "sustainable" margin** — not repeated after May-2023.
- **BCTMP economics.** "Something around 15%" return and "$100 to $150 per ton" saving `[TR May-24 p.8, p.11]` — not quantified in the Q1/Q2 FY27
  press releases after start-up (the Q2 FY27 release does not mention BCTMP).
- **The scheme projections** (FY26–FY29 revenue/EBITDA) — never referred to again after the FY26 EBITDA came in 18% short.
- **Everything, from June 2024: earnings calls stopped.**

## 5. Why the transcripts stop after May-2024
- BSE: 187 JKPAPER announcements from 01-May-2024 to 04-Dec-2026; the last "Analyst / Investor Meet" intimation is 16-May-2024 (outcome 22-May,
  transcript 27-May-2024). **None after that** — no calls, no analyst meets, no investor-meet intimations (`meta/ann_2024_2026.json` in the
  scratchpad, via `tools/bse_fetch.py`). jkpaper.com lists nothing after the May-2024 recording.
- **No filing or AR we read gives a reason.** What we can see: calls were already irregular (one a year in 2022–2024 after five in 2020–21;
  an analyst opened May-2024 with "thanks for organizing this call after some time" `[TR May-24 p.4]`), and the stop coincides with the
  downturn (FY25 PAT −64%); it was followed by the scheme that issued 7% new shares to promoters at a swap resting on projections later missed,
  two CS exits and an ID resignation. That is a pattern, not a proven motive.
- **Consequence:** there has been **no current guidance for 2.5 years**. This ledger scores 2018–2024 talk plus 2024–26 filings; it cannot tell
  us what management now expects for BCTMP savings, box margins or the RE project. Any FY27–FY28 view on JKPAPER rests on filings and our own
  estimates, not on management's word.

## 6. Credibility score: **2 / 5**
Scale (FEIN, by delivery on resolved promises, then adjusted for candour): 5 ≥ 85% · 4 = 70–85% · 3 = 50–70% · 2 = 30–50% · 1 < 30%.
- Strict delivery 43% (all rows) / 51% (unique promises); half-credit 54–60%; on-time 46% → between 2 and 3 on numbers alone.
- **Down to 2** for candour: public dates set ahead of internal targets (Nov-2020 admission), an AR saying "as per the schedule" on a project
  already slipping, AR vs call disagreeing on box utilisation (65% vs 55–60%), and the end of all calls since May-2024.
- **What would move it up:** BCTMP savings disclosed and near the $100–150/t claim; FY27 EBITDA near the scheme's Rs 1,497 cr; the RE project
  on time (Q3 FY28); calls resumed.
- **Use in the card:** treat management dates as +2–4 quarters, project costs as +20–40%, and packaging/new-business targets as upper bounds;
  operating volume and debt-repayment statements can be taken roughly at face value.

## 7. Gaps and confidence
- Aug-2017 transcript not obtained; FY19–FY22 ARs not read; 2018–21 outcomes partly from management's later statements (single-source rows
  are marked). Scheme projections taken from the live dive (not re-read). Debt rows use the May-2023 presentation (net) and screener (gross).
- Corrugated-box results are sums of AOC-1 subsidiary turnovers (may include inter-company sales); no segment exists.
- 4 rows unverifiable (standalone FY19 debt, Songadh line's own revenue/EBITDA, acquisition ROI, board-machine debottlenecking), 3 not yet due
  (BCTMP returns, FY27 scheme EBITDA, RE project Q3 FY28).
- Hand-check: all 76 quotes and all evidence snippets were found verbatim by `build_ledger.py`; every score was set by hand from the cited
  outcome. Record: memdb `analysis:jkpaper-promise-ledger-2017-2024`.
