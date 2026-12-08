# Infosys Limited — Forward-Looking Management Promises Summary

This report summarizes all **258** forward-looking, measurable management promises, reaffirmed targets, dated milestones, and comparative expectations extracted into [promises.jsonl](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/promises.jsonl) across all eight Infosys transcripts under `./docs`.

---

## 1. Methodology & Classification Rules

- **Scope:** Extracted every forward-looking, measurable management commitment (guidance, revisions, targets, dated milestones, capacity/hiring, capex, margins, debt/cash, capital allocation, M&A/JV closures and impacts, deal ramp-up milestones, cost headwinds, and vertical outlooks), including **reaffirmed/referenced-back guidance** and **comparisons against a measurable base** (e.g., H2 vs. H1 seasonality, FY27 vs. FY26 vertical acceleration, vertical growth vs. company average, FY27 vs. FY26 wage-hike drag).
- **Exclusions:** Skipped purely historical statements (unless serving as the anchor for a forward commitment), vague qualitative statements without a number, date, or measurable base, historical client case studies, already-completed prior board director appointments, and external industry addressable-market (TAM) estimates (e.g., $300B–$400B AI TAM by 2030) where no company-specific numeric target was attached.
- **`call_date`:** Records the actual date the call/event took place; the corresponding stock-exchange filing filename, session (`Press Conference`, `Earnings Call`, `Investor AI Day`, `45th AGM`), page (`=== PAGE n ===`), and line numbers are cited in `page_or_line`.
- **`number_source` (`management` | `analyst`):** Set to `"analyst"` when an analyst, journalist, or shareholder first stated the specific figure, range, timing, or comparative base in that Q&A exchange (without management having stated it earlier in that call) and management confirmed or reaffirmed it; set to `"management"` otherwise.
- **`publicly_reported` (`yes` | `no`):** Set to `"yes"` for metrics regularly reported in Infosys financial statements, quarterly investor fact sheets, annual/ESG reports, or statutory exchange filings (CC revenue growth, vertical CC growth, operating margin, ETR, FCF conversion, dividends/buybacks/capital allocation policy, total headcount, attrition, utilization, onsite/offshore mix, technical subcontractor cost %, third-party service-delivery cost, debt/cash balance, statutory M&A/CEO dates, ESG Vision 2030, and AI services revenue % once regularly reported in Q1–Q2 FY27 results). Set to `"no"` for management-commentary-only or internal metrics (fresher/college graduate hiring targets, 6,000 Frontier Engineers/FDE target, inorganic bps contribution, acquisition margin drag bps, single-client revenue drags, deal-specific revenue contributions/ramp-ups, third-party *revenues*, labor-code annual 15 bps impact, wage-hike rollout months, FX/subcon sensitivities, and AI pipeline/compression metrics).

---

## 2. Per-Call Promise Counts Overview

| # | Call Date | Event | Source File | `promises.jsonl` Lines | Total Promises | `management` | `analyst` | `publicly_reported: yes` | `publicly_reported: no` |
|---|---|---|---|---|---:|---:|---:|---:|---:|
| 1 | 2025-07-23 | Q1 FY26 Press Conference & Earnings Call | `docs/INFY_TR_2025-07-28.txt` | L1–L27 | **27** | 27 | 0 | 18 | 9 |
| 2 | 2025-10-16 | Q2 FY26 Press Conference & Earnings Call | `docs/INFY_TR_2025-10-21.txt` | L28–L58 | **31** | 27 | 4 | 24 | 7 |
| 3 | 2026-01-14 | Q3 FY26 Press Conference & Earnings Call | `docs/INFY_TR_2026-01-19.txt` | L59–L87 | **29** | 27 | 2 | 17 | 12 |
| 4 | 2026-02-17 | Investor AI Day 2026 | `docs/INFY_TR_2026-02-24.txt` | L88–L97 | **10** | 10 | 0 | 4 | 6 |
| 5 | 2026-04-23 | Q4 FY26 Press Conference & Earnings Call | `docs/INFY_TR_2026-04-27.txt` | L98–L144 | **47** | 45 | 2 | 31 | 16 |
| 6 | 2026-06-23 | 45th Annual General Meeting (AGM) | `docs/INFY_TR_2026-06-30.txt` | L145–L165 | **21** | 21 | 0 | 18 | 3 |
| 7 | 2026-07-23 | Q1 FY27 Media Conference & Earnings Call | `docs/INFY_TR_2026-07-28.txt` | L166–L211 | **46** | 44 | 2 | 22 | 24 |
| 8 | 2026-10-23 | Q2 FY27 Media Conference & Earnings Call | `docs/INFY_TR_2026-10-28.txt` | L212–L258 | **47** | 42 | 5 | 18 | 29 |
| | | **Total (All 8 Transcripts)** | | **L1–L258** | **258** | **243** | **15** | **152** | **106** |

---

## 3. Cross-Call Guidance Evolution Snapshot

| Metric | Jul 23, 2025 (Q1 FY26) | Oct 16, 2025 (Q2 FY26) | Jan 14, 2026 (Q3 FY26) | Feb 17, 2026 (AI Day) | Apr 23, 2026 (Q4 FY26) | Jun 23, 2026 (45th AGM) | Jul 23, 2026 (Q1 FY27) | Oct 23, 2026 (Q2 FY27) |
|---|---|---|---|---|---|---|---|---|
| **FY26 CC Revenue Guidance** | 1%–3% (up from 0%–3%) | 2%–3% (ex-Telstra JV) | 3%–3.5% (ex-Telstra JV) | not in the documents | *Actual: 3.1% CC* | *Actual: 3.1% CC* | — | — |
| **FY27 CC Revenue Guidance** | — | — | FS & EURS accelerate (no overall guide) | FS & EURS stronger vs FY26 | 1.5%–3.5% (incl. ~25 bps Stratus; ex-Optimum/Versent) | 1.5%–3.5% (ex-Optimum) | 1.5%–3% (incl. ~1.7% Optimum+Stratus) | 1%–2% (incl. 1.8%–2% offshoring+client drag) |
| **Operating Margin Guidance** | 20%–22% (FY26) | 20%–22% (FY26) | 20%–22% (FY26) | Maintain guidance | 20%–22% (FY27) | 20%–22% (FY27) | 20%–22% (FY27) | 20%–22% (FY27) |
| **Effective Tax Rate (ETR)** | 29%–30% (FY26) | not in the documents | not in the documents | not in the documents | 29%–30% (FY27) | not in the documents | 29%–30% (FY27) | 29%–30% (FY27) |
| **FCF Conversion** | >100% of net profit (FY26) | not in the documents | not in the documents | not in the documents | not in the documents | not in the documents | not in the documents | not in the documents |
| **Fresher / Campus Hiring** | Unchanged from start of year | Close to 20,000 (FY26) | 20,000 (FY26); ~20,000 range (FY27) | 20,000 (FY26) & 20,000 (FY27) | At least / ~20,000 (FY27) | Similar / higher than 20,000 (FY27) | 20,000 (FY27) | ~20,000 / 20,000+ (FY27) |
| **Capex Guidance** | not in the documents | not in the documents | not in the documents | not in the documents | not in the documents | not in the documents | No data center capex | not in the documents |

---

## 4. Detailed Per-Call Analysis

### Call 1: July 23, 2025 — Q1 FY26 Press Conference & Earnings Call
- **Source File:** [docs/INFY_TR_2025-07-28.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2025-07-28.txt) (filed July 28, 2025)
- **Promise Count:** **27** (`management`: 27, `analyst`: 0 | `publicly_reported: yes`: 18, `no`: 9)

#### Top 3 Most Important Promises
1. **FY26 Constant Currency Revenue Growth Guidance Raised at Lower End to 1%–3% (from 0%–3%):** Salil Parekh and Jayesh Sanghrajka narrowed and upgraded FY26 CC growth guidance to **1%–3%** (*Press Conference, Page 3, Lines 109–110; Earnings Call, Page 19, Lines 770–772; Page 22, Lines 902–903*). Embedded assumptions include **~40 bps** full-year inorganic contribution from in-tech (3.5 incremental months), MRE, and The Missing Link (11 months) (*Page 4, Lines 161–162; Page 38, Lines 1591–1593*), lower third-party revenues than FY25 (*Page 22, Lines 903–904*), and **H1 FY26 stronger than H2 FY26** (*Page 21, Lines 850–851*).
2. **FY26 Operating Margin Guidance Maintained at 20%–22% with Expansion Aspiration:** Management reaffirmed the **20%–22%** FY26 operating margin range (*Page 3, Lines 110–111; Page 19, Line 772; Page 22, Line 905*) and CFO Jayesh Sanghrajka explicitly stated an aspiration to **increase margins from current levels** (Q1 20.8% / FY25 21.1% base), aided by Project Maximus and reducing third-party costs despite full-year compensation and upfront large-deal transition headwinds (*Page 13, Lines 562–566; Pages 33–34, Lines 1386–1396*).
3. **FY26 Free Cash Flow Conversion >100% of Net Profit & ETR of 29%–30%:** Jayesh Sanghrajka guided FY26 free cash flows to remain **above 100% of net profit** (*Page 20, Line 809*; reaffirmed in Q&A on *Page 32, Lines 1324–1327* even with vendor consolidation/GCC deals) and guided FY26 effective tax rate (ETR) to **29%–30%** (*Page 21, Lines 843–844*).

#### Reaffirmed / Referenced-Back Guidance & Measurable Base Comparisons
- **H1 vs. H2 seasonality:** Reaffirmed *"stronger H1 compared to H2 on account of normal seasonality, as highlighted earlier"* (*Page 21, Lines 850–851; Page 23, Lines 937–941; Page 28, Lines 1137–1139; Page 31, Lines 1262–1265*).
- **Third-party reduction vs. FY25:** Reaffirmed *"continues to assume a reduction in third-party revenues versus FY25"* (*Page 22, Lines 903–904; Page 25, Lines 1021–1024; Page 26, Lines 1050–1052*).
- **Hiring plan & peak 85% utilization:** Reaffirmed continuing hiring *"in line with what we have announced at the beginning of the year"* and noted any further volume growth from peak ~85% utilization requires additional headcount (*Page 5, Lines 205–207; Page 6, Lines 236–237; Page 9, Lines 388–389; Page 14, Lines 601–602; Page 39, Lines 1618–1620*).
- **Not in the documents:** Explicit capex guidance, debt targets, dividend/buyback payout guidance, and next wage hike timing are `not in the documents`.

---

### Call 2: October 16, 2025 — Q2 FY26 Press Conference & Earnings Call
- **Source File:** [docs/INFY_TR_2025-10-21.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2025-10-21.txt) (filed October 21, 2025)
- **Promise Count:** **31** (`management`: 27, `analyst`: 4 | `publicly_reported: yes`: 24, `no`: 7)

#### Top 3 Most Important Promises
1. **FY26 Constant Currency Revenue Growth Guidance Narrowed Upward to 2%–3% (Ex-Telstra/Versent JV):** Management raised the lower end of FY26 CC revenue growth from 1%–3% to **2%–3%** (*Press Conference, Page 3, Lines 104–106; Earnings Call, Page 19, Lines 803–804; Page 23, Lines 944–945*), explicitly excluding any revenue from the pending Telstra/Versent JV (*Page 9, Lines 376–379; Page 23, Lines 944–945; Page 35, Lines 1487–1491*) and incorporating normal H2 seasonal softness vs. H1 (*Page 4, Lines 142–143; Page 22, Lines 938–939*).
2. **INR 18,000 Crore Share Buyback (Completing Q3 FY26), Rs. 23 Interim Dividend (+9.5% YoY), & 85% FCF Return Policy:** Management reaffirmed its 5-year **85% FCF capital return policy** (*Page 14, Lines 569–572*), confirmed execution of the **INR 18,000 crore** tender-route share buyback at **INR 1,800/share** expected to complete in **Q3 FY26** subject to shareholder approval (*Page 14, Lines 580–582; Page 21, Lines 880–882*), and announced a Board-approved **Rs. 23/share** interim dividend (+9.5% YoY) (*Page 21, Line 884*).
3. **FY26 Operating Margin Guidance Reaffirmed at 20%–22%, Fresher Hiring On Track for ~20,000, & Versent JV / NHS Deal Milestones:** Reaffirmed **20%–22%** FY26 operating margin guidance (*Page 3, Lines 106–107; Page 19, Lines 804–805; Page 23, Lines 945–946*), **close to 20,000** FY26 fresher hires (12,000+ already hired in H1) (*Page 7, Lines 270–273*), expected **FY26 closure** of the Telstra/Versent JV (~AUD 210 mn prior-year revenue base) (*Page 23, Lines 944–945; Page 35, Lines 1487–1491*), and **FY26 ramp-up** of the **100% net new $1.6 bn U.K. NHS mega deal** (*Page 37, Lines 1553–1554*).

#### Reaffirmed / Referenced-Back Guidance, Comparisons & Analyst-Initiated Items
- **Measurable base comparisons:** H2 FY26 revenue and margins seasonally softer than H1 (*Page 4, Lines 142–143; Page 9, Lines 358–360; Page 22, Lines 938–939; Page 37, Lines 1541–1543*); subcontractor costs not expected to rise significantly above **8.5%** (*Page 30, Lines 1242–1243*); FY26 furloughs not significantly different from FY25 (*Page 36, Line 1503*); 85% utilization within comfort range (*Page 20, Line 838*); 0 additional bps incremental inorganic revenue in Q3–Q4 (*Page 10, Lines 390–391*).
- **Analyst-initiated confirmations (`number_source: "analyst"`):** Higher offshore mix over time / beyond FY26 (*Page 29, Lines 1214–1216; Page 31, Lines 1303–1306*); U.K. NHS $1.6 bn deal ramping up in FY26 (*Page 37, Lines 1553–1554*); no unusual Q3 seasonal jump in third-party items off H1's 7.4% vs. FY25's 8.2% (*Page 37, Lines 1570–1572*).
- **Not in the documents:** Capex guidance, ETR guidance, FCF conversion guidance, and debt targets are `not in the documents`.

---

### Call 3: January 14, 2026 — Q3 FY26 Press Conference & Earnings Call
- **Source File:** [docs/INFY_TR_2026-01-19.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2026-01-19.txt) (filed January 19, 2026)
- **Promise Count:** **29** (`management`: 27, `analyst`: 2 | `publicly_reported: yes`: 17, `no`: 12)

#### Top 3 Most Important Promises
1. **FY26 Constant Currency Revenue Growth Guidance Upgraded to 3%–3.5% (Ex-Telstra JV):** Management raised full-year FY26 CC revenue growth guidance to **3%–3.5%** (still excluding Telstra/Versent JV pending regulatory approval) (*Press Conference, Page 4, Lines 140–142; Earnings Call, Page 21, Lines 869–871; Page 24, Lines 1009–1011*), while maintaining **20%–22%** FY26 operating margin guidance (*Page 4, Lines 142–143; Page 21, Line 871; Page 24, Lines 1011–1012*).
2. **FY27 Growth Acceleration Forecast in Financial Services & EURS (Plus Q4 Exit Tailwind):** While explicitly declining to guide overall FY27 growth (*Page 25, Lines 1047–1053*), both CEO and CFO committed that **Financial Services** and **Energy, Utilities, Resources & Services (EURS)** will **accelerate / deliver better growth in FY27 over FY26** (*Page 13, Lines 527–530; Pages 20–21, Lines 860–866; Page 23, Lines 972–974 & 986–987; Page 37, Lines 1576–1578; Page 39, Lines 1664–1666*), and confirmed analyst math that a stronger Q4 FY26 exit rate provides a FY27 tailwind (*Page 34, Lines 1456–1461*).
3. **Ongoing ~15 bps Annual India Labor Code Margin Headwind (No Further One-Offs), ~20,000 FY26/FY27 Campus Hiring, & Dated Milestones:** CFO guided **~15 bps** ongoing annual margin headwind from the new India labor/wage codes with **no further one-off exceptional charges** expected barring regulatory changes (*Page 9, Lines 389–390; Page 17, Lines 713–715; Page 32, Lines 1349–1352*). Management reaffirmed finishing **20,000** campus hires in FY26 (18,000 onboarded) and continuing in that **~20,000 range in FY27** (*Page 5, Lines 198–200; Page 14, Lines 592–596*), confirmed current large contracts (Daimler query) are valid through **December 2026** (*Page 33, Lines 1402–1403*), and scheduled an **Investor AI Day later in Q4 FY26** (*Page 4, Lines 137–138; Page 20, Lines 857–858*) and FY27/CY26 budget guidance for **April 2026** (*Page 6, Line 229; Page 38, Lines 1639–1640*).

#### Reaffirmed / Referenced-Back Guidance, Comparisons & Analyst-Initiated Items
- **Reaffirmed guidance:** FY26 third-party cost/revenue lower than FY25 (*Page 26, Lines 1106–1111; Page 36, Lines 1525–1531*); lower working/calendar days seasonal headwind in Q4 FY26 (*Page 25, Lines 1061–1064*).
- **Analyst-initiated confirmations (`number_source: "analyst"`):** Zero further one-off exceptional labor-code charges from Q4 FY26 onward (*Page 32, Lines 1349–1351*); stronger Q4 FY26 exit rate providing a FY27 tailwind vs. FY25 exit (*Page 34, Lines 1456–1461*).
- **Not in the documents:** Capex guidance, ETR guidance, FCF conversion guidance, debt targets, and next wage hike timing are `not in the documents`.

---

### Call 4: February 17, 2026 — Investor AI Day 2026
- **Source File:** [docs/INFY_TR_2026-02-24.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2026-02-24.txt) (filed February 24, 2026)
- **Promise Count:** **10** (`management`: 10, `analyst`: 0 | `publicly_reported: yes`: 4, `no`: 6)

#### Top 3 Most Important Promises
1. **Maintain Operating Margin Guidance & Self-Fund All AI Investments via Project Maximus:** Both Salil Parekh and Jayesh Sanghrajka committed to **maintaining operating margin guidance** into future periods and ensuring **all AI, partnership, S&M, and training investments are funded/absorbed within operating margin guidance** using savings from the margin program (*Investor AI Day Q&A, Page 56, Lines 2196–2198; Page 57, Lines 2217–2218*).
2. **20,000 College Graduates in FY26 (Through March) & 20,000 Planned for FY27 + Continued Net Headcount Growth:** Salil Parekh confirmed **20,000** college graduate hires through **March 2026** and a formal plan to recruit **20,000** college graduates in **FY27** (*Page 12, Lines 484–486*), alongside expected **continued net headcount increases in coming quarters** building on ~13,000 net additions in 9M FY26 (*Page 64, Lines 2530–2532*). CHRO Shaji Mathew also cited active specialized fresher recruiting at **up to INR 21 lakh p.a.** (*Page 45, Lines 1735–1737*).
3. **2026 Retail Loyalty AI Penetration (70%), Net AI Expansion > Compression, & FY27 Vertical Strength:** Retail Head Ambeshwar Nath committed that **as of 2026, 70% of all retail loyalty programs Infosys engages in will have an AI component** (*Page 39, Lines 1506–1507*). Salil Parekh declined to quantify AI compression externally but stated **AI expansion looks larger than AI compression** (*Page 53, Lines 2069–2070*), reaffirmed **stronger FY27 growth vs. FY26 in Financial Services and Energy & Utilities** (*Page 56, Lines 2170–2172*), and stated that equitable outcome-based AI value-sharing pricing uplift is **not expected in the coming year (FY27)** (*Page 61, Lines 2393–2395*).

#### Reaffirmed / Referenced-Back Guidance & Exclusions
- **Talent enablement:** Balakrishna D.R. stated intent to enable all employees on AI in daily work above the current **90%** trained developer base (never reaching 100% due to continuous new hiring) (*Page 21, Lines 863–865*).
- **Excluded as non-promises:** External $300B–$400B AI TAM by 2030 and client case-study metrics (e.g., Citizens Bank $450M target, BP, Hertz, Rolls-Royce, Ralph Lauren, Posti, Microsoft, Danske Bank).
- **Not in the documents:** Explicit FY26/FY27 numeric revenue guidance updates, capex, ETR, FCF, debt, and dividend/buyback targets are `not in the documents`.

---

### Call 5: April 23, 2026 — Q4 FY26 Press Conference & Earnings Call
- **Source File:** [docs/INFY_TR_2026-04-27.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2026-04-27.txt) (filed April 27, 2026)
- **Promise Count:** **47** (`management`: 45, `analyst`: 2 | `publicly_reported: yes`: 31, `no`: 16)

#### Top 3 Most Important Promises
1. **Initial FY27 Constant Currency Revenue Growth Guidance of 1.5%–3.5% with Quantified Building Blocks:** Management initiated FY27 CC revenue growth guidance at **1.5%–3.5%** (*Press Conference, Page 4, Lines 143–144; Earnings Call, Page 27, Lines 1158–1159; Page 31, Line 1310*), baking in **~25 bps** from closed acquisition Stratus while excluding unclosed Optimum Healthcare and Versent JV (*Page 7, Lines 253–261; Page 31, Lines 1310–1313*; Salil confirmed analyst math of **~200–225 bps** full-year annualized contribution for all three on *Page 23, Lines 975–976*), a **0.75%–1%** headwind from a European manufacturing client winding down toward year-end (*Page 14, Lines 559–563; Page 31, Lines 1314–1317; Page 39, Lines 1674–1677*), and a **0.75%–1% (~70 bps)** reduction in onsite mix (40–50 bps already visible in FY26 exit) (*Page 31, Line 1318; Page 37, Lines 1569–1574; Page 39, Lines 1679–1681*), with **H1 stronger than H2** (*Page 27, Lines 1160–1161*) and **FY27 acceleration in Financial Services and EURS** (*Page 4, Lines 144–145; Page 27, Lines 1159–1160; Page 30, Lines 1270–1272 & 1285–1286*).
2. **Initial FY27 Operating Margin Guidance of 20%–22% & ~60–70 bps (~0.7%) M&A Margin Headwind:** Management guided FY27 operating margins to **20%–22%** (*Page 4, Lines 145–146; Page 27, Line 1161; Page 31, Lines 1321–1322*) while quantifying an expected **60–70 bps (~0.7% full-year annualized post-closure)** margin drag from Optimum Healthcare, Stratus, and Versent (*Page 9, Lines 358–359; Page 31, Lines 1324–1325*) and reiterating a medium-to-long-term endeavor to **improve margins** above FY26's 21% (*Page 9, Lines 360–361*).
3. **Final Dividend INR 25/Share (Total FY26 INR 48, +11.6% YoY), FY27 ETR of 29%–30%, ≥20,000 Freshers, & Flat Third-Party/Subcon Costs:** Board proposed a **INR 25/share** final dividend (*Page 30, Lines 1259–1261*); CFO guided FY27 ETR to **29%–30%** (*Page 29, Line 1254*), FY27 third-party costs to **remain similar to FY26** (*Page 31, Lines 1318–1319; Page 46, Line 1971*), and subcontractors to show **no significant near-term change** (potential medium-term decline) (*Page 35, Lines 1510–1512*); management targeted **at least / ~20,000** FY27 fresher hires with **no going-in plan for year-end headcount to decline YoY** (*Page 8, Lines 294–296; Page 29, Lines 1221–1223; Page 35, Lines 1492–1500*).

#### Reaffirmed / Referenced-Back Guidance, Comparisons & Analyst-Initiated Items
- **Measurable comparisons & dated milestones:** Growth drivers exceed AI compression yielding positive net FY27 growth (*Page 13, Lines 538–540; Page 20, Lines 862–864*); like-for-like FY27 growth higher than headline 1.5%–3.5% (*Page 46, Lines 1989–1990*); pending Optimum/Versent deals expected to close in **a week to two months** (*Page 23, Lines 970–973*); India GCC leadership event scheduled for **April 24, 2026** (*Pages 17–18, Lines 731–737*).
- **Analyst-initiated confirmations (`number_source: "analyst"`):** Full-year annualized inorganic revenue contribution of **~200–225 bps** across the three FY26 deals (*Page 23, Lines 975–976*); AI projects generally carrying **better pricing and better margins** than regular core projects (*Page 37, Lines 1588–1589*).
- **Not in the documents:** Capex guidance, FCF conversion guidance, debt targets, explicit 85% capital-return figure, and FY27 wage-hike timing are `not in the documents`.

---

### Call 6: June 23, 2026 — 45th Annual General Meeting (AGM)
- **Source File:** [docs/INFY_TR_2026-06-30.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2026-06-30.txt) (filed June 30, 2026)
- **Promise Count:** **21** (`management`: 21, `analyst`: 0 | `publicly_reported: yes`: 18, `no`: 3)

#### Top 3 Most Important Promises
1. **Reaffirmed FY27 Revenue Guidance (1.5%–3.5%, Ex-Optimum) & Operating Margin Guidance (20%–22%) + Medium-Term Margin Expansion:** Both Salil Parekh and Jayesh Sanghrajka reaffirmed FY27 revenue growth guidance of **1.5%–3.5%** — with Jayesh clarifying it **excludes the Optimum Healthcare acquisition completed in Q1 FY27** (*45th AGM Q&A, Page 43, Lines 1938–1940; Page 45, Lines 2041–2043*) — and reaffirmed **20%–22%** FY27 operating margin guidance (*Page 45, Lines 2016–2017 & 2041–2043*), while Salil reiterated the medium-term endeavor to **improve margins above current levels (21% FY26 base)** (*Page 45, Lines 2017–2019*).
2. **Unchanged 5-Year Capital Allocation Policy (85% FCF Return Through FY29, 15% FCF for M&A, Progressive Annual DPS Growth, ₹25 Final Dividend, & Debt-Free Balance Sheet):** Management committed to **no change** in its FY25–FY29 capital allocation policy for the remaining **3 years (FY27–FY29)**, returning **85% of FCF cumulatively** (already 82.1% over 2 years, with FY26 total payout at **113.9% of FCF** including AGM Resolution #2's **₹25/share** final dividend), **progressively increasing annual DPS**, keeping **15% of FCF available for strategic acquisitions**, and continuing to maintain a **debt-free, liquid balance sheet** (*Page 8, Lines 307–311; Page 12, Lines 470–475; Page 15, Lines 649–651; Page 46, Lines 2081–2086; Page 48, Lines 2178–2182*).
3. **FY27 Fresher Hiring at/above 20,000, FS/EURS FY27 Acceleration, Telstra/Versent 75% Stake JV, & ESG Vision 2030:** Salil Parekh committed to a **FY27 college graduate hiring plan similar to/higher than FY26's 20,000** (*Pages 49–50, Lines 2232–2236*), reaffirmed **FY27 growth acceleration in Financial Services and EURS** (*Page 48, Lines 2172–2174*), and targeted keeping attrition low around FY26's **12.6%** (*Page 49, Lines 2209–2211*). Nandan Nilekani confirmed the definitive agreement to form the **Telstra JV acquiring a 75% stake in Versent Group** (*Page 10, Lines 389–392*) and ongoing execution of **ESG Vision 2030** (*Page 10, Lines 399–401; Page 43, Lines 1912–1913*).

#### Reaffirmed / Referenced-Back Guidance & Comparisons
- **AI services growth vs. company average:** Reconfirmed ~5.5% (~$1B annualized Q3 FY26) AI services revenue growing at a fast pace and **faster than company average** (*Page 13, Lines 530–533; Page 46, Lines 2067–2069*).
- **Not in the documents:** Capex guidance, ETR guidance, FCF conversion target, wage-hike dates, and CEO succession announcement (shareholder asked about Salil's tenure renewal, not answered in AGM) are `not in the documents`.

---

### Call 7: July 23, 2026 — Q1 FY27 Media Conference & Earnings Call
- **Source File:** [docs/INFY_TR_2026-07-28.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2026-07-28.txt) (filed July 28, 2026)
- **Promise Count:** **46** (`management`: 44, `analyst`: 2 | `publicly_reported: yes`: 22, `no`: 24)

#### Top 3 Most Important Promises
1. **FY27 Revenue Growth Guidance Cut at Upper End to 1.5%–3.0% CC (Now Including ~1.7% M&A, ~0.8% Like-to-Like Midpoint):** Management reduced the top end of FY27 CC growth guidance from 1.5%–3.5% to **1.5%–3%** (*Press Conference, Page 6, Lines 190–192; Earnings Call, Page 29, Lines 1187–1189; Page 33, Lines 1328–1329*), incorporating **~1.7%** from Optimum Healthcare and Stratus (*Page 33, Lines 1331–1332*), **slightly over 1%** drag from the European manufacturing client (upgraded from 0.75%–1%, with an additional Q4 hit as a deal closes in **December 2026**) (*Page 17, Lines 705–708; Page 33, Lines 1333–1335; Pages 34–35, Lines 1410–1417*), and **0.75%–1%** drag from offshoring (*Page 31, Lines 1252–1253; Page 33, Line 1336*). CFO confirmed analyst math of **~0.8%** like-to-like organic midpoint excluding incremental acquisitions (*Page 34, Line 1389*).
2. **Dated CEO Succession & Transition Schedule (Ashiss Dash Succeeding Salil Parekh):** Chairman Nandan Nilekani announced Salil Parekh's term ends **March 31, 2027**, and internal 31-year veteran **Ashiss Dash** will take over as CEO on **April 1, 2027**, after relocating from L.A. to India for **2–3 months** of CEO coaching and spending **6 months** (starting **October 1, 2026**) as Salil's mentee (*Press Conference, Page 4, Lines 121–132; Earnings Call, Page 27, Lines 1099–1101; Page 28, Lines 1117–1121*).
3. **Reaffirmed FY27 Operating Margin Guidance (20%–22%), Two-Stage Wage Hikes (Oct 2026 / Jan 2027), 50 bps M&A Margin Drag, 6,000 Frontier Engineers, & Zero Data-Center Capex:** Management maintained **20%–22%** FY27 operating margin guidance (*Page 6, Lines 192–193; Page 29, Lines 1189–1190; Page 33, Line 1351*) and **29%–30%** ETR (*Page 31, Line 1263*), announced phased wage hikes in **October 2026** (most employees) and **January 2027** (senior employees) with a **lower relative YoY margin impact in FY27 vs. FY26** (*Page 12, Lines 478–484; Page 31, Lines 1259–1261; Page 45, Lines 1868–1875*), quantified **50 bps** FY27 acquisition margin drag (*Page 33, Lines 1351–1354; Page 45, Lines 1875–1876*), set a multi-year target of **6,000 Frontier Engineers** (*Page 5, Lines 178–179; Page 29, Lines 1174–1175; Pages 42–43, Lines 1765–1773*) alongside **20,000** FY27 college graduates (*Page 18, Lines 739–741; Page 46, Lines 1910–1911*), and confirmed a Board-reviewed decision **not to deploy balance-sheet capital into AI data centers** (*Page 13, Lines 524–526*).

#### Reaffirmed / Referenced-Back Guidance, Comparisons & Analyst-Initiated Items
- **Measurable comparisons & sensitivities:** Financial Services and EURS expected to grow **higher than company average** in FY27 (*Page 14, Lines 579–583; Page 15, Lines 611–612; Page 33, Lines 1340–1341*); normal H2 vs. H1 seasonality (*Page 8, Lines 294–295*); AI pipeline larger than 8% revenue share and AI share expanding above 8.2% (*Page 7, Lines 247–249; Page 41, Lines 1683–1685*); **15–17 bps** operating margin tailwind per 1% INR depreciation (*Page 18, Lines 749–753*).
- **Analyst-initiated confirmations (`number_source: "analyst"`):** ~0.8% like-to-like FY27 organic midpoint (*Page 34, Line 1389*); **zero sequential Q2 follow-through** from the Q1 terminated EURS client program (*Page 41, Line 1711*).
- **Not in the documents:** FY27 FCF conversion target, third-party cost guidance, and numerical capex budget are `not in the documents`.

---

### Call 8: October 23, 2026 — Q2 FY27 Media Conference & Earnings Call
- **Source File:** [docs/INFY_TR_2026-10-28.txt](file:///home/aditya/Desktop/money/agy-work/q/jf77edf6148/docs/INFY_TR_2026-10-28.txt) (filed October 28, 2026)
- **Promise Count:** **47** (`management`: 42, `analyst`: 5 | `publicly_reported: yes`: 18, `no`: 29)

#### Top 3 Most Important Promises
1. **FY27 Constant Currency Revenue Growth Guidance Cut to 1%–2% (with 1.8%–2% Structural Drag & Q4 Client Phasing Reaffirmed):** Management revised FY27 CC revenue growth down from 1.5%–3% to **1%–2%** (lower end assumes further macro/pricing deterioration; upper end assumes improvement) (*Press Conference, Page 4, Lines 137–138; Earnings Call, Page 26, Lines 1086–1087; Pages 29–30, Lines 1231–1237; Page 37, Lines 1548–1549*), while reaffirming a combined **1.8%–2%** FY27 drag from higher offshoring (~1%) and the unpursued European manufacturing client deal (~1%, large portion hitting in **Q4 FY27**) (*Page 8, Lines 304–311; Page 32, Lines 1347–1353; Page 45, Lines 1900–1902; Page 47, Lines 2006–2009*) and **FS and EURS growing above company average** (*Page 30, Lines 1237–1238*).
2. **Net New $2bn+ 7-Year Financial Services Mega Deal Ramping Late Q4 FY27 & Contributing >1% Growth in FY28:** Transition on the entirely net new **$2bn+**, 7-year Financial Services mega deal begins in the **second half / later part of Q4 FY27** (minuscule FY27 revenue, **no real FY27 transition margin impact**, and **zero asset takeovers**), and is expected to contribute **over 1% revenue growth in FY28** (*Press Conference, Page 4, Lines 117–120; Page 14, Lines 552–555; Earnings Call, Page 25, Lines 1051–1054; Page 27, Lines 1122–1124; Page 34, Lines 1442 & 1450–1451*).
3. **FY27 Operating Margin Guidance Held at 20%–22% Amid H2 Headwinds, 29%–30% ETR, INR 26 Interim Dividend (+13% YoY), & ~20,000 Freshers / 6,000 FDEs:** Management held **20%–22%** FY27 operating margin guidance (*Page 4, Lines 138–139; Page 26, Lines 1087–1088; Page 30, Line 1241*) despite H2 headwinds vs. H1's 21% from **October 2026 / January 2027** wage hikes, **50 bps** full-year acquisition drag, softer H2 seasonality/furloughs, pricing intensity, and deal ramp-ups (*Page 6, Lines 215–218; Page 28, Lines 1165–1166; Page 30, Lines 1241–1243; Page 35, Lines 1481–1489*). Guided FY27 ETR to **29%–30%** (*Page 28, Line 1169*), technical subcontractors to remain in the **8%–9%** of revenue band (5%–6% practical floor; **15–20 bps** margin gain per 1% reduction) (*Page 21, Lines 845–847; Page 31, Lines 1311–1314*), announced an **INR 26** interim dividend (+13% YoY) under the reaffirmed **85% FCF** 5-year policy (*Page 23, Lines 943–952; Page 28, Line 1182*), and reaffirmed **~20,000** FY27 fresher hires (13,000 hired in H1) and **6,000 FDEs** over multiple years (*Page 8, Lines 286–287; Page 14, Lines 563–567; Page 16, Lines 664–667; Page 28, Lines 1162–1163; Page 48, Lines 2033–2034*).

#### Reaffirmed / Referenced-Back Guidance, Comparisons & Analyst-Initiated Items
- **Measurable comparisons:** Utilization at **85%** optimum with minimal optimization headroom (*Page 8, Lines 298–299*); signed/pipeline mega deals at **similar margin profile** to past large deals (*Page 37, Lines 1570–1575*); no real attrition (12%–13%) or US cost impact from PERM residency suspension (*Page 15, Lines 592–596*); expected mortgage sub-segment slowdown (*Page 28, Line 1188*).
- **Analyst-initiated confirmations (`number_source: "analyst"`):** H2 compensation margin headwind (*Page 6, Lines 215–218*); ~20,000 FY27 college graduates (*Page 8, Lines 286–287*); 6,000 multi-year FDE target (*Page 16, Lines 664–667*); INR 26 interim dividend (*Page 23, Lines 949–952*); bulk of ~1% European manufacturing client impact falling in Q4 FY27 (*Page 45, Lines 1900–1902*).
- **Not in the documents:** FY27 FCF conversion target, capex guidance, and third-party revenue/cost guidance are `not in the documents`.
