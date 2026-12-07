# Black Box Ltd (NSE: BBOX; BSE 500463) — LIVE deep dive #15 (method test, protocol v1.5, stages 2→7; first Information Technology draw; agy read first again)

**Date:** 2026-12-07 (price date 07-Dec-2026) · **Analyst:** Claude (cloud) · **Status:** live (not practice). Its paper calls are scored.
**Purpose:** test the deep-dive method on a company **drawn at random**. This is test material (L9, L21), so there is **no buy/sell verdict**.
Outputs: decision card v1.5 and dated probabilistic calls, scored later against naive base rates.
**Roadmap:** stage 2 (filters) → 3 (signals) → 4 (deep dive) → 5 (valuation) → 6 (decision) → 7 (scoreboard). New in this dive:
(a) the first **Indian-listed holding company of a turned-around US business** (Black Box Corporation, bought out of distress in Jan-2019 by AGC Networks, Essar group), so ~61% of revenue is billed in the USA and the tax line runs on US loss carry-forwards;
(b) the second live name that has **already re-rated hard** (447 on 30-Mar-2026 → 1,046.65; 76.5x TTM vs own FY-end median ~35x), after PGIL — the card should treat it the same way;
(c) the first dive since dd11 where **agy read first** (L61 order restored): agy's blind second opinion and a blind promise ledger landed before this file was written.
It unlocks: an IT-services/infrastructure evidence line, a "tax on loss carry-forwards + recurring exceptionals + off-balance-sheet receivables" reading habit, and a 15th live card.
Research, not SEBI-registered advice.

> **Order kept (L61):** agy jobs `second-opinion-bbox-2026-12` (v1 failed: no output → requeued as `-v2`, Gemini 4 Neon High, 17.7 min) and
> `promises-bbox-2026-12` (Gemini 4 Neon High, 14.6 min) were queued at the draw. The v2 second opinion landed before Claude read any BBOX
> document, but **was not opened** until §§0-8 and §10 (scenarios, my P(3x), worksheet, card, calls) were written and committed. §9 scores it.
> **NSE:** reached from the cloud only through the repo's own `tools/nse_fetch.py` and `tools/detectors/fein_common.py`, unchanged, no workaround.
> **Blocked, recorded, not worked around:** `tools/valuation/consensus.py` (Yahoo quoteSummary) returned an error for BBOX.NS (and PGIL.NS) on 07-Dec-2026 → **no consensus** in this dive. `tools/news/news.py` was **not run** (open item §12).
> The Q2 FY27 results tables are image-only PDFs; they were read visually from rendered pages (no OCR tool installed).

Source tags:
- `[AR26 p.N]` Annual Report FY2025-26 (NSE `AR_30571_BBOX_2025_2026`, filed 24-Aug-2026). N = **printed** page (PDF page ≈ (N+6)/2; the AR is laid out as two-page spreads). `[AR25]` FY2024-25 AR (`AR_27658`, filed 25-Aug-2025).
- `[Q2R]` Q2 FY27 results (13-Nov-2026, with balance sheet and cash flow, limited review by MSKA), `[Q2PR]` press release, `[Q2IP]` investor presentation; `[CMD]` Capital Market Day deck (01-Jun-2026).
- `[TR mmm-yy p.N]` earnings-call transcripts (18 NSE filings, Nov-2022 → Nov-2026, incl. the 01-Jun-2026 Capital Market Day). p.N = PDF page incl. the cover letter.
- `[NSE ann]` Reg-30 filings 07-Dec-2024 → 07-Dec-2026 (201 listed; ~30 read): acquisitions (2S Brazil), allotments, RBI compounding order, PIT violation report, rumour clarification, volume-spurt replies, cessations, CRISIL.
- `[VOTES]` `tools/governance/votes.py` on the BSE voting results 2022-2026 (dissent net of promoter votes).
- `[SCR]` screener.in consolidated (07-Dec-2026). `[YH]` Yahoo v8 chart (BBOX.NS 10y daily; ^CRSLDX).
- `[BHAV]` NSE sec_bhavdata_full_07122026.csv (DATE1 07-Dec-2026); `[NSEIDX]` NSE ind_close_all_07122026.csv. `[EST]` = my estimate, method shown. `[unverified]` = single source.

Money in ₹ crore. Per-share figures post the 5:1 split (May-2022). **Two sources for the main lines:**
- FY26 revenue 6,321.85 / PAT 217.52 / EPS 12.78 basic (16.47 before exceptional) `[AR26 p.338]` = [SCR] 6,322 / 218 / 12.25 (screener EPS on year-end shares).
- Q2 FY27 PAT 72.68, H1 128.60 `[Q2R]` = [SCR] 73 and 56 + 73. Q2 revenue 1,936.30 `[Q2R]` = [SCR] 1,936.
- Price 1,046.65 `[BHAV]` = `[YH]` 1,046.65 = [SCR] 1,047. Shares 17.7599 cr `[Q2R note 7]` → mcap 18,588 = [SCR] 18,588.
- Nifty 500 07-Dec close 24,236.90 `[NSEIDX]` = `[YH ^CRSLDX]`; P/E 22.64 `[NSEIDX]`.
Single-source figures are marked; ratios are re-derived.

## 0. Selection (full log in `BBOX_selection/`)
- Prereg `BBOX_selection/prereg_selection.md` (copy of dd14's with seed **20261230**, Textiles added to the covered sectors, PGIL excluded, 07-Dec added to the bhavcopy list), sha256 `f85de54b…1ec2`, committed **e9e61b0 before the frame was built**.
- Frame: `sec_bhavdata_full_07122026.csv` (3,592 rows), DATE1 **07-Dec-2026**. 1,547 universe symbols, 1 unpriced, **811** in the ₹1,000-20,000 cr band.
- Draw: 11 sectors → **Information Technology** (36 eligible). Shuffled order starts BBOX, SONATSOFTW, ACCELYA, LATENTVIEW, INFOBEAN …
- **Walk #1 BBOX = subject, 0 skips.** (a) documents: 201 announcements, no scheme/delisting/IBC; 18 ARs incl. FY26; 18 transcript filings. (b) governance: "Change in Auditors" (May-2025) = internal auditor; statutory auditor converted to an LLP (Jan-2026); CRISIL upgrade BBB+ (Mar-2025), outlook Positive (Jun-2026). (c) pledge: API 0 rows. (d) PEAD: Q2 FY27 SUE +1.53 → quintile 5. (e) solvency: not red, 1 soft flag (dividends 17 > FCF 12 while debt rose), ICR 2.79x.
- Frame note: mcap 18,589 cr is near the top of the band; the industry map calls BBOX "Information Technology", but the business is IT **infrastructure** integration (cabling, network, data-centre build, managed services) — closer to an engineering contractor with services attached than to an Indian IT-services exporter.
- Disclosed at the draw: BBOX had appeared (MF stake rows only) in the MF-selling SHP pilot earlier on 07-Dec. Commits e9e61b0 (prereg), a35e712 (walk log, agy jobs queued).

## 0b. Rule zero: edge before depth
What could we know that the market does not? Little on the story: the AI data-centre build-out, the record backlog (US$1,044m, +88% YoY) and the FY27 guidance (+23-27% revenue) are told every quarter and are in the price — the stock went 447 → 1,078 (Jun-2026) → ~805 → 1,047, and rose **+15.0% on 07-Dec with no filing**. There is no consensus today (Yahoo error), so we cannot even compare against the street. Where careful reading can beat a story-driven market is again **quality of earnings**: (1) the ~10% tax rate is borrowed from US loss carry-forwards that management says run out in ~2 years; (2) "exceptional" severance has recurred every year since FY23; (3) CFO has been 35% of PAT over five years **with** a non-recourse receivables securitisation in place whose outstanding amount is not disclosed; (4) this management missed every original revenue guidance since FY24. None of these is a claimable mispricing; they are things to score.

## 1. S2 checklist (disqualifiers v3; every rule dated 07-Dec-2026)
| Rule | Status | Evidence |
|---|---|---|
| H1a fake cash | pass | Cash 609.65 vs borrowings 1,211.05 (Sep-2026) `[Q2R]`; FY26 interest on borrowings 55.45 vs other income 5.98 `[AR26 notes 25, 29]`. The cash sits with operating subsidiaries in 35+ countries; Mar-2026 cash includes ~₹213 cr of warrant money received that month; H1 FY27 term loans of ₹395 cr funded the 2S Brazil purchase (₹315 cr paid). |
| H1b implausible economics | pass | Gross margin ~30%, EBITDA 9.0-9.3%, PAT 3.4-3.8% `[Q2IP]` — normal for an infrastructure integrator. The margin step-up from 4.3% (FY23) to ~9% (FY26) came from offshoring to India delivery centres and cost cuts, matched by severance outflows each year. |
| H1c unverifiable profits | pass | MSKA & Associates LLP audits the consolidated statements (77 subsidiaries) **without** an "other auditors" reliance paragraph (one associate unaudited, immaterial); overseas subsidiaries report under local GAAP converted by group management — a KAM `[AR26 p.326-327]`. Contrast PGIL. |
| H2 auditor exit / modified opinion | pass | FY26 opinions unmodified. Emphasis of Matter on FEMA delays (import payments 29.37, export proceeds 6.73, other receipts 3.02 cr); audit trail not enabled at database level 01-Apr → 28-Sep-2025; books backed up outside India `[AR26 p.325-330]`. |
| H3 rating non-cooperation | pass | CRISIL BBB+ / Positive, A2 (17-Jun-2026) `[NSE ann]`. |
| H4 pump | pass | Main board; 6-month median ADV ~₹42.9 cr `[YH]`; NSE volume-spurt queries (28-Apr, 11/12-May-2026) answered "no undisclosed information"; rumour clarification 15-Feb-2026 (promoter sale denied). |
| H5 related-party leakage | pass (soft flag) | Sales to Essar group entities ~₹35 cr/yr (34.93 FY26), receivables 23.19 incl. Essar Constructions 6.59 unchanged two years `[AR26 p.410-412]`. The EDs (Anshuman Ruia of the promoter family — on an "office of profit" in the US subsidiary since 2023 — Sanjeev Verma, Deepak Bansal) draw nothing from the listed company; group KMP short-term pay **16.39 cr** (FY25 14.93), not split by person. |
| G1 pledge | clear | 0% (NSE pledge API 0 rows; SHP XBRL 30-Sep-2026 encumbrance flags false). Promoter Essar Telecom 69.95%. |
| G2 accounting trouble (5y) | watch | No restatement. **RBI compounding order 04-Nov-2026: ₹1.26 cr** for FEMA overseas-investment contraventions, disclosed 23-Nov (late); FEMA EoM; audit-trail gap; PIT-code violation by an AVP, Corporate Control & Consolidation (22-May-2026) `[NSE ann]`. |
| G3 dilution | watch | 92,65,215 warrants at ₹417 (Sep-2024) converted by Mar-2026 = ₹386.36 cr (~5.5%; promoter ₹200 cr). EGM 19-Jun-2026 approved a fund-raise of up to **₹2,500 cr (~13% of mcap)**, unused to date. 2023 capital-reduction scheme (accumulated losses). |
| G4 solvency | clear | solvency_screen FY26 not red, ICR 2.79x; 1 soft flag. |
| Q CFO/PAT | watch | FY22-FY26 CFO 95, 13, 129, −88, 84 vs PAT 73, 24, 138, 205, 218 [SCR] = **0.35x** over five years; H1 FY27 115.27 vs 128.60 `[Q2R]`. |
| Q negative FCF | watch | FCF FY25 −129, FY26 12 [SCR]; after lease payments (77-79 cr/yr) both negative. |
| Q other income | clear | 5.98 vs PBT 239.14 (2.5%); FX gain 13.31 sits inside PBT before exceptional `[AR26 p.338]`. |

## 2. Map (L1)
- **What it does:** designs, builds and runs IT infrastructure for enterprises and hyperscalers — structured cabling and network build, data-centre fit-out (power/cooling/cabling inside the hall), digital workplace, managed services and resale of hardware. "Purchase of stock-in-trade" (2,338) and "service charges" to subcontractors (807) are ~48% of revenue: it is a **project integrator**, not a software house `[AR26 p.338]`.
- **Where:** revenue FY26 by geography (before inter-segment): USA 3,966 (61%), India 432 (7%), others 2,053 (32%; Singapore, Brazil, Netherlands, Australia, Ireland, UK) `[AR26 p.388-389, note 24(c)]`; the AR's map says North America 65% of revenue. Delivery hubs in India (Pune, Chennai, Bengaluru, …) with ~4,000 employees; target ~7,000 by FY30 `[AR26 p.11-17]`.
- **Who pays:** large enterprises (the second-largest customer was "almost $100m" in FY25 `[TR Feb-25]`) and, increasingly, **hyperscalers**: data centre 17% of FY26 revenue → 20% in Q2 FY27 → ~30% guided for FY27 `[Q2IP; TR Nov-26]`. Government revenue fell **879 → 312** in FY26 `[AR26 p.388-389, note 24(d)]`.
- **Ownership history:** AGC Networks (Essar) bought the loss-making Black Box Corporation (US) in Jan-2019 and later renamed itself Black Box Ltd; FY19-FY20 losses, capital reduction 2023 (L53: pre-FY21 history is not comparable).
- **Orders:** backlog US$1,044m at Sep-2026 (+88% YoY), US$792m at Mar-2026 `[Q2IP p.5]`; H1 FY27 bookings US$637m. Large AI-campus projects run 24-36 months.
- **Acquisition:** 2S (Brazil) bought effective 1-May-2026 for ₹427.34 cr total, goodwill 568.23 (provisional PPA); added ~177 cr revenue in H1 `[Q2R; NSE ann 12-Feb/13-May-2026]`.
- **Targets:** FY27 revenue +23-27%, EBITDA +27-32%, PAT +38-50%; 10% EBITDA margin in Q4 FY27; data centre ~30%; exit backlog US$1.3-1.4bn. Longer term **US$2bn (~₹18,000 cr) by FY30** incl. ~₹6,000 cr from acquisitions — moved from FY29 to FY30 within a year `[CMD; Q2IP p.12-13; TR Feb-26 p.10]`.

## 3. Financials re-derived (L2) `[SCR; AR26; Q2R]`
| FY | Sales | OP | OPM | PAT | EPS | CFO | FCF | ROCE |
|---|---|---|---|---|---|---|---|---|
| FY18 (AGC only) | 733 | 33 | 4.5% | 15 | 1.05 | 52 | 41 | — |
| FY20 | 4,994 | 328 | 6.6% | −80 | −5.38 | 1,137 | 1,081 | — |
| FY21 | 4,674 | 364 | 7.8% | 78 | 4.80 | 303 | 285 | 58% |
| FY22 | 5,370 | 258 | 4.8% | 73 | 4.43 | 95 | 45 | 26% |
| FY23 | 6,288 | 273 | 4.3% | 24 | 1.41 | 13 | 32 | 20% |
| FY24 | 6,282 | 426 | 6.8% | 138 | 8.19 | 129 | 134 | 31% |
| FY25 | 5,967 | 538 | 9.0% | 205 | 12.09 | −88 | −129 | 30% |
| FY26 | 6,322 | 557 | 8.8% | 218 | 12.25 | 84 | 12 | 22% |
| TTM Sep-26 | 7,005 | 635 | 9.1% | 243 | 13.69 | — | — | — |

- **FY26 from the AR (p.338):** revenue 6,321.85 (+5.9%), other income 5.98, FX gain 13.31, PBT before exceptional 301.99, **exceptional 62.85** (severance 47.33, lease foreclosure 10.12, new labour codes 5.55); PBT 239.14; tax 21.62 (**9.0%**; current 22.05, deferred −0.43); PAT 217.52 (+6.2%). EPS 12.78 basic, 16.47 before exceptional. Company EBITDA ~570 (9.0%) `[TR Jun-26 p.6]`.
- **The tax line:** FY25 tax 7.08 on PBT 211.86 (3.3%), FY26 9.0%, H1 FY27 9.7%, **Q2 FY27 0.7%** (0.60 on 81.28). The AR's tax reconciliation shows "reversal of previous write-down of deferred tax asset" **72.47** (FY25 59.00); unrecognised DTA pool left **104.01** (FY25 146.74) `[AR26 note 33, p.392]`. CFO: "we acquired Black Box which was not doing well … we have those NOLs"; ~10% for ~two more years, then 18-20% `[TR Jun-26 p.42; TR Nov-25 p.10]`. **At a normal 19% tax FY26 PAT would be ~194, not 218.**
- **H1 FY27** `[Q2R]`: revenue 3,654.80 (+23%; ~+17% excluding 2S), Q2 1,936.30; PAT 128.60 (Q2 72.68); exceptional 31.41 (severance 25.20); CFO **115.27**; 2S purchase 315.46 paid; term loans 395.06 drawn.
- **Three EPS views (L44):** TTM reported 13.69 → **76.5x**; TTM before exceptional 17.5 → 59.9x (not used: the severance recurs every year); TTM core at a 19% tax ex FX gain ~12.3 → **85x**; normalised FY27E 16.6 (at the ~10% tax) → **63x**. Consensus: none (Yahoo error).
- **Balance sheet** `[Q2R]`: borrowings 826.95 (Mar-26) → 1,211.05 (Sep-26); cash 539.98 → 609.65; **goodwill 963.33**; equity 1,415.79; contract assets 562.37; receivables 907.58; lease liabilities ~340. Net debt (on book) ~287 (Mar) → ~601 (Sep) + ~115 deferred 2S consideration → 560 used (L45).
- **Cash conversion and the securitisation (the key line):** FY26 CFO 83.95 after receivables **+590.21** (debtor days 35 → 67 [SCR]); capex 69.06; lease payments 77.28 → FCF after leases ≈ −62. FY25 CFO −87.61. All this **with** a US/UK non-recourse receivables securitisation of up to **US$105m (₹862.72 cr)**, expiring 30-Sep-2028, whose **outstanding amount is not disclosed** `[AR26 note 50.6, p.427]`; "receivable against securitisation" 341.74 `[AR26 p.372]`; "other borrowing costs" 77.78 in finance costs are mostly its charges `[AR26 note 29, p.390]`. So reported CFO already benefits from selling receivables, and is still weak. H1 FY27: receivables −245 but contract assets +282 and other financial assets +113 `[Q2R]`.
- **Margin history:** FY22-FY23 ~4-5% while the US business was restructured; 6.8% FY24; ~9% FY25-FY26. Company EBITDA has not reached 10% in any quarter.

## 4. Unit economics, capex and returns (L3) — ROIIC two ways (L42)
1. **Group ROCE / incremental:** ROCE 30-31% FY24-FY25, 22% FY26 [SCR]; company "cumulative ROCE FY23-26 34%" `[CMD]` — flattered by negative working capital until FY24 (wc days −29 FY22 → +54 FY26 [SCR]). Incremental FY24 → FY26 [EST]: EBIT before exceptional 312 → 441 (+129 pre-tax, ~+105 at 19%) on capital employed up ~₹1,000-1,100 cr (equity 481 → 1,287 incl. ₹386 cr warrants; net debt up ~200) → **~10%**. Used ROIIC 15% (base), 10% (bear), 25% (bull).
2. **Per-project payback:** not computable — project margins and capital per project are not disclosed. What can be said: data-centre projects are large, multi-year and paid by milestones, so growth there ties up contract assets/receivables before it pays back (H1 FY27 contract assets +282).
- **Acquisitions:** 2S Brazil ₹427 cr for ~US$53m CY24 revenue (goodwill 568 > price: negative net assets acquired) — the "inorganic ₹6,000 cr" plan to FY30 implies ~₹4,000-6,000 cr of further deals, funded by the ₹2,500 cr approval plus debt [EST].
- **Capex:** light (69 cr FY26) plus leases (~77-105 cr/yr). The capital need is working capital and acquisitions, not plant.

## 5. Cost drivers (L4), ranked (FY26 consolidated, % of revenue 6,321.85) `[AR26 p.338]`; D&A 116.35 (1.8%)
1. **Employee benefits 2,240.95 (35.4%)** — US field engineers and India delivery; offshoring is the margin lever; severance (47 cr FY26) is its cost.
2. Hardware/materials: purchases 2,338.14 + materials 3.41 − inventory change 115.26 = **2,226 (35.2%)** — pass-through-like, low margin.
3. Subcontracted "service charges" **807.01 (12.8%)**.
4. Other expenses 490.87 (7.8%).
5. Finance costs **157.64 (2.5%)** incl. securitisation charges 77.78 — rises with receivables and the 2S loans (H1 FY27 97.67 annualises to ~195).
6. Tax ~10% now → ~19% from ~FY29: on base FY29 PBT ~610 that is ~₹55 cr of PAT (~₹3/share).
Sensitivity: 1 pp of EBITDA margin = ₹77 cr = ₹3.9/share after a 10% tax on FY27E revenue 7,700.

## 6. Governance, ownership, related parties (L5)
### 6.1 Contested approvals and whether they were used (L72 reading habit; L74: **not a score**) `[VOTES; NSE ann; AR26]`
| Date | Resolution | % against net of promoter votes | What it enables | Used within 12 months? |
|---|---|---|---|---|
| 16-Sep-2025 (AGM) | Re-appoint Deepak Bansal (ED & Global CFO) | **8.45%** (highest in 2022-2026) | CFO continues | Yes |
| 16-Sep-2026 (AGM) | Anshuman Ruia (promoter family ED) retires by rotation, re-appointed | 5.63% | Board seat | Yes |
| 26-Sep-2023 (AGM) | Anshuman Ruia to continue on an "office or place of profit" in Black Box (US subsidiary) | low (promoter interested; non-promoter base small) | Promoter-family pay outside the listed company | Yes — pay not disclosed per person |
| 26-Sep-2023 (AGM) | Fund-raise up to ₹1,500 cr | low | Equity raise | Used as the ₹386 cr warrant issue (Aug-2024 EGM, promoter interested, ~0% against) |
| 19-Jun-2026 (EGM) | Fund-raise up to ₹2,500 cr | low | QIP/other | **Not yet used** |
Reading: **no heavily contested item** (max 8.45%). Institutions own little (non-promoter institutional votes are a small base), so low dissent says little. The approval to watch is the unused ₹2,500 cr raise (kill criterion: a raise below ₹900/share).

### 6.2 Board, management, pay `[AR26]`
- Promoter: Essar Telecom Ltd 69.95% (0% pledged). EDs: Sanjeev Verma (WTD & CEO), Deepak Bansal (ED & Global CFO), Anshuman Ruia (ED, promoter family). Board chaired by an independent director `[AR26]`.
- **The listed company pays its EDs nothing**; group KMP short-term pay 16.39 cr (FY25 14.93) is paid by subsidiaries and not split by person — same pattern as PGIL (L-candidate, §11).
- Head of Sales GSI Americas ceased 30-Jun-2026 "due to internal reason" `[NSE ann 04-Jul-2026]`.
### 6.3 Related parties, legal, other
- Essar related-party sales ~35 cr/yr; Essar Constructions receivable 6.59 unchanged two years `[AR26 p.410-412]`.
- RBI compounding (₹1.26 cr) for FEMA overseas-investment contraventions across periods; disclosed 19 days after the order with a delay explanation `[NSE ann 23-Nov-2026]`.
- The +15% move on 07-Dec-2026 has no filing behind it (open item).

## 7. Override table (L7)
| Item | Decision | Why |
|---|---|---|
| Survival core-asset threat | not set | L40: no licence/lease/administered price is a core asset; the securitisation is a financing line. |
| Both-flags balance sheet (L39) | not triggered | Pledge 0%; ICR FY26 2.79x; TTM EBIT (635 − 131 = 504) / finance costs 182 = 2.8x incl. lease interest and securitisation charges. |
| L44 core EPS | done | 13.69 / 17.5 / ~12.3 / 16.6 (§3). |
| L68 basis | both normalised; tax basis differs | NOPAT margin 5.5% at a normal 19% tax; base EPS 16.6 at the ~10% NOL-assisted rate (stated in the worksheet notes). |
| L53 history | FY21-FY26 only | Pre-FY21 is AGC Networks / the acquisition years. |
| Card P(≤0.5x) anchoring warning | read, kept anchored | Model tail 36% is mainly a **valuation** tail (bear exit 18x from 63-77x), not company-specific distress evidence; the card's anchored 23.8% is accepted. Size is 0 either way. |
| L61 order | kept | agy read first; its output was opened only after §10 was committed. |
| Credibility | descriptive only (L71) | 0.43 strict. |

## 8. Promise credibility: **0.43 strict (6/14 resolved); descriptive only (L71)**
Ledger: `BBOX_promises/promises.csv` (25 rows, 10 transcripts + Q2 FY27 press release/deck, page-tagged), reading in `BBOX_promises/credibility.md`.
- **Original revenue guidance: 0/4** (">₹7,000 cr by FY24" `[TR Nov-22]` → 6,282; FY24 "7,000-7,500" → 6,282; FY25 "+5-10%" → −5%; FY26 "6,750-7,000" → 6,322). US$2bn re-dated FY29 → FY30.
- EBITDA in rupees 2/3 (met while revenue fell, via cost cuts); PAT 1/2; late-year revisions, backlog estimate and tax rate 3/3; margin %/severance "to normalize" 0/2.
- **agy promise ledger (`promises-bbox-2026-12`, Gemini 4 Neon High, 14.6 min, blind) — recall check:** agy was given only the 8 transcripts from Feb-2025 to Nov-2026 and extracted **199** statements. Of my 16 rows dated inside that window (PB-10…PB-25) it captured **16/16** (my 9 earlier rows, 2022-2024, were outside its documents). It found items I did not log, notably "next year's end, the exit margin should be upward of 10% for sure" (Sanjeev Verma, `[TR Jun-25 p.13]`, **verified in the transcript text**) — Q4 FY26 OPM was 9.7% [SCR], so another margin miss — and the FY25 revised revenue range 5,925-6,000 (met: 5,967). These are **not** added to the frozen card's score (it stays 0.43, n=14); with them it would be 7/16 = 0.44. agy over-extracts (199 rows incl. sub-targets, analyst-sourced items and repeats), so precision is lower than its recall.

## 9. agy comparison (L61 scoring): BLIND second opinion, scored 07-Dec-2026
`second-opinion-bbox-2026-12-v2` (Gemini 4 Neon High per MODEL.txt, 17.7 min; the output self-reports "effort 0.50 (Medium)" again — trust
MODEL.txt). Docs: FY25 + FY26 ARs and 4 transcripts (Feb-2026 → Nov-2026). Output: `research_notes/Antigravity/queue/second-opinion-bbox-2026-12-v2/second_opinion.md`.
Opened only **after** commits c849988 (write-up, my P(3x) 5%) and 2c4f894 (worksheet, card, calls). Every "new to us" item below was checked by me in the AR/transcript text (scratch copies of the NSE PDFs).

**P(3x in 5 yrs): agy 6% (range 5-8%) vs ours 5% (pre-written; worksheet 5.2%), base 21%.** This time agy's number matches its own arithmetic
(management's FY30 best case → ~₹1,350 cr FY31 PAT → 25-30x = 27-40% short of 3x before dilution). Close agreement; no change.

| agy point | vs this file |
|---|---|
| Revenue flat FY23-FY26, H1 FY27 inflection on AI data-centre orders + 2S; backlog US$504m → 792m → 1,044m | agreed (§2-3) |
| Tax 3.3% / 9.0% on DTA reversals 59.00 / 72.47; normalises to 18-20%; unrecognised pool 104.01 | agreed (§3) |
| Severance/lease foreclosure as "exceptional" every year; CFO: "another two or three quarters in FY27" | agreed (§3; PB-07). **Overstated** by agy: "every year since FY16" rests on a provision note about BBX's own restructuring in FY2016, before the 2019 acquisition `[AR26 note 20(c)]` |
| OCF FY24-FY26 125.79 vs EBITDA 1,529; securitisation US$105m to Sep-2028; retained securitisation receivable 341.74; charges 77.78 | agreed (§3, "the key line") |
| Valuation 85.5x FY26 PAT / 57-62x FY27E guidance | agreed (we use TTM 76.5x and normalised 63x — basis, not dispute) |
| ₹6,000 cr inorganic plan; D/E may go to 1:1 | agreed (§2, §4) |
| Promise check: FY26 PAT 217.52 vs revised 220-230 "MISSED"; backlog 792 vs "cross $800m" "narrowly missed" | **disputed on rule only** — our ledger counts within ±5% as delivered (PB-14, PB-15); agy is stricter |
| US = 65% of FY26 revenue | **disputed (minor):** 3,966.21 / 6,451.35 gross = 61.5% (62.7% of net revenue) `[AR26 p.388]`; the AR's map says 65% "North America" (incl. Canada) |
| **NEW: one customer = ₹1,143.86 cr (US$129.46m) = 18.1% of FY26 revenue, named in FY25 as Bank of America** | new to us — **VERIFIED** (`[AR26 note 37]`; AR25 note 37 names "a single external customer, Bank of America", ₹1,123.83 cr FY25, ₹1,091.26 cr FY24) |
| **NEW: FY26 growth all from hardware resale** — stock-in-trade revenue 2,116.02 → 2,667.06 (+26%), sale of services 3,830.01 → 3,622.97 (−5.4%) | new to us — **VERIFIED** `[AR26 note 24]` (FY25 comparatives restated by ±136.05 without a footnote — not checked) |
| **NEW: US revenue down two years** — 4,701.49 (FY24) → 4,187.56 → 3,966.21 | new to us — **VERIFIED** (AR25/AR26 note 37) |
| **NEW: entity profits** — Norstan Communications (US) PBT 363.02, tax **0.05**; Black Box Corporation (US holding) loss (446.75), net worth (3,598); **Black Box Network Services Singapore PBT 163.94, tax 0.00** (FY25 8.16), = 75.37% of group PAT; its auditor MGI N Rajan Associates | new to us — **VERIFIED** (AOC-1 / note 57, AR26 PDF p.219-226; CG report p.150). Reading: the ~0 tax sits in two entities; the Singapore jump (rev 243 → 558, PBT ×20) is unexplained in the AR |
| **NEW: credit terms widened** — receivables "generally settled in 45 to 90 days" (AR25) → "45 to 150 days" (AR26); payables 45-60 → 45-150; ECL allowance **135.05 → 98.94** while receivables doubled | new to us — **VERIFIED** `[AR26 notes 13, 23, 40]` |
| **NEW: supplier finance ₹96.23 cr** (vendor bill discounting) in other financial liabilities, terms **110-411 days** | new to us — **VERIFIED** `[AR26 note 18(a)]` |
| **NEW: cash-flow statement adds the whole FCTR (+90.16) to cash**: 213.76 + 223.69 + 90.16 = 527.61 | new to us — **VERIFIED** `[AR26 PDF p.175]`. Same family as PGIL's FCTR add-back (dd14): the operating/investing/financing lines are not cleanly translated, so FY26 CFO 83.95 has an unknown FX error |
| **NEW: Ethics & Compliance Committee dissolved 26-May-2026** ("scope overlaps the Audit Committee") | new to us — **VERIFIED** `[AR26 CG report p.139]` |
| **NEW: AGM 2026 raised authorised capital to 47,50,00,000 shares** (from 22.5 cr; issued 17.76 cr) | new to us — **VERIFIED** `[AR26 AGM notice p.93]`; with the ₹2,500 cr EGM approval, room for large dilution |
| **NEW: MSKA non-audit fees 3.51 cr (FY26) vs audit 2.06 cr**; FY25 NSE and BSE fines ₹2,59,600 each (44 days without enough independent directors) | new to us — **VERIFIED** (CG report fee table p.151; AR25 secretarial audit) |
| **NEW: other expenses** — miscellaneous 91.26 (FY25) / 82.15 (FY26) unexplained; inventory impairment 105.72 (FY25 54.59) | new to us — **VERIFIED** `[AR26 notes 12, 31]` |
| **NEW: TPS segment EBIT (45.26) / (32.72) / (15.84) FY24-FY26 vs "So, we are profitable" (TPS head, CMD)** | new to us — **VERIFIED** (note 37 p.404; `[TR Jun-26 p.25]`) |
| **NEW: CFO accepted an analyst's "36% OCF/EBITDA for H1 FY27 and FY26"** ("This ratio of 35%-36% what you are seeing…") vs audited FY26 83.95 / ~570 = 14.7% | new to us — **VERIFIED** `[TR Nov-26 p.10-11]` (the analyst's basis is unknown; the CFO did not correct it) |
| **NEW: Q2 FY27 transcript lists Deepak Bansal only as "Global Chief Financial Officer"** (no ED) | **VERIFIED** `[TR Nov-26 p.2]`; no Reg-30 resignation seen in our announcement list — open item |
| **NEW: GCC "double its workforce to 1,000" (AR25) vs 600 (AR26)**; US data-centre hiring 2,100 → ~1,000 in 9 months; 2S closed after the "by end of FY26" date | new promise rows — GCC **VERIFIED**; the others noted, not re-checked |
| Smaller items (tax-reconciliation sign, CARO income-tax dues 31.20 vs note 6.80, subsidiary counts 74/77, FY25 P&L vs SOCIE 0.48, ID meeting timing, director attendance, DMCC buyer unnamed, issue costs 13.65) | not verified (presentational/minor); left in agy's file |

**What agy added that matters:** (1) **customer concentration** — 18% of revenue from one bank, in the segment that is *not* the data-centre story; (2) the
**services business is shrinking** under the data-centre headline; (3) the **zero-tax profit is booked in Singapore and a US operating entity**, a
structure question for the tax-normalisation path; (4) **looser credit terms + lower ECL + supplier finance + securitisation** — four working-capital
levers, all disclosed but scattered; (5) the **FCTR cash reconciliation** (second dive running). None changes the frozen card (EV-gated at 1.09x).
Post-season notes for the card: soft flags +3 (customer concentration, working-capital levers, Ethics committee/authorised capital); the open call
`fy27-cfo-250cr-plus` is unaffected by definition (reported CFO).

## 10. Valuation, card and forward calls (L8)
**My P(3x in 5 yrs), written 07-Dec-2026 ~21:40 UTC BEFORE agy's second_opinion.md or facts.csv was opened and BEFORE the worksheet was run: 5%.**
Reason: from Rs 1,046.65 a 3x (Rs ~3,140) needs EPS ~16.6 (normalised FY27E) to reach ~80-90 by FY31-FY32 at a 35-40x exit — a ~35-40%/yr
EPS CAGR for five years while the tax rate roughly doubles (10% -> ~19%). Management's own US$2bn-by-FY30 aspiration at 10% EBITDA gives
EPS ~45-50, i.e. ~1.7-2x at 35-40x — and this management missed its revenue guidance in FY24, FY25 and FY26.

**Worksheet v1.4.1** (`tools/valuation/live/BBOX.json` → `BBOX_worksheet.md`). Scenarios written before running. Start: normalised FY27E revenue 7,700, EBITDA 9.3% (716), D&A 145, recurring severance ~45 treated as operating, NOPAT at 19% tax 5.5%; EPS 16.6 at the ~10% tax.
| | bear 35% | base 45% | bull 15% | blow-up 5% |
|---|---|---|---|---|
| Growth yr1 → yr10 | 6% → 5% | 18% → 8% | 28% → 10% | — |
| NOPAT margin yr10 | 4.5% | 6.0% | 7.0% | — |
| ROIIC | 10% | 15% | 25% | — |
| Exit P/E | 18 | 30 | 40 | 0.2x |
| EPS path yr1, yr2 | 16, 15 | 23, 27 | 27, 34 | — |
| DCF value/share | 127 | 260 | 588 | — |
| 5-yr multiple | 0.31x | 1.13x | 2.36x | 0.20x |
- Reverse DCF: no revenue CAGR in the tested range (−30% to +80%) produces the price at today's margin; it needs a **22.3% NOPAT margin** by year 10 on the base growth path (vs ~5.5%). **Base-case IRR 7.8%** < CoE 12.5%.
- Probability-weighted DCF 260 (−75%). P(≥2x) 14%, **P(≥3x) 5%** (= my pre-written 5%), P(≤0.5x) 36%, P(blow-up) 5%. **EV of the 5-yr multiple 0.99x**, median 0.82x, vs hurdle 1.76x.
- Exit-multiple bet: at DCF-consistent exits (13-18x) EV 0.46x; at the own median P/E (35.2x) 1.14x. Base and bull need the market to keep paying ~2.3x the DCF-consistent P/E — **this is a multiple bet** (L72 rule 3), on top of a tax-rate tailwind that reverses.

**Card v1.5** (`tools/decision/live/BBOX_card.md`; run exactly `python3 ../decision_card.py BBOX_card.json -o BBOX_card.md --calls BBOX_paper_calls.json`, no `--with-worksheet`, code unchanged): **size 0 — blocked by the EV gate: EV 1.09x anchored (raw 0.99x) vs hurdle 1.76x.** Anchored tails: P(blow-up) 10.2%, P(≤0.5x) 23.8% (warning: anchoring lowered a documented tail; read in §7). Survival clear (pledge 0, ICR 2.79x). Kelly f* 0. This is the 15th live zero (L73: read size 0 as "our inputs say not cheap").

**Forward calls (live; dated 07-Dec-2026, entry = 07-Dec close 1,046.65 [BHAV = YH]; memdb seed `memdb/seeds/2026-12-07_live_deepdive_15.json`; specs in `tools/scoreboard/specs.json`). NOT recommendations.**
| id (thesis:paper-call:BBOX:…) | Claim | P | Naive base | Resolves |
|---|---|---|---|---|
| q3fy27-net-profit-75cr-plus | Q3 FY27 consolidated net profit ≥ ₹75 cr (first reported) | 0.40 | 0.50 | Feb-2027 |
| fy27-net-profit-300cr-plus | FY27 consolidated net profit ≥ ₹300 cr (low end of PAT guidance, PB-21) | 0.30 | 0.50 | Jun-2027 |
| fy27-revenue-7776cr-plus | FY27 consolidated revenue ≥ ₹7,776 cr (low end of +23-27%, PB-20) | 0.45 | 0.50 | Jun-2027 |
| q4fy27-opm-10pct-plus | Q4 FY27 consolidated OPM ≥ 10.0% (screener basis; PB-23) | 0.40 | 0.50 | Jun-2027 |
| beats-nifty500-to-sep27 | Price beats Nifty 500 from 07-Dec-2026 (1,046.65 / 24,236.90) to 30-Sep-2027 | 0.40 | 0.50 | Oct-2027 |
| fy27-cfo-250cr-plus | FY27 consolidated CFO ≥ ₹250 cr | 0.45 | 0.50 | Jul-2027 |
| card-2026-12-07-5y-ge3x | 5-yr total-return multiple ≥ 3x | 0.052 | 0.213 | Dec-2031 |
| card-2026-12-07-5y-le0p5x | ≤ 0.5x | 0.363 (anchored 0.238) | 0.113 | Dec-2031 |
| card-2026-12-07-5y-blowup | blow-up | 0.05 (anchored 0.102) | 0.154 | Dec-2031 |
Reasoning: Q3 — last five quarters 56 / 50 / 65 / 56 / 73; H2 is seasonally stronger but severance and higher finance costs continue; slightly below a coin flip. FY27 PAT — H2 needs 172 (+50% YoY) after a 0/4 revenue-guidance record, though the profit line has been protected before (EBITDA in rupees 2/3). Revenue — H2 needs ~2,061/quarter vs 1,936 in Q2; the rupee (~95.5/US$) and 2S help; this management misses originals but hits late revisions. Q4 margin — Q4 FY26 already 9.7% on screener's basis; "exit above 10%" was promised for FY26 too and missed. Price — 76.5x TTM after +15% in one day with no news; slightly below a coin flip. CFO — H1 115; FY25-FY26 show working capital swings of ±₹300-600 cr. The base rates are naive (coin flips around guidance/run-rate), as for PGIL.

**Kill criteria and pre-mortem:** in the card (FY27 CFO < 50% of PAT or the securitisation line cut; FY27 revenue growth < 15%; auditor resignation/modified opinion/2S goodwill impairment; equity raise below ₹900/share).
Open idea not turned into a call (kept to 9): whether any of the ₹2,500 cr approval is used by Dec-2027.

## 11. What this run taught the method (lesson candidates)
- **Borrowed tax rates:** a ~10% group tax that comes from using written-down US deferred-tax assets (reversal 72.47 in FY26, pool left 104.01) is a **temporary** earnings boost; the L44 "core EPS" view should be taken at the normal rate. Here it moves the P/E from 63x to ~70x on FY27E and from 76.5x to 85x on TTM. Recorded as memdb `insight:nol-tax-and-undisclosed-securitisation` (single company). Close to L44 already, so **no new lesson** — a reading habit inside the three-EPS step.
- **Off-balance-sheet receivables:** for the second dive running (PGIL factoring, BBOX securitisation) reported CFO depends on how much of the receivables book was sold, and the amount outstanding is not disclosed. Two companies → still a habit, not a lesson: when a company says it sells receivables, read the CFO trend across years and the finance-cost line for "other borrowing costs".
- **Subsidiary-paid KMP pay** again (PGIL ~10.5 cr, BBOX 16.39 cr, not split by person) — an Indian holding of offshore operations can report "nil" ED pay at the listed company.
- **Promise ledger vs agy:** agy's blind ledger recalled 16/16 of my in-window rows and found a missed margin promise I had not logged — evidence for L61 (agy reads first).
- **agy's blind second opinion was the better reader on the notes** (customer concentration, entity-wise tax, credit-term change, supplier finance, FCTR in the cash reconciliation) — 17 new items verified, 1 overstated, 2 disputed (rule/minor). Its P(3x) matched ours (6% vs 5%). Second dive in a row where the whole FCTR is pushed through the cash-flow statement (PGIL: inside CFO; BBOX: in the cash reconciliation) → added to `insight:nol-tax-and-undisclosed-securitisation` as a check; two companies, still not a lesson.

## 12. Open items
- Run `tools/news/news.py --tickers BBOX` (not run); look for the cause of the +15% on 07-Dec-2026.
- Consensus: retry `tools/valuation/consensus.py` when Yahoo answers (blocked 07-Dec; not worked around).
- Q3 FY27 results (~Feb-2027): receivables + contract assets, CFO, severance, tax rate, backlog.
- FY27 AR (~Aug-2027): securitised amount (if disclosed), tax note (DTA pool left), 2S PPA/goodwill, KMP pay paid by subsidiaries.
- Use of the ₹2,500 cr fund-raise approval (price, size); authorised capital now 47.5 cr shares.
- Deepak Bansal shown only as "Global CFO" on the Nov-2026 transcript — check for an ED cessation filing.
- Singapore entity's 0-tax PBT 163.94 (×20 YoY) and the Bank of America share in FY27 (AR FY27).
- agy promise rows not in my ledger (FY26 exit margin >10%, missed) — add to the ledger at the next update; the card's frozen credibility stays 0.43.

## Sources
- NSE BBOX AR FY2025-26 (AR_30571, 24-Aug-2026) and FY2024-25 (AR_27658, 25-Aug-2025): https://nsearchives.nseindia.in/annual_reports/
- NSE filings (via `tools/nse_fetch.py`): Q2 FY27 outcome/press release/investor presentation (13-Nov-2026); Q1 FY27 outcome (12-Aug-2026); Capital Market Day deck (01-Jun-2026); 2S acquisition intimation (12-Feb-2026) and completion (13-May-2026); NSE reply letter (12-May-2026); clarification (15-Feb-2026); cessation (04-Jul-2026); RBI compounding disclosure (23-Nov-2026); PIT violation report (22-May-2026); CRISIL (17-Jun-2026); 18 call transcripts Nov-2022 → Nov-2026 (https://nsearchives.nseindia.in/corporate/BBOX_*).
- BSE voting results 2022-2026 (500463) via `tools/governance/votes.py`.
- https://www.screener.in/company/BBOX/consolidated/ (07-Dec-2026).
- Yahoo v8 chart BBOX.NS (10y daily) and ^CRSLDX — unofficial; Yahoo quoteSummary (consensus) failed 07-Dec-2026.
- NSE bhavcopy sec_bhavdata_full_07122026.csv; NSE ind_close_all_07122026.csv.
- agy: `research_notes/Antigravity/queue/second-opinion-bbox-2026-12-v2/`, `research_notes/Antigravity/queue/promises-bbox-2026-12/`.
- Selection: `research_notes/Deep dives/BBOX_selection/`.
