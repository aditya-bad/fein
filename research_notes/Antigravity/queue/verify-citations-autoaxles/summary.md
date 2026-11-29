# Citation Verification Summary — `second_opinion.md`

**Source Documents Audited (`./docs`):**
- `docs/AUTOAXLES_AR_2026-07-18.txt` (45th Annual Report, FY 2025-26)
- `docs/AUTOAXLES_TR_2026-02-09.txt` (Q3 FY26 Earnings Call Transcript, Feb 6, 2026)
- `docs/AUTOAXLES_TR_2026-05-22.txt` (Q4 FY26 & FY26 Earnings Call Transcript, May 20, 2026)
- `docs/AUTOAXLES_TR_2026-08-10.txt` (Q1 FY27 Earnings Call Transcript, Aug 6, 2026)
- `docs/AUTOAXLES_TR_2026-11-17.txt` (Q2 FY27 Earnings Call Transcript, Nov 13, 2026)

**Full Row-by-Row Audit:** `citations_check.csv`

---

## Totals by Result

| Result | Count | Share |
|---|---:|---:|
| **yes** | 96 | 85.7% |
| **partly** | 16 | 14.3% |
| **no** | 0 | 0.0% |
| **Total claims checked** | **112** | **100.0%** |

> **Audit Standard:** Every claim in `second_opinion.md` that cites a page was checked directly against the cited page (±1) in `./docs`. Every number and quote was verified strictly. Standard nearest-integer/1-decimal rounding of exact source figures (e.g., ₹21,777.29 mn → ₹21,777 mn; ₹18,990.41 mn → ₹18,990 mn; ₹4,982.68 mn → ₹4,983 mn; ₹733.32 mn → ₹733 mn; ₹427.48 mn → ₹427 mn; ₹1,62,11,450 → ₹16.21 mn) is marked `yes` with exact unrounded numbers logged in `citations_check.csv`. Any claim containing an unprinted/inferred number, an unsupported title/label, a mismatch between analyst vs. management figures, or a distinct sub-claim/number located outside the cited page(s) (±1) is flagged `partly`.

---

## Every `no` Result (0)

None. Every page-cited claim in `second_opinion.md` had at least its primary factual core verified in the source documents.

---

## Every `partly` Result (16)

1. **JV promoter Cummins Drivetrain and Braking Systems (CDBS) attribution (`second_opinion.md` L18)**
   - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 67, 90, 132
   - **Issue:** Incorporation year (1981), JV structure (Kalyani Group / Cummins Inc. / Meritor HVS LLC), and exact shareholdings (BF Investment[s] Limited 35.52%, Meritor HVS LLC 35.52%, total promoters 71.04%) match PAGE 67, 90, and 132 (Note 13(f) spells `BF Investment Limited`; Note 13(c) on PAGE 131 spells `BF Investments Limited`). However, **"Cummins Drivetrain and Braking Systems [CDBS]"** does not appear on PAGE 67, 90, or 132.
   - **Correct page/text:** `"Cummins Drivetrain and Braking Systems"` appears on `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 172** (AGM Notice, Kenneth James Hogan profile); the abbreviation `"CDBS"` appears in `AUTOAXLES_TR_2026-08-10.txt`, **PAGE 7** and **PAGE 14**.

2. **Analysts identifying Ashok Leyland as ~60–70% anchor customer (`second_opinion.md` L24)**
   - **Cited:** `AUTOAXLES_TR_2026-02-09.txt`, PAGE 5, 9; `AUTOAXLES_TR_2026-08-10.txt`, PAGE 13
   - **Issue:** `AUTOAXLES_TR_2026-02-09.txt` PAGE 5 (`"60% to 70% of our revenues"`) and PAGE 9 (`"60% of the business is Ashok Leyland"`) match without management contesting. However, `AUTOAXLES_TR_2026-08-10.txt` **PAGE 13** does **not** cite 60–70% revenue share — it only discusses `"30%-50% of Ashok Leyland's requirements"` as single-source supplier and maintaining market share.
   - **Correct page/number:** The 60–70% / 60% analyst figures appear only on `AUTOAXLES_TR_2026-02-09.txt`, **PAGE 5** and **PAGE 9** (60–70% is **not in the documents** in `AUTOAXLES_TR_2026-08-10.txt`).

3. **BRSR 82.03% FY25 sales figure attributed specifically to MHVSIL (`second_opinion.md` L29)**
   - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 38, 145, 149
   - **Issue:** FY25 sales to MHVSIL of **₹16,686.22 mn** (80.32% of ₹20,775.38 mn revenue from operations) match PAGE 145 (Note 32) and PAGE 149 (Note 35) exactly, and **82.03%** appears verbatim on PAGE 38 (BRSR item 9). However, BRSR's `82.03%` is `"Sales to related parties as % of Total Sales"` across **all related parties** (`₹16,694.88 mn / ₹20,352.58 mn` sale of products = `82.03%`), not strictly MHVSIL alone (`₹16,686.22 mn / ₹20,352.58 mn = 81.99%`).
   - **Correct page/number:** `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 38** (BRSR Principle 1 item 9) reports `82.03%` for all related parties combined; **PAGE 149** (Note 35) reports `₹16,686.22 mn` for MHVSIL out of `₹16,694.88 mn` total RPT sales.

4. **FY26 sales to MHVSIL reduced to ₹284.99 mn (`second_opinion.md` L30)**
   - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 13, 112
   - **Issue:** MOU date (March 20, 2025), Services Agreement date (March 31, 2025), direct OEM sales effective April 1, 2025, and service scope match PAGE 13 (Board's Report) and PAGE 112 (Note 1). However, **₹284.99 mn** is not on PAGE 13 or PAGE 112.
   - **Correct page/number:** `₹284.99 mn` appears on `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 145** (Note 32, Customer C) and **PAGE 149** (Note 35, Sale of goods — Meritor HVS (India) Limited).

5. **Treasury cash earning `~6.5–6.9%` pre-tax (`second_opinion.md` L42)**
   - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 159 (Note 42)
   - **Issue:** Mutual fund ROI of **6.88%** matches Note 42 on PAGE 159 verbatim. However, the broader `~6.5–6.9%` pre-tax yield range is not printed on PAGE 159 or elsewhere in the documents (bank FD interest rates are not explicitly disclosed).
   - **Correct page/number:** `6.88%` (mutual fund ROI) is on `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 159** (Note 42). The `~6.5–6.9%` range is **not in the documents** (an implied FD yield of ~6.79% can only be approximated from Note 22 bank deposit interest of ₹194.99 mn on PAGE 139 divided by average FDs across Notes 6, 11, 12 on PAGE 126, 129–130).

6. **Cash pile as 41.6% of Total Equity (₹10,987.70 mn) cited only to PAGE 71 (`second_opinion.md` L42)**
   - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 71
   - **Issue:** ROE (`16.6%` → `15.7%`) and ROCE (`21.4%` → `19.9%`) match PAGE 71 (MD&A Key Financial Ratios) exactly, and `4,574.00 / 10,987.70 = 41.63%` (41.6%). However, Total Equity of **₹10,987.70 mn** does not appear on PAGE 71.
   - **Correct page/number:** Total Equity / Net Worth of `₹10,987.70 mn` appears on `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 4** (KPIs), **PAGE 29** (BRSR item 24), **PAGE 107** (Balance Sheet), and **PAGE 158** (Note 41).

7. **"Dr. Kalyani's dual chairmanship" in Bharat Forge / AAM conflict discussion (`second_opinion.md` L52)**
   - **Cited:** `AUTOAXLES_TR_2026-08-10.txt`, PAGE 7, 11; `AUTOAXLES_AR_2026-07-18.txt`, PAGE 151
   - **Issue:** Nagaraja's quote (`TR_2026-08-10` PAGE 7), Kishan's `"minimal"` overlap remark (`TR_2026-08-10` PAGE 11), and the **₹13.81 mn** trade receivable from K Drive Mobility Solutions Pvt Ltd (`AR` PAGE 151) match verbatim, and neither speaker mentions the CCI Order or receivable. However, **"Dr. Kalyani's dual chairmanship"** is **not in the documents** — Bharat Forge's chairmanship is never mentioned, and the CCI Order itself is on an uncited page.
   - **Correct page/text:** `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 77** (Report on Corporate Governance) lists Dr. Babasaheb Neelkanth Kalyani as **`Executive Director`** of Bharat Forge Limited (and `Non-Executive Director` / `Chairman` of AAL on PAGE 3, 23, 77, 83, 149); "dual chairmanship" is **not in the documents**. The CCI Order is on `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 18** (Form MR-3).

8. **FY25 Indian M&HCV volume of `~414k` units (`second_opinion.md` L56)**
   - **Cited:** `AUTOAXLES_TR_2026-05-22.txt`, PAGE 3; `AUTOAXLES_TR_2026-11-17.txt`, PAGE 3–4
   - **Issue:** FY26 `~480,000` (+16% above FY25), FY27 `>500,000`, GST 2.0 cuts, 2018–2020 replacement demand, and pre-buys to April 2027 all match the cited pages. However, **`~414k`** for FY25 is not printed anywhere in the documents.
   - **Correct page/number:** `~414k` is **not in the documents**; it is back-calculated from `480,000 / 1.16 = 413,793` using the `"around 480,000 vehicles it is 16% above FY '25"` figures on `AUTOAXLES_TR_2026-05-22.txt`, **PAGE 3**.

9. **Ashok Leyland `66.2%` revenue share cited alongside `TR_2026-02-09` PAGE 6 (`second_opinion.md` L60)**
   - **Cited:** `AUTOAXLES_TR_2026-02-09.txt`, PAGE 6
   - **Issue:** `"Roughly 30% to 50%"` single-source supply matches `TR_2026-02-09` PAGE 6 exactly. However, **`66.2%`** is not on `TR_2026-02-09` PAGE 6 (PAGE 5 only mentions an analyst estimate of `"60% to 70%"`).
   - **Correct page/number:** `66.15%` (rounded to `66.2%`) is calculated from Customer A revenue of `₹14,404.89 mn` on `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 145** (Note 32) divided by `₹21,777.29 mn` revenue from operations on **PAGE 108/138**.

10. **`Oct 2026` date for low-floor bus rule cited to `TR_2026-02-09` PAGE 12 (`second_opinion.md` L66)**
    - **Cited:** `AUTOAXLES_TR_2026-02-09.txt`, PAGE 12
    - **Issue:** `"ready, tested"`, `"real product gap"`, low-floor 9+ meter city bus mandate, and `"not ready for the launch"` all match PAGE 12 verbatim. However, the **`Oct 2026`** effective date is not on PAGE 12 (nor PAGE 11 or 13).
    - **Correct page/text:** `"beyond October 26"` appears on `AUTOAXLES_TR_2026-02-09.txt`, **PAGE 8**, and `"from the October '26 onwards"` appears on **PAGE 17**.

11. **Management's aspirational `₹4,500–5,000 Cr` revenue target (`second_opinion.md` L80)**
    - **Cited:** `AUTOAXLES_TR_2026-05-22.txt`, PAGE 5–6
    - **Issue:** On PAGE 5, it is **analyst Samarth** who recalls `"INR4,500 crores to INR5,000 crores"` from the Q4 FY25 call; when **management (Kishan Kumar Udupi)** responds on PAGE 6, he states **`"rough order of INR4,000 crores to INR5,000 crores"`**.
    - **Correct page/number:** `AUTOAXLES_TR_2026-05-22.txt`, **PAGE 5** (analyst question: `INR4,500 crores to INR5,000 crores`) vs. **PAGE 6** (management answer: `INR4,000 crores to INR5,000 crores`). Note: `AUTOAXLES_TR_2026-11-17.txt`, **PAGE 7** (Raman K.) separately states `"INR5,000 crores top line by 2030"`.

12. **`China+1` cited to transcript pages (`second_opinion.md` L84)**
    - **Cited:** `AUTOAXLES_TR_2026-05-22.txt`, PAGE 5–6; `AUTOAXLES_TR_2026-11-17.txt`, PAGE 6
    - **Issue:** North American Class 8, European markets, U.S. tariff uncertainty, subassemblies (`TR_2026-05-22` PAGE 5–6), and stretched domestic capacity (`TR_2026-11-17` PAGE 6) match the cited pages. However, **`China+1`** does not appear in those transcripts.
    - **Correct page/text:** `"global supply chain diversification (China+1)"` appears on `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 69** (MD&A, SWOT Analysis — Opportunities).

13. **SAP audit trail modification labeled `"2nd Consecutive Year"` (`second_opinion.md` L115)**
    - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 100–101, 160
    - **Issue:** Statutory Auditor S.R. Batliboi & Associates LLP's modification under Section 143(3)(b) & Rule 11(g), the SAP database-level / direct-change audit-trail gap, and prior-year preservation qualified `"to the extent it was enabled and recorded in the prior year"` all match PAGE 100–101 and PAGE 160 (Note 45). However, **`"2nd Consecutive Year"`** is never stated in the documents (the AR only shows the gap also existed in FY25, without stating whether FY26 is the 2nd or 3rd consecutive year).
    - **Correct page/text:** `"2nd Consecutive Year"` is **not in the documents**; `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 101** and **PAGE 160** (Note 45) state only `"to the extent it was enabled and recorded in the prior year"`.

14. **`4.8%` sales growth, `"unhedged"` label, and `"quadrupled"` ECL ratio (`second_opinion.md` L117)**
    - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 128–129, 156
    - **Issue:** Trade receivables (`₹4,375.20 mn` → `₹4,921.70 mn`, +12.49%), `<6m` overdue undisputed receivables (`₹146.65 mn` → `₹351.43 mn`, +139.64%), ECL allowance (`₹2.85 mn` → `₹12.10 mn`; `₹9.25 mn` FY26 charge vs. blank/Nil FY25), and FX trade receivables (`₹523.95 mn USD + ₹132.84 mn EUR = ₹656.79 mn` vs. Nil) all match PAGE 128–129 and PAGE 156 exactly. However: (a) **`4.8%` sales growth** is not on PAGE 128–129 or 156; (b) PAGE 156 labels the FX table `"foreign currency exposures"` rather than printing `"unhedged"` (though sensitivity applies ±5% to the full exposure and Auditor's Report PAGE 100 confirms no derivative contracts); and (c) `12.10 / 2.85 = 4.25x` (slightly more than 4x / "quadrupled").
    - **Correct page/number:** `4.82%` (`4.8%`) sales growth is calculated from `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 108** (P&L: `₹21,777.29 mn` vs. `₹20,775.38 mn`); exact ECL multiple is **4.25x** (`PAGE 128`); FY25 ECL `Nil` is explicitly stated on **PAGE 138** (Note 21.2); `"unhedged"` is **not in the documents** verbatim (inferred from PAGE 100 & PAGE 156).

15. **Cash pile `₹4,574 mn` (`41.6%` of net worth) cited only to PAGE 71, 159 (`second_opinion.md` L126)**
    - **Cited:** `AUTOAXLES_AR_2026-07-18.txt`, PAGE 71, 159
    - **Issue:** ROE (`15.7%`), ROCE (`19.9%`) on PAGE 71 and mutual fund ROI (`6.88%` ≈ `~6.9%`) on PAGE 159 match. However, neither **`₹4,574 mn`** (liquid cash/FDs/MFs) nor **Total Equity (`₹10,987.70 mn`)** appears on PAGE 71 or PAGE 159.
    - **Correct page/number:** `₹4,574.00 mn` is summed from `AUTOAXLES_AR_2026-07-18.txt`, **PAGE 126** (Note 6: `₹660.00 mn`), **PAGE 128** (Note 9: `₹1,402.17 mn`), **PAGE 129** (Note 11: `₹381.86 mn`), and **PAGE 130** (Note 12: `₹2,129.97 mn`); Net worth `₹10,987.70 mn` is on **PAGE 4**, **PAGE 29**, **PAGE 107**, and **PAGE 158**.

16. **Inability to quantify Phase 2 capex spend cited only to `TR_2026-08-10` PAGE 7 (`second_opinion.md` L127)**
    - **Cited:** `AUTOAXLES_TR_2026-08-10.txt`, PAGE 7
    - **Issue:** Management's inability to split Phase 1 capex between growth capacity and equipment replacement (`"It is a little bit challenging to split it in that particular way"`) is on `TR_2026-08-10` PAGE 7. However, management's inability to quantify **Phase 2 capex spend** does **not** appear on `TR_2026-08-10` PAGE 7 (that page only mentions Phase 2 in the context of Bharat Forge / American Axle opportunity allocation).
    - **Correct page/text:** Management declining to quantify Phase 2 capex (`"it will be a little bit challenge for us to forecast what it is... once we finalize on our next set of capex, we'll be sharing with all of you"`) is on `AUTOAXLES_TR_2026-05-22.txt`, **PAGE 6**.
