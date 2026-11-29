# Citation Verification Summary: `second_opinion.md`

Every page-cited claim in `second_opinion.md` was strictly checked against the cited page (±1) across all five source files under `./docs`, with full line-by-line results recorded in `citations_check.csv`. Numbers were held to an **exact-match standard** (flagging arithmetic errors, contradicted figures, mixed bases, unstated inferences, off-page citations, quote splicing/reordering, and un-prefixed rounding discrepancies).

---

## Totals by Result

| Result | Count | Share |
|---|---:|---:|
| **`yes`** | **67** | 72.8% |
| **`partly`** | **24** | 26.1% |
| **`no`** | **1** | 1.1% |
| **Total claims checked** | **92** | **100.0%** |

---

## A. Every `'no'` Result (1 item)

1. **API capacity table on `PAGE 21` claimed as `2,524 KL` (`citations_check.csv` row 83)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 21` (Manufacturing Capabilities).
   - **Issue:** Arithmetic error. `PAGE 21` prints no total row; summing the 10 listed API facilities (`39 + 296 + 80 + 454 + 137 + 487 + 255 + 413 + 80 + 290`) equals **`2,531 KL`**, not `2,524 KL` (off by 7 KL). *(By contrast, the `PAGE 50` API capacity table does sum to exactly `2,398 KL`, verified as `yes` in row 84.)*

---

## B. `'partly'` — Substantive Discrepancies, Contradicted Figures, Unstated Links & Mixed Bases (12 items)

1. **FY28 ESOP guidance cited as `₹25–30 Cr/year from FY28` (`citations_check.csv` row 53)**
   - **Cited:** `docs/VIYASH_TR_2026-11-17.txt`, `PAGE 15–16` (Q&A).
   - **Issue & Correction:** Directly contradicted on the cited page. On `VIYASH_TR_2026-11-17.txt`, `PAGE 16`, CFO Ramakant Singani explicitly guides FY28 full-year ESOP cost to **`~₹32 Cr`** (`"Q1 will be about INR 20 crores. The full year number would be about INR 32 crores"`) and steady-state *beyond* FY28 to **`~₹25 Cr`**. The `₹25–30 Cr` figure for FY28 was earlier Q1 FY27 guidance on **`VIYASH_TR_2026-08-16.txt`, `PAGE 10`**. Additionally, the `53.7%` gross margin referenced in the same sentence is on `VIYASH_TR_2026-11-17.txt`, `PAGE 8` and `PAGE 13`, not `PAGE 15–16`.

2. **Three secured bullet loans totaling `₹2,933.18 Mn` all stated as maturing in `April 2027` (`citations_check.csv` row 35)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 195`, `PAGE 197` (Note 23, Non-current borrowings).
   - **Issue & Correction:** All three amounts (`IDFC First Bank ₹1,084.73 Mn` at `12.35%`, `Barclays Bank PLC ₹939.77 Mn` at `11.30%`, `Bank Sinopac Co Ltd ₹908.68 Mn` at `11.30%`), bullet terms, and share pledges (`PAGE 197`) match exactly, **but `Bank Sinopac Co Ltd` (`₹908.68 Mn`) does NOT state a maturity date ("April 2027") on `PAGE 195` or anywhere else in the documents** (`not in the documents`). Only IDFC First Bank and Barclays Bank PLC print `(Maturity - April 2027)` on `PAGE 195`; Note 53.4 (`PAGE 237`) merely shows total borrowings maturing in `1–2 years` of `₹2,936.74 Mn` (placing Bank Sinopac somewhere in FY28, Apr 2027–Mar 2028).

3. **Repeated Bank Sinopac `"April 2027"` maturity & rounded figures in Section 5 Question 2 (`citations_check.csv` row 90)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 195–197` (Note 23).
   - **Issue & Correction:** Repeats the unsupported `"April 2027"` maturity for Bank Sinopac (`not in the documents`), and rounds exact `₹2,933.18 Mn` (`₹293.32 Cr`) to `₹293 Cr` and `11.30%` to `11.3%`.

4. **APPCO `"+₹1,222 Mn swing equal to 39.2% of Group PAT"` & Form AOC-1 discrepancy (`citations_check.csv` row 8)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 100` (Form AOC-1), `PAGE 216–218` (Note 49), `PAGE 241` (Note 55).
   - **Issue & Correction:** Three discrepancies: (a) phrasing `"a +₹1,222 Mn swing equal to 39.2% of Group PAT"` misattributes APPCO's **FY26 PAT share** (`39.19%` of Group PAT `₹2,246.51 Mn` on `PAGE 216` Note 49) to the `+₹1,221.97 Mn` YoY swing (which equals `54.4%` of Group PAT); (b) Form AOC-1 on `PAGE 100` reports APPCO FY26 PAT as **`₹880.21 Mn`**, differing by `₹0.21 Mn` from **`₹880.42 Mn`** in Note 49 (`PAGE 216`) and Note 55 (`PAGE 241`); (c) exact Note 49 share is **`39.19%`** (rounded to `39.2%`). *(Vila Viña/Karizoo Note 49 rows appear on `PAGE 215`, within ±1 of cited `PAGE 216`, and sum to exact `₹488.57 Mn` as confirmed on `PAGE 241` Note 55.)*

5. **`FK Consulting, LLC` (`₹6.62 Mn`) stated as `"linked to NED Dr. Fabian Kausche"` (`citations_check.csv` row 63)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 125` (CG Report §10(b)), `PAGE 220–221` (Note 50.3).
   - **Issue & Correction:** All amounts (`₹6.62 Mn` to Mr. Gregory Andrews John on `PAGE 221`; `₹6.62 Mn` to `FK Consulting, LLC` on `PAGE 220`; `₹1.55 Mn` sitting fees/commission each on `PAGE 125`) and the March 30, 2026 resignation date match verbatim. However, **the link between `FK Consulting, LLC` and NED `Dr. Fabian Kausche` is `not in the documents`**—Note 50.1 (`PAGE 220`) lists `FK Consulting, LLC` under `"Other entities in which Company, KMP and/or its relative are interested"` without naming which KMP is connected. Additionally, neither `₹6.62 Mn` fee appears in Standalone Note 48.3 (`PAGE 325–327`), indicating subsidiary-level payments rather than payments by the standalone `"Company"` referenced in CG Report §10(a) (`PAGE 125`).

6. **Repeated unstated `FK Consulting, LLC` / NED link & rounded `₹1.32 Cr` in Section 5 Question 3b (`citations_check.csv` row 92)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 125` (CG Report §10(a)), `PAGE 220–221` (Note 50.3).
   - **Issue & Correction:** Same unstated `FK Consulting, LLC` link (`not in the documents`) and Consolidated-vs-Standalone nuance, plus strict rounding of exact `₹13.24 Mn` (`6.62 + 6.62 = ₹1.324 Cr`) to `₹1.32 Cr`.

7. **Alivira India inter-company loan (`₹4,739.71 Mn`) & `₹5,394.97 Mn` guarantees (`citations_check.csv` row 73)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 258` (CARO cl. 3(iii)), `PAGE 327–328` (Standalone Note 48).
   - **Issue & Correction:** Two discrepancies: (a) on `PAGE 328` (Note 48.4), total corporate guarantees of **`₹5,394.97 Mn`** cover **two** subsidiaries—**Alivira Animal Health Limited, India (`₹2,650.00 Mn`)** AND **Alivira Animal Health Limited, Ireland (`₹2,744.97 Mn`)**—not Alivira India alone; (b) the stated loan roll-forward does not tie (`3,967.50 + 415.00 + 396.89 = 4,779.39 ≠ 4,739.71`)—CARO cl. 3(iii)(a) (`PAGE 258`) shows net additions of **`₹772.20 Mn`** (consistent with `₹415.00 Mn` fresh loan plus net-of-10%-TDS interest of `₹357.20 Mn`, rather than gross interest `₹396.89 Mn` printed on `PAGE 326`, within ±1 of cited `PAGE 327`).

8. **Trade receivables ageing mixes net (`₹2,923.08 Mn`) and gross (`₹399.01 Mn`) bases (`citations_check.csv` row 27)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 186–187` (Note 13), `PAGE 236` (Note 53.3).
   - **Issue & Correction:** Both figures appear verbatim on the cited pages, but on inconsistent bases without disclosure: **`₹2,923.08 Mn`** (`PAGE 186` Note 13) is *undisputed considered-good* `<6 months` (gross `<6 months` including credit-impaired is **`₹2,924.48 Mn`**), whereas **`₹399.01 Mn`** (`PAGE 236` Note 53.3) is *gross including credit-impaired* `>6 months` (*undisputed considered-good* `>6 months` on `PAGE 186` is **`₹292.69 Mn`** = `258.63 + 30.16 + 3.90`).

9. **BioForLife Italia revenue cited as `~$10 Mn` (`citations_check.csv` row 36)**
   - **Cited:** `docs/VIYASH_TR_2026-08-16.txt`, `PAGE 17`; `docs/VIYASH_TR_2026-11-17.txt`, `PAGE 18`.
   - **Issue & Correction:** On `VIYASH_TR_2026-11-17.txt`, `PAGE 18`, Dr. Haribabu says `"like BioForLife, there are multiple products, still they do 10 million actually"` **without specifying currency** (`$` vs `€` is `not in the documents`). The quote `"I may not be able to give you that separately"` (`VIYASH_TR_2026-08-16.txt`, `PAGE 17`) and the absence of BioForLife purchase price/multiple/profitability (`not in the documents`) are exact.

10. **Minority buyout `"call/put terms... are not in the documents"` (`citations_check.csv` row 37)**
    - **Cited:** `docs/VIYASH_TR_2026-08-16.txt`, `PAGE 13`.
    - **Issue & Correction:** `"outer limit, I can say 2 years"` is exact on `VIYASH_TR_2026-08-16.txt`, `PAGE 13`, and pricing formulas / expected cash outflows are indeed `not in the documents`. However, a brief reference to buyback option terms DOES appear on **`VIYASH_TR_2026-05-22.txt`, `PAGE 9`** (`"We have option to buy back that. I think Spain -- Raja, correct me if I'm wrong, Spain by '28, I think there's option to buy back. And yes, we have option to exercise any time"`).

11. **`"9-entity Composite Scheme of Amalgamation"` (`citations_check.csv` row 2)**
    - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 89` (Board's Report §3), `PAGE 97` (§40(b)), `PAGE 243` (Note 57).
    - **Issue & Correction:** All dates (`Nov 18, 2025`, `Dec 16, 2025`, `Apr 1, 2025`, `Jan 8, 2026`) and transferor counts (`Viyash Life Sciences + 7 subsidiaries + Sequent Research = 9 transferors`) match verbatim, but the Composite Scheme encompasses **10 entities in total** (9 transferor companies merged into 1 transferee company, SeQuent Scientific Limited).

12. **Founder warrant performance hurdle termed `"USD MOIC"` (`citations_check.csv` row 57)**
    - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 230–231` (Note 52 II.B).
    - **Issue & Correction:** All numbers (`1,52,77,285` founder warrants, `=>2x` to `=>2.5x`, `17.5%–25% IRR`) and the FY25 removal of vesting hurdles match verbatim, but `PAGE 230` defines the multiple hurdle as **`overall aggregate return (OAR)`**, not `"MOIC"` (`MOIC` is used for ESOP 2022 on `PAGE 228`, not founder warrants on `PAGE 230`).

---

## C. `'partly'` — Off-Page / Incomplete Citations & Quote Splicing / Reordering (7 items)

1. **`56:100` share swap ratio missing from cited pages (`citations_check.csv` row 3)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 89–90` (§6), `PAGE 189` (Note 20).
   - **Issue & Correction:** Share counts `18,19,21,827` and `43,68,50,810` match verbatim on `PAGE 89–90` and `PAGE 189`, but the **`56:100` share exchange ratio** does not appear on `PAGE 89–90` or `PAGE 189` (±1); it is on **`PAGE 243` (Note 57)**.

2. **`₹34,203.06 Mn` and `+13.8% YoY` missing from cited `PAGE 54` (`citations_check.csv` row 6)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 13`, `PAGE 19–21`, `PAGE 54`; `docs/VIYASH_TR_2026-11-17.txt`, `PAGE 3`, `PAGE 8`.
   - **Issue & Correction:** `PAGE 54` (MD&A) prints rounded `34,203` and `14%`, not `34,203.06` or `13.8%`. Exact **`₹34,203.06 Mn`** is on **`PAGE 148`** (Consolidated P&L) and **`PAGE 204`** (Note 36); **`13.8%`** is on **`PAGE 7`** (Highlights of FY26) and `VIYASH_TR_2026-05-22.txt`, `PAGE 5` (`PAGE 88` prints `13.75%`). All other figures in this claim match verbatim on the cited pages.

3. **`59.6%` Adjusted EBITDA jump missing from cited `PAGE 31, 54, 149` (`citations_check.csv` row 11)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 31` (KPIs), `PAGE 54` (MD&A), `PAGE 149` (Cash Flow).
   - **Issue & Correction:** `₹7,025 Mn`, `20.5%`, `₹3,447.99 Mn`, and `₹3,229.13 Mn` match verbatim on the cited pages, but **`59.6%`** is not printed on `PAGE 31`, `54`, or `149` (computing from `7,025 / 4,400 - 1` yields `59.66%`). The printed **`59.6%`** appears on **`VIYASH_AR_2026-07-17.txt`, `PAGE 7` (Highlights)** and **`VIYASH_TR_2026-05-22.txt`, `PAGE 3` & `PAGE 6`**.

4. **BioForLife Oct 1, 2026 close & `"sizable acquisition"` missing from cited transcript pages (`citations_check.csv` row 24)**
   - **Cited:** `docs/VIYASH_TR_2026-08-16.txt`, `PAGE 13`; `docs/VIYASH_TR_2026-11-17.txt`, `PAGE 16`, `PAGE 22`.
   - **Issue & Correction:** BioForLife's October 1, 2026 closing date is NOT on `PAGE 16` or `PAGE 22` (±1)—it is on **`VIYASH_TR_2026-11-17.txt`, `PAGE 3`, `PAGE 4`, and `PAGE 8`**. Additionally, `PAGE 22` prints `"sizable next year"`, while the exact phrase **`"sizable acquisition"`** appears on **`PAGE 25`**.

5. **Carlyle exit quote spliced without ellipsis (`citations_check.csv` row 44)**
   - **Cited:** `docs/VIYASH_TR_2026-11-17.txt`, `PAGE 25`.
   - **Issue & Correction:** `second_opinion.md` quotes `"I can't give you Carlyle thoughts... I can't confirm, I can't do anything, but next 12 months, they're not going to do"`. On `PAGE 25`, the transcript reads `"I can't confirm, I can't do anything, but next 12 months, I don't see anything on that."` followed by two intervening sentences before `"At this point, what I know, next 12 months, they're not going to do."`—spliced together without an ellipsis between `"months,"` and `"they're"`.

6. **Spanish attribution of `₹49.13 Mn` NCI dividend missing from cited pages (`citations_check.csv` row 87)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 89` (§4), `PAGE 125–126`, `PAGE 132`, `PAGE 150`, `PAGE 194`.
   - **Issue & Correction:** Zero dividends for FY22–FY26 and `₹49.13 Mn` NCI dividends match verbatim, but none of the cited pages (±1) identify the `₹49.13 Mn` as paid specifically to **Spanish** minority holders—that attribution appears on **`PAGE 241` (Note 55)** (`Vila Vina Participacions, S.L.`: `(49.13)` vs Appco `-`). Also `₹78 Cr` and `₹29.5 Cr` round exact `₹780.06 Mn` and `₹294.95 Mn` without `~`.

7. **Reversed-order quote on debt repayment & unverified Bank Sinopac April 2027 maturity (`citations_check.csv` row 88)**
   - **Cited:** `docs/VIYASH_TR_2026-11-17.txt`, `PAGE 16`; `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 195`, `PAGE 197`.
   - **Issue & Correction:** `second_opinion.md` quotes `"there is no immediate idea to repay immediately... first priority is go for growth capex or acquisitions"`, reversing the actual order on `VIYASH_TR_2026-11-17.txt`, `PAGE 16` (`"our first priority is go for growth capex or acquisitions. So there is no immediate idea to repay immediately"`). Also repeats the unverified `"April 2027"` maturity for Bank Sinopac (`₹908.68 Mn` of `₹2,933.18 Mn`) on AR `PAGE 195`.

---

## D. `'partly'` — Strict Exact-Number Rounding Discrepancies Only (5 items)

Under the strict rule that numbers stated without an approximation marker (`~`) must match the document verbatim:

1. **ID pay jump for Mr. Milind Sarwate stated as `+84.6%` (`citations_check.csv` row 67)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 108` (Annexure 3).
   - **Exact figure:** **`84.62%`** on `PAGE 108` (Dr. Kamal Sharma's `120.00%` matches).

2. **FY26 CFO stated as `₹322.9 Cr vs ₹344.8 Cr` (`citations_check.csv` row 26)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 149` (Cash Flow); `docs/VIYASH_TR_2026-11-17.txt`, `PAGE 3`.
   - **Exact figures:** **`₹3,229.13 Mn`** (`₹322.91 Cr`) vs **`₹3,447.99 Mn`** (`₹344.80 Cr`) on AR `PAGE 149` (rounded to 1 decimal in Cr without `~`).

3. **Fully diluted share count components stated as `43.69 Cr`, `2.03 Cr`, `0.97 Cr`, `22.78 lakh` (`citations_check.csv` row 50)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 189` (Note 20), `PAGE 227`, `PAGE 231–233` (Note 52); `docs/VIYASH_TR_2026-08-16.txt`, `PAGE 5–6`.
   - **Exact figures:** **`43,68,50,810`** (`PAGE 189`), **`2,03,41,257`** (`PAGE 231–232`), **`97,48,846`** (`PAGE 227`), **`22,77,608`** (`PAGE 233`)—rounded without `~` (exact diluted sum = `47,99,40,913` ≈ `~47.99 Cr`). Also Dr. Haribabu's name as warrant holder is on `PAGE 90` and `PAGE 131`, not `PAGE 231–232`.

4. **Section 5 Question 1: Contract cost assets capitalized stated as `₹56.2 Cr` (`citations_check.csv` row 89)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 184–185` (Note 10).
   - **Exact figure:** **`₹561.63 Mn`** (`₹56.16 Cr`, rounded to `₹56.2 Cr` without `~`) on `PAGE 185`; amortization `₹5.30 Mn` (`₹0.53 Cr`) is exact.

5. **Section 5 Question 3a: Founder/new warrants stated as `1.53 Cr`, `97.94 lakh`, `2.03 Cr` (`citations_check.csv` row 91)**
   - **Cited:** `docs/VIYASH_AR_2026-07-17.txt`, `PAGE 230–232` (Note 52).
   - **Exact figures:** **`1,52,77,285`** (`PAGE 230`), **`97,94,205`** (`PAGE 231`), **`2,03,41,257`** (`PAGE 231–232`)—rounded without `~` (`₹181.94` is exact). Note also that the investor is named `CA Hull Investments` (not `"Carlyle"`) on `PAGE 230`.
