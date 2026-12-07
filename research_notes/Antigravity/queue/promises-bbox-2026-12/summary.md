# Black Box Limited — Management Forward-Looking Promises Summary

## Overview & Methodology

This summary aggregates every forward-looking, measurable management promise—including formal guidance, targets, dated milestones, capacity/hiring plans, capex/investments, margin and debt targets, acquisitions, launches/partnerships, **reaffirmations/back-references**, and **comparisons against a measurable base**—extracted from all **8 earnings call and Capital Markets Day transcripts** in `./docs`. All **199 promises** are recorded one JSON object per line in [`promises.jsonl`](promises.jsonl).

- **Scope:** Only statements by Black Box Limited management (CEO, CFO, COO, CHRO, business heads) with a number, date, reaffirmation of prior guidance, or comparison against a measurable base are included. Vague statements without a number/date, third-party industry forecasts (Gartner, S&P Global, BofA), and remarks by external BCG advisors are excluded.
- **`number_source`:** `"management"` if management first stated the figure/comparison in the call or exchange; `"analyst"` if an analyst/investor first proposed the figure or measurable base and management confirmed or adopted it (**186 management**, **13 analyst**).
- **`publicly_reported`:** Verified against Black Box Limited's FY26 Annual Report (`docs/BBOX_AR_2026-08-24.txt`, Key Performance Indicators pp. 50–51, Consolidated Financial Performance & Key Ratios pp. 82–85, Note 37 Segment Information pp. 404–405) and quarterly disclosures. `"yes"` (**120 items**) for metrics reported in financial statements, MD&A, or quarterly disclosures (Consolidated Revenue, EBITDA, EBITDA Margin, PAT, PAT Margin, Exceptional Items, Effective Tax Rate, OCF, DSO/Debtors Turnover, Debt-to-Equity, Debt/EBITDA, ROE/ROCE, Order Bookings, Order Backlog, Deal Tenure, TPS & Geographical Revenue, Total/GCC Headcount, Dividends); `"no"` (**79 items**) for unsegmented or internal metrics (organic vs. inorganic split, data center revenue/backlog share, managed services revenue share, win rates, pipeline size, Wind River financials, 2S standalone post-closing metrics, segment-specific hiring cadence, M&A multiples/turnaround timelines).

---

## Summary Table by Call

| # | Call Date | Filing Date | Event | Transcript File | Total Promises | Management / Analyst Sourced | Publicly Reported (Yes / No) |
|---|---|---|---|---|---:|---:|---:|
| 1 | 2025-02-12 | 2025-02-14 | Q3 & 9M FY25 Earnings Call | `docs/BBOX_TR_2025-02-14.txt` | **30** | 27 / 3 | 19 / 11 |
| 2 | 2025-05-28 | 2025-06-02 | Q4 & FY25 Earnings Call | `docs/BBOX_TR_2025-06-02.txt` | **24** | 22 / 2 | 12 / 12 |
| 3 | 2025-08-14 | 2025-08-21 | Q1 FY26 Earnings Call | `docs/BBOX_TR_2025-08-21.txt` | **17** | 17 / 0 | 11 / 6 |
| 4 | 2025-11-13 | 2025-11-18 | Q2 & H1 FY26 Earnings Call | `docs/BBOX_TR_2025-11-18.txt` | **27** | 26 / 1 | 13 / 14 |
| 5 | 2026-02-12 | 2026-02-19 | Q3 & 9M FY26 Earnings Call | `docs/BBOX_TR_2026-02-19.txt` | **29** | 27 / 2 | 18 / 11 |
| 6 | 2026-06-01 | 2026-06-07 | Capital Markets Day 2026 | `docs/BBOX_TR_2026-06-07.txt` | **27** | 27 / 0 | 15 / 12 |
| 7 | 2026-08-13 | 2026-08-20 | Q1 FY27 Earnings Call | `docs/BBOX_TR_2026-08-20.txt` | **21** | 20 / 1 | 16 / 5 |
| 8 | 2026-11-14 | 2026-11-19 | Q2 & H1 FY27 Earnings Call | `docs/BBOX_TR_2026-11-19.txt` | **24** | 20 / 4 | 16 / 8 |
| **Total** | | | **8 Transcripts** | | **199** | **186 / 13** | **120 / 79** |

---

## Per-Call Breakdown & Top 3 Most Important Promises

### 1. Q3 & 9M FY25 Earnings Call — February 12, 2025 (`docs/BBOX_TR_2025-02-14.txt`)
- **Total Promises Extracted:** **30**

#### 3 Most Important Promises
1. **FY26 Consolidated Revenue Guidance — INR 6,750 crore to INR 7,000 crore (positive impact from Q2 FY26 onwards)**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** FY26 (inflection Q2 FY26) | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-02-14.txt`, Page 4, L124–126
   - **Quote:** *"For FY '26, we anticipate revenue growth to INR6,750 crore to INR7,000 crore, driven by an expanding order book and a stronger win rate from large enterprise and high-value opportunities. This momentum should positively impact revenues from Q2 FY '26 onwards."*
2. **FY26 Consolidated EBITDA (INR 605–645 crore, 9%–9.2% margin) & PAT Guidance (INR 265–285 crore, +30%–40% YoY)**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** FY26 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-02-14.txt`, Page 4, L131–132 & L135–136
   - **Quote:** *"For FY '26, we expect EBITDA to range from INR605 crore to INR645 crore with a margin between 9% and 9.2%."* / *"For FY '26, we expect PAT to grow 30% to 40% with a target of INR265 crore to INR285 crore."*
3. **Long-Term Revenue Target — $2 Billion by FY29 ($1.4B–$1.5B Organic + Inorganic)**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** FY29 | **Source:** `management` | **Publicly Reported:** `yes` (total) / `no` (organic split)
   - **Citation:** `docs/BBOX_TR_2025-02-14.txt`, Page 3, L87–88 & Page 9, L392–395
   - **Quote:** *"We are targeting 1.5% to 2% of this market to reach $2 billion in revenue by FY '29."* / *"So we expect organically to be in the range of $1.4 billion, $1.5 billion, and we expect some inorganic stuff as we move forward included in that."*

#### Key Reaffirmations, Comparisons & Analyst-Sourced Items
- **Reaffirmations:** Revised FY25 EBITDA guidance of INR 525–535 crore reaffirmed on track (Page 4, L128–129); FY26 guidance across all parameters reaffirmed by CFO (Page 5, L166–167); 13%–17% FY26 revenue growth reaffirmed (Page 8, L348–350); 10% EBITDA margin goal reaffirmed (Page 8, L358–360 & Page 15, L686).
- **Comparisons vs. Measurable Base:** Q4 FY25 closing order backlog expected higher than Q3 FY25's $465M base (Page 10, L431–434); FY27 revenue momentum expected much better than FY26 (Page 14, L634–635).
- **Analyst-Sourced:** Double-digit revenue growth starting Q2 FY26 (Page 11, L512–519, prompted by Vivek Choraria L504–505); second-largest customer reaching almost $100M in FY25 (Page 13, L603–604, prompted by Sheersh Jain L593–594); data center share of ~25%-odd of $2B revenue in 3–4 years (Page 14, L646–647, prompted by Lakshay Agarwal L640–642).

---

### 2. Q4 & FY25 Earnings Call — May 28, 2025 (`docs/BBOX_TR_2025-06-02.txt`)
- **Total Promises Extracted:** **24**

#### 3 Most Important Promises
1. **FY26 Profitability Growth Guidance — EBITDA +14% to +22% YoY and PAT +29% to +39% YoY (with 13%–17% Revenue Growth)**
   - **Speakers:** Deepak Bansal (ED & Global CFO) & Sanjeev Verma (WTD & CEO) | **Deadline:** FY26 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-06-02.txt`, Page 6, L194–195 & Page 14, L625–626
   - **Quote:** *"For FY ‘26, we are guiding for EBITDA growth of 14% to 22% and PAT growth of 29% to 39%."* / *"We are guiding between 13% and 17% for the current year."*
2. **FY26 Exit EBITDA Margin — Upward of 10% by End of FY26**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** End of FY26 (Q4 FY26 exit) | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-06-02.txt`, Page 13, L540
   - **Quote:** *"Yes, So, next year’s end, the exit margin should be upward of 10% for sure."*
3. **FY29 $2 Billion Revenue Split — $1.3B–$1.4B Organic & $600M–$700M Inorganic**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** FY29 | **Source:** `management` | **Publicly Reported:** `yes` (total) / `no` (organic/inorganic split)
   - **Citation:** `docs/BBOX_TR_2025-06-02.txt`, Page 13, L571–574 (also Page 4, L111–113)
   - **Quote:** *"Vivek, the $2 billion, of course, includes an inorganic strategy to the tune of $600-700 million. If we look at organic growth at mid-double digits, we will possibly reach close to $1.3 billion, $1.4 billion, right?"*

#### Key Reaffirmations, Comparisons & Analyst-Sourced Items
- **Reaffirmations & "Won't Guide, But…" Statements:** Explicitly refrained from specific order book guidance while reaffirming the $2B FY29 revenue target firmly intact (Page 5–6, L170–178); reaffirmed >9% FY26 EBITDA margin guidance (Page 13, L534–535) and 13%–17% FY26 revenue growth (Page 14, L625–626).
- **Notable Capacity/Capex Commitment:** Committed an additional INR 100 crore to double the India business (~INR 500 Cr base, targeting >60% growth / +INR 300 Cr in FY26; Page 5, L161–162 & Page 15, L649–651).
- **Analyst-Sourced:** Double-digit revenue uptick from Q2 FY26 onwards (Page 14, L607–608, prompted by Vivek L569); 17%–18% 4-year organic revenue CAGR (18% base business target) to reach $1.3B–$1.4B by FY29 (Page 14, L625, confirming Vivek L619–623).

---

### 3. Q1 FY26 Earnings Call — August 14, 2025 (`docs/BBOX_TR_2025-08-21.txt`)
- **Total Promises Extracted:** **17**

#### 3 Most Important Promises
1. **FY26 Order Bookings ($1 Billion) & Closing Order Backlog ($700 Million) Targets**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** FY26 / March 31, 2026 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-08-21.txt`, Page 4, L124–125
   - **Quote:** *"We are confident of reaching $700 million of backlog by end of the fiscal year. We are also targeting to book orders worth $1 billion in FY26."*
2. **Full-Year FY26 Guidance Reaffirmed Intact (Including 9%–9.2% EBITDA Margin)**
   - **Speakers:** Deepak Bansal (ED & Global CFO) & Sanjeev Verma (WTD & CEO) | **Deadline:** FY26 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-08-21.txt`, Page 4, L137–138 & L157; Page 10, L404
   - **Quote:** *"Our guidance of 9%-9.2% EBITDA margin in FY26 remains intact."* / *"Backed by our solid market positioning and proven capabilities, we are confident in achieving our growth target for FY26."*
3. **Sequential Quarterly Revenue & Order Book Acceleration — 15%–20% QoQ Starting Q2 FY26**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** Q2–Q4 FY26 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-08-21.txt`, Page 5, L194–196 (also Page 15, L636 & Page 16–17, L712–721)
   - **Quote:** *"To answer your second question, we expect our revenue and order book momentum to track between 15%-20%. In fact, order books will track more than that going forward each quarter from here."*

#### Key Reaffirmations, Comparisons & Milestones
- **Reaffirmations:** $2B FY29 revenue target (Page 4, L129–130); FY26 exceptional items of INR 40–50 crore (Page 17, L731–733), expected to end in FY26 and not carry into FY27 in a larger way (Page 17, L738–740).
- **Comparisons vs. Measurable Base:** Q2 FY26 revenue expected "much better" than Q1 FY26's INR 1,387 crore base (Page 8, L303–306).
- **Dated Milestones:** Revenue ramp from large order bookings post Q2 FY26 due to 4–6 month lead time (Page 4, L149–151); long-tail client streamlining completed in FY26 with $6M–$7M revenue impact (Page 11–12, L480–488).

---

### 4. Q2 & H1 FY26 Earnings Call — November 13, 2025 (`docs/BBOX_TR_2025-11-18.txt`)
- **Total Promises Extracted:** **27**

#### 3 Most Important Promises
1. **FY26 Full-Year Financial Guidance Reaffirmed (Revenue >INR 6,700 Crore, EBITDA Margin 9%–9.5%, Order Bookings $1 Billion)**
   - **Speakers:** Sanjeev Verma (WTD & CEO) & Deepak Bansal (ED & Global CFO) | **Deadline:** FY26 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2025-11-18.txt`, Page 4, L127–128; Page 5, L192–194; Page 6, L243–245; Page 13, L615–618
   - **Quote:** *"Based on the current trajectory, we remain well on track to achieve our full year order booking target of $1 billion, driven by continued focus on high-value contracts."* / *"but we are guiding to our plan upward of INR6,700 crore was our goal, I believe."* / *"So in the current year, we are estimating that the margins should play in the range of, let's say, 9% to 9.5% type of range."*
2. **Wind River Global Partnership — ~INR 1,350 Crore Revenue Over 5 Years ($30M/Year; Scaling from Q3 FY26)**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** Next 5 years (FY26–FY30, scaling from Q3 FY26) | **Source:** `management` | **Publicly Reported:** `no`
   - **Citation:** `docs/BBOX_TR_2025-11-18.txt`, Page 3, L109–111 (also Page 6, L262–264 & Page 8, L331–333)
   - **Quote:** *"This collaboration is expected to generate approximately INR1,350 crore in revenue over the next 5 years ($30 million annually), further strengthening our position to scale up and diversify our revenue base."*
3. **FY27 Organic EBITDA Margin Target (~10% or Moving Upwards) & Acquisition Discipline (Debt/EBITDA Cap 1.5x–2x)**
   - **Speaker:** Deepak Bansal (ED & Global CFO) | **Deadline:** FY27 / Post-acquisition (after 180 days) | **Source:** `management` | **Publicly Reported:** `no` (organic margin) / `yes` (leverage)
   - **Citation:** `docs/BBOX_TR_2025-11-18.txt`, Page 6, L245–247 & Page 11, L490–492
   - **Quote:** *"And with the growth coming in and all those stuffs, we will see that on an organic basis, our margins will continue to be hover around 10% or moving upwards to that."* / *"So on a, let's say, transformed basis, after 180 days or after 6 months, we are expecting that our leverage should not go more than probably 1.5x to 2x."*

#### Key Reaffirmations, Comparisons & Analyst-Sourced Items
- **Reaffirmations:** Near-term margins within guided range (Page 5, L175); FY26 financial guidance on track (Page 5, L192–194); $2B FY29 revenue target (Page 4, L143–144) broken into $1.1B–$1.2B organic and $750M–$800M inorganic (Page 12, L540–542).
- **Comparisons vs. Measurable Base:** H2 FY26 expected stronger than H1 FY26 (H1 base: INR 2,970 Cr revenue, INR 259 Cr EBITDA, INR 103 Cr PAT; Page 3, L88–95); H2 FY26 PAT expansion expected to outpace top-line growth (Page 5, L185–188).
- **Analyst-Sourced:** Confident of winning $50M–$100M mega data center orders within the remaining 5 months of FY26 (Page 13, L598–599, prompted by Vivek Choraria L594–595).

---

### 5. Q3 & 9M FY26 Earnings Call — February 12, 2026 (`docs/BBOX_TR_2026-02-19.txt`)
- **Total Promises Extracted:** **29**

#### 3 Most Important Promises
1. **Revised FY26 Financial Guidance — Revenue INR 6,325–6,375 Crore, EBITDA INR 555–575 Crore, PAT INR 220–230 Crore**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** FY26 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-02-19.txt`, Page 4, L143–146
   - **Quote:** *"Therefore, we have revised revenue guidance from the expected range of INR6,750 crore to INR7,000 crore to now INR6,325 crore to INR6,375 crore. The revision in revenue reflects EBITDA of INR555 crore to INR575 crore and a PAT of INR220 crore to INR230 crore in FY '26."*
2. **Upward Revision to FY26 Closing Order Backlog — ~$800 Million (+60% YoY, Up from $700M Estimate) & Reaffirmed $1B Bookings**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** End of March 2026 (FY26) | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-02-19.txt`, Page 3, L95–102
   - **Quote:** *"Supported by sustained order wins, the order backlog is now expected to exceed our earlier estimate and reach around $800 million by the end of March 2026, which is approximately $100 million higher than the earlier estimated backlog of $700 million, reflecting a growth of 60% year-on-year compared to the earlier estimated growth of 40% year-on-year."*
3. **2S Inovações Tecnológicas (Brazil) Acquisition — Closing End of FY26, +INR 500 Crore Revenue & ~INR 50 Crore EBITDA Run Rate in FY27 (Integration in 90 Days)**
   - **Speakers:** Sanjeev Verma (WTD & CEO) & Deepak Bansal (ED & Global CFO) | **Deadline:** Closing end of FY26 / FY27 / Within 90 days | **Source:** `management` | **Publicly Reported:** `yes` (closing/consideration) / `no` (standalone revenue & EBITDA run rate)
   - **Citation:** `docs/BBOX_TR_2026-02-19.txt`, Page 5, L171–173 & Page 7, L295–297
   - **Quote:** *"The acquisition scales Black Box' presence in Brazil, largest growing market in Latin America and is expected to add INR500 crore of revenues in FY '27. The transaction is expected to close by end of current fiscal year."* / *"And we are expecting to generate an EBITDA run rate of around INR50 crore post integration and synergies, and we are expecting integration and synergies to be done in the 90 days of closing."*

#### Key Reaffirmations, Comparisons & Analyst-Sourced Items
- **Reaffirmations & Guidance Revisions:** Reaffirmed $1B FY26 order bookings (Page 3, L95–97), $700M–$800M inorganic target (Page 15–16, L747–755), and 10% EBITDA margin goal (Page 17, L813–814). Notably, CFO revised the exceptional/severance cost end-date outward by 2–3 quarters into FY27 (Page 17, L833–847).
- **Comparisons vs. Measurable Base:** PAT and EBITDA CAGRs expected significantly higher than revenue CAGR in FY27–FY28+ (Page 5, L204–206 & Page 17, L817–820).
- **Analyst-Sourced:** Agreed with 15%–20% FY27 organic revenue growth upside (while deferring formal FY27 guidance to start of year; Page 13, L598–606, prompted by Vivek L574); confirmed 10% EBITDA margin target specifically for FY27 (Page 17, L824, prompted by Disha L822).

---

### 6. Capital Markets Day 2026 — June 1, 2026 (`docs/BBOX_TR_2026-06-07.txt`)
- **Total Promises Extracted:** **27**

#### 3 Most Important Promises
1. **FY30 $2 Billion (INR 18,000 Crore) Roadmap — INR 12,000 Crore ($1.3B, 17% CAGR) Organic + INR 6,000 Crore ($700M) Inorganic at 10%+ EBITDA Margin**
   - **Speakers:** Deepak Bansal (ED & Global CFO) & Sanjeev Verma (WTD & CEO) | **Deadline:** FY30 | **Source:** `management` | **Publicly Reported:** `yes` (total & margin) / `no` (organic/inorganic split)
   - **Citation:** `docs/BBOX_TR_2026-06-07.txt`, Page 12, L560–561 & Page 29, L1419–1443
   - **Quote:** *"So, this is our total plan of $2 billion, INR18,000 crores what we spoke about; INR12,000 crores organic, INR6,000 crores inorganic, $1.3 billion, $0.7 billion, $2 billion plan."* / *"FY30, we target INR12,000 crores, about $1.3 billion organically, 10% plus of EBITDA."*
2. **FY27 Order Book Expansion — 50%+ Order Booking Growth ($1.5B+) & $1.3B–$1.4B Closing Backlog by March 2027**
   - **Speakers:** Sanjeev Verma (WTD & CEO) & Deepak Bansal (ED & Global CFO) | **Deadline:** FY27 / March 31, 2027 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-06-07.txt`, Page 36, L1807–1808 & L1821–1822
   - **Quote:** *"We booked $1 billion last year. We're expecting 50% growth on order book if not more this year."* / *"We are expecting that when we end this fiscal year, which is March '27, our order book will remain in the range of probably $1.3-1.4 billion."*
3. **Large-Scale Capacity & Workforce Expansion — Global Headcount 4,000 to 7,000 by FY30 (Including 2,100 US Data Center Hires in Next 12 Months & GCC 600 to 1,000)**
   - **Speakers:** Rick Gannon (COO), Kannan Ramaiah (CHRO), Sanjeev Verma (WTD & CEO) | **Deadline:** Next 12 months (June 2027) / FY30 | **Source:** `management` | **Publicly Reported:** `yes` (total & GCC headcount) / `no` (DC-only hiring)
   - **Citation:** `docs/BBOX_TR_2026-06-07.txt`, Page 17, L807–812; Page 26, L1290–1291; Page 40, L1993–1995
   - **Quote:** *"In the next 12 months, based on what we can foresee and our bookings, allocations, and what's coming down the pipe, we will hire 2,100 additional data center team members to support all of the work that's coming our way."* / *"Now, from here, for a $2 billion journey, from 4,000 workforce, we're going to be 7,000 people in the next few years."*

#### Key Pillar, Debt & Working Capital Promises
- **Segment/Regional FY30 Targets:** Data center business $100M to $500M (Page 31, L1562–1563); TPS $90M to $200M at 10% EBITDA margin and gross margin growing above 40% (Page 24–25, L1190–1239); India revenue 4x from $50M to ~$200M / 8%–10% share (Page 34, L1711–1716).
- **Balance Sheet & M&A Guardrails:** Peak Debt-to-Equity ratio up to 1:1 upon completing the acquisition program (Page 39, L1952–1953); $200M–$250M acquired revenue per year (Page 31, L1529–1530); receivable days normalizing from 90+ back to 60–75 days (Page 41, L2060–2062); effective tax rate ~10% for FY27–FY28, then 18%–20% (Page 42, L2120–2123).

---

### 7. Q1 FY27 Earnings Call — August 13, 2026 (`docs/BBOX_TR_2026-08-20.txt`)
- **Total Promises Extracted:** **21**

#### 3 Most Important Promises
1. **Formal FY27 Financial Guidance — Revenue INR 7,800–8,000 Crore (+23%–27% YoY), EBITDA INR 725–750 Crore (+27%–32% YoY, 9.3%–9.4% Margin), PAT INR 300–325 Crore (+38%–50% YoY)**
   - **Speaker:** Deepak Bansal (ED & Global CFO) | **Deadline:** FY27 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-08-20.txt`, Page 7, L312–317 *(reflecting official transcript errata)*
   - **Quote:** *"Revenue, we should do between INR7,800 crores to INR8,000 crores, which is a growth of 23% to 27%. EBITDA, we should do between INR725 crores to INR750 crores (inadvertently stated - INR700 crores to INR725 crores: to be ignored), which is a growth of 27% to 32%. EBITDA margins will range between 9.3% to 9.4%, which is again up by around 30 to 40 basis points. Profit after tax, we are expecting between INR300 crores to INR 325 crores (inadvertently stated - INR325 crores to INR350 crores: to be ignored), a growth of 38% to 50%."*
2. **Formal FY27 Order Book Guidance — $1.3B–$1.4B Order Bookings (+32%–45% YoY) & $1.3B–$1.4B Closing Order Backlog (+65%–75% YoY)**
   - **Speaker:** Deepak Bansal (ED & Global CFO) | **Deadline:** FY27 / March 31, 2027 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-08-20.txt`, Page 7, L305–310 *(reflecting official transcript errata)*
   - **Quote:** *"Our guidance for FY27 is as follows: order backlog, we should end on March 31, 2027 at US$ 1.3 billion to US$ 1.4 billion (inadvertently stated - US$1.4 billion to US$1.5 billion: to be ignored), which is a growth of 65% to 75%. Order bookings in the year, we should do between US$1.3 billion to US$1.4 billion, which is again a growth between 32% to 45% (inadvertently stated - 45% to 50%, to be ignored)."*
3. **FY28 Revenue Growth Acceleration Above FY27 (~22%–25%) & Q4 FY27 Exit EBITDA Margin ≥10%**
   - **Speakers:** Deepak Bansal (ED & Global CFO) & Sanjeev Verma (WTD & CEO) | **Deadline:** FY28 / Q4 FY27 | **Source:** `management` (FY28 growth) / `analyst` (Q4 exit 10%) | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-08-20.txt`, Page 9, L404–406 & Page 11, L523–525
   - **Quote:** *"So let's say, current year, if we grow between 22% to 25% or around, let's say, 25%, then the next year growth of FY28 will be over and above those numbers."* / *"So, I think -- yes, so I think our goal remains 10% and over. That's what Deepak called out. So as we look at the overall year, we expect our -- as we move forward, our Q4 to be in that range or more."*

#### Key Reaffirmations, Comparisons & Analyst-Sourced Items
- **Reaffirmations:** Capital Markets Day FY30 target of INR 18,000 Cr ($2B: INR 12,000 Cr organic + INR 6,000 Cr inorganic; Page 5, L203–211) and medium-term ≥10% EBITDA margin objective (Page 6, L267–268).
- **Comparisons vs. Measurable Base:** FY27 OCF-to-EBITDA conversion expected to improve meaningfully over FY26 (Page 7, L290–292); H2 FY27 stronger revenue conversion & operating leverage vs. Q1/H1 FY27 (Page 7, L319–321); sequential QoQ and YoY growth in each upcoming quarter (Page 11, L504–505); FY28 growth rate exceeding FY27's ~22%–25% (Page 9, L404–406).
- **Analyst-Sourced:** Q4 FY27 exit EBITDA margin at 10% or more (Page 11, L523–525, prompted by Nandan Arekal L516–517).

---

### 8. Q2 & H1 FY27 Earnings Call — November 14, 2026 (`docs/BBOX_TR_2026-11-19.txt`)
- **Total Promises Extracted:** **24**

#### 3 Most Important Promises
1. **FY27 Revenue Guidance Reaffirmed (INR 7,800–8,000 Crore, Targeting Upper End) & Order Bookings Target Widened to $1.3B–$1.5B (H2 Bookings $700M–$900M / Closer to $1B)**
   - **Speaker:** Sanjeev Verma (WTD & CEO) | **Deadline:** FY27 / H2 FY27 | **Source:** `management` | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-11-19.txt`, Page 8, L333–335 & L343–345; Page 16, L748–751
   - **Quote:** *"That also allows us for some of meet the current year's revenue guidance of what we have quoted, to be able to achieve in the range of INR7,800 crores-INR8,000 crores. We are trying to ensure that we reach the upper-end of that."* / *"The pipeline conversation with respect to what we expect to book in H2 has also remained strong to reach our goal of $1.3 billion-$1.5 billion worth of booking."*
2. **Q4 FY27 Consolidated EBITDA Margin Target — 10% (With Medium-Term 10%–12% At-Scale Potential)**
   - **Speaker:** Deepak Bansal (ED & Global CFO) | **Deadline:** Q4 FY27 / FY28–FY30 | **Source:** `management` (Q4 FY27 10%) / `analyst` (10%–12% at scale) | **Publicly Reported:** `yes`
   - **Citation:** `docs/BBOX_TR_2026-11-19.txt`, Page 6, L225–227 & Page 13, L595–600
   - **Quote:** *"As revenue from these hyperscaler projects begins to flow through in second half, we expect improved cost absorption and operating leverage to support margin expansion, enabling us to achieve our EBITDA margin target of 10% in quarter four of FY27."* / *"But whatever, let's say, organically it should happen, we should be able to reach between 10% and 12%. While we are guiding right now 10% only because of whatever, because we don't want to forecast more than 10%."*
3. **Data Center Revenue Mix Jumping to ~30% in FY27 & Aggressive US Hiring (700–800 Hires in 6–9 Months; ~3,000 by FY30)**
   - **Speakers:** Sanjeev Verma (WTD & CEO) & Deepak Bansal (ED & Global CFO) | **Deadline:** FY27 / Next 6–9 months / FY30 | **Source:** `management` | **Publicly Reported:** `no`
   - **Citation:** `docs/BBOX_TR_2026-11-19.txt`, Page 4, L119–121; Page 5, L185–186; Page 6, L221–223
   - **Quote:** *"The contribution of data centers to our Q2 FY27 revenue reached 20%, compared with approximately 17% in FY26. We expect this contribution to increase to approximately 30% in FY27."* / *"We have hired approximately 300 employees over the last two months, with another 700 to 800 expected to be added over the next six to nine months."*

#### Key Reaffirmations, Comparisons & Analyst-Sourced Items
- **Reaffirmations:** Near-term margins within guided 9.3%–9.4% range (Page 6, L230–232); FY27 guidance reaffirmed (Page 6, L244); FY27 closing backlog $1.3B–$1.4B (Page 8, L339–340); FY30 $2B total target and $600M–$700M inorganic target (Page 8, L353–355 & Page 17, L827–829).
- **Comparisons & "Won't Guide, But…" Statements:**
  - **OCF-to-EBITDA Conversion (`analyst`-sourced base):** *"This ratio of 35%- 36% what you are seeing, I am not putting a number to it right now, but it will improve substantially when we exit the quarter four."* (Page 11, L487–488, responding to Nandan Arekal's 36% figure on L458–459).
  - **H2 vs. H1 FY27:** Improved revenue momentum and operating leverage in H2 vs. H1 (Page 6, L248–250); H2 order bookings ($700M–$900M / closer to $1B) significantly higher than H1's $637M (Page 8, L333–335 & Page 16, L749–751); H2 hiring higher than H1 hiring (Page 16, L747).
  - **FY28 vs. FY27 Order Bookings:** FY28 booking goals expected better than FY27 (Page 10, L448–449).
- **Analyst-Sourced (4 items on this call):** Combined growth northward to 25%–30% with M&A (Page 8, L347–349, prompted by Bajrang Bafna L328); 6%–6.5% PAT margin feasible in 2–2.5 years (Page 9, L386–389, confirming Bajrang Bafna L377); OCF/EBITDA substantial improvement above 35%–36% base by Q4 FY27 exit (Page 11, L487–488, prompted by Nandan Arekal L458–459); 10%–12% EBITDA margin at $1.5B–$2B scale while formally capping guidance at 10% (Page 13, L595–600, prompted by Vivek L577–578).

---

## Cross-Call Tracking of Major Guidance Revisions & Shifts

1. **FY26 Revenue, EBITDA & PAT Guidance Cut (Feb 2026) vs. FY26 Actuals:**
   - Guided at **INR 6,750–7,000 Cr revenue / INR 605–645 Cr EBITDA (9%–9.2%) / INR 265–285 Cr PAT** on `2025-02-12` (Page 4, L124–136) and reaffirmed through `2025-11-13` (Page 13, L615–616).
   - Revised down on `2026-02-12` due to industry-wide fiber/cable supply chain delays to **INR 6,325–6,375 Cr revenue / INR 555–575 Cr EBITDA / INR 220–230 Cr PAT** (Page 4, L143–146).
   - **FY26 Actuals** (`docs/BBOX_AR_2026-08-24.txt`, Page 44 / AR p. 82): Revenue **INR 6,322 Cr** (just below revised low end), EBITDA **INR 570 Cr** (9.0%, within revised range), PAT **INR 218 Cr** (slightly below revised range).
2. **$2 Billion Long-Term Revenue Deadline Shifted from FY29 to FY30:**
   - Consistently targeted **by FY29** across Calls 1–4 (`2025-02-12` to `2025-11-13`), with organic contribution shifting from $1.4B–$1.5B (`2025-02-12`) to $1.3B–$1.4B (`2025-05-28`) to $1.1B–$1.2B (`2025-11-13`).
   - Transitioned during `2026-02-12` (opening remarks still stated FY29 on Page 5, L174, while Q&A adopted FY30 on Page 15–16, L740–763) and formally reset to **FY30** at Capital Markets Day (`2026-06-01`, Page 29, L1441–1443): **INR 18,000 Cr ($2B) = INR 12,000 Cr ($1.3B, 17% CAGR) organic + INR 6,000 Cr ($700M) inorganic**.
3. **10% Consolidated EBITDA Margin Timeline Pushed Out by One Year:**
   - Promised as **Q4 FY26 exit margin ("upward of 10% for sure")** on `2025-05-28` (Page 13, L540).
   - Shifted to **FY27 target** on `2026-02-12` (Page 17, L824) and `2026-06-01` (Page 30, L1495–1496).
   - Refined on `2026-08-13` (Page 7, L314–315 & Page 11, L523–525) and `2026-11-14` (Page 6, L225–227) to **9.3%–9.4% for full-year FY27** and **10% exit margin in Q4 FY27**, with **10%–12%** attainable organically at scale in FY28–FY30 (Page 13, L595–600).
4. **Severance / Exceptional Items End-Date Extended:**
   - Guided to last **3 quarters in FY26** on `2025-02-12` (Page 7, L277–278) and for **FY26 to be the last year** (INR 40–50 Cr) on `2025-08-14` (Page 17, L731–740). Actual FY26 exceptional items reached INR 63 Cr (`docs/BBOX_AR_2026-08-24.txt`, AR p. 82).
   - Revised on `2026-02-12` to continue for **another 2–3 quarters into FY27** (Page 17, L833–847).
5. **FY26 Order Backlog Beaten & FY27 Order Book Accelerated:**
   - FY26 closing backlog target was raised from **$700M** (`2025-08-14`) to **~$800M** (`2026-02-12`) and finished FY26 at **$792M** (`docs/BBOX_AR_2026-08-24.txt`, AR p. 84) with >$1B bookings achieved.
   - FY27 order bookings formally guided at **$1.3B–$1.4B** on `2026-08-13` (Page 7, L308–310) and widened upward to **$1.3B–$1.5B** on `2026-11-14` (Page 16, L748–749), with closing FY27 backlog held at **$1.3B–$1.4B** (already $1.044B by Sep 2026).
