# Verification Audit Summary (`lenders.csv`)

## 1. Audit Scope & Sampling Methodology

- **Input audited:** `lenders.csv` (15 FY2016 Indian banks & NBFCs × 10 financial fields = 150 lender-field entries).
- **Population of cited entries:** 145 of 150 entries have a non-empty cited page number (`*_page`); 5 entries are `not in document` with no cited page (`511243_CHOLAFIN` `restructured_pct`, `533519_LTFH` `top20_conc_pct` and `restructured_pct`, `535322_REPCO` `top20_conc_pct`, `539874_UJJIVAN` `restructured_pct`).
- **Random sampling (seed 29):** 40 distinct lender-field rows were drawn without replacement from the 145 cited entries (0-indexed in `lenders.csv` row-major order) using the deterministic linear congruential generator `x_{k+1} = (75 * x_k + 74) mod 65537` initialized at `x_0 = 29`, mapping `idx = x_k mod 145` (skipping duplicates). The resulting sample covers **14 of 15 lenders** and **all 10 fields**.
- **Verification procedure:** For each of the 40 sampled rows, the cited page `n` (`=== PAGE n ===`) and adjacent pages `n-1` and `n+1` in the corresponding `./docs/*_AR_FY2016.txt` file were re-read directly. Full row-level results are recorded in `verify.csv`.

## 2. Verdict Definitions

- **`match`**: The CSV value is directly confirmed on the cited page (±1) — either printed verbatim (including confirmed absence of Commercial Paper borrowings on Schedule 4 for `not in document` rows) or accurately computed solely from figures present on the cited page (±1).
- **`wrong`**: The cited page (±1) directly contradicts the CSV value (transcription error, wrong column/year, or arithmetic error).
- **`not on page`**: Neither the reported value nor the complete set of inputs required to compute it appears on the cited page (±1) (specifically, multi-page computed ratios where only the numerator is on the cited page and the denominator is on a different page outside ±1).
- **`ambiguous`**: The cited page (±1) contains relevant figures, but the CSV value relies on an off-page adjustment or a proxy definition that diverges from a straightforward reading of the cited page (±1) or from other lenders in `lenders.csv`.

## 3. Overall Error Rate & Breakdown by Field

| Field | Sampled (`n`) | `match` | `wrong` | `not on page` | `ambiguous` | Hard Error Rate (`wrong / n`) | Non-Match Rate (`(n - match) / n`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `gnpa_pct` | 7 | 7 | 0 | 0 | 0 | 0.0% | 0.0% |
| `nnpa_pct` | 1 | 1 | 0 | 0 | 0 | 0.0% | 0.0% |
| `crar_pct` | 1 | 1 | 0 | 0 | 0 | 0.0% | 0.0% |
| `tier1_pct` | 5 | 5 | 0 | 0 | 0 | 0.0% | 0.0% |
| `alm_liab_lt1y` | 5 | 5 | 0 | 0 | 0 | 0.0% | 0.0% |
| `cp_share_pct` | 3 | 3 | 0 | 0 | 0 | 0.0% | 0.0% |
| `top20_conc_pct` | 3 | 3 | 0 | 0 | 0 | 0.0% | 0.0% |
| `alm_liquid_lt1y` | 5 | 2 | 0 | 0 | 3 | 0.0% | 60.0% |
| `credit_cost_pct` | 3 | 0 | 0 | 3 | 0 | 0.0% | 100.0% |
| `restructured_pct` | 7 | 0 | 0 | 6 | 1 | 0.0% | 100.0% |
| **Total** | **40** | **27** | **0** | **9** | **4** | **0.0%** | **32.5%** |

### Key Headline Metrics

- **Hard factual/arithmetic error rate (`wrong`):** **0 / 40 (0.0%)**. Every single verbatim figure, single-page ALM/borrowing sum, and font-shifted decoded figure (in `docs/UJJIVAN_AR_FY2016.txt`) matched the underlying annual report text exactly.
- **Strict page-level match rate (`match`):** **27 / 40 (67.5%)**.
- **Strict page-level non-match rate (`wrong` + `not on page` + `ambiguous`):** **13 / 40 (32.5%)**, consisting entirely of **9 `not on page` (22.5%)** and **4 `ambiguous` (10.0%)** rows concentrated in just three derived/computed fields: `credit_cost_pct`, `restructured_pct`, and `alm_liquid_lt1y`.

## 4. Field-by-Field Findings

### Zero-Error Fields (7 fields; 25 / 25 `match`)

1. **`gnpa_pct` (7/7 `match`):** All 7 sampled entries match verbatim on their exact cited PDF pages: `532121_DENABANK` 9.98% (p. 228, Note 18.31), `532418_ANDHRABANK` 8.39% (p. 268, Note 3.9), `532505_UCOBANK` 15.43% (p. 139, Pillar III g), `533171_UNITEDBNK` 13.26% (p. 218, Pillar III (h)), `533519_LTFH` 3.05% consolidated 150-DPD (p. 15, CMD Letter), `539874_UJJIVAN` 0.15% (p. 12, MD Letter), and `590071_SUNDARMFIN` 2.08% (p. 11, Board's Report).
2. **`nnpa_pct` (1/1 `match`):** `590071_SUNDARMFIN` 0.92% matches verbatim on p. 109 (Note 27.16).
3. **`crar_pct` (1/1 `match`):** `532401_VIJAYABANK` 12.58% (Basel III) matches verbatim on p. 260 (Note 10(i), also p. 259).
4. **`tier1_pct` (5/5 `match`):** All 5 sampled entries match verbatim on their exact cited PDF pages: `500111_RELCAPITAL` 20.03% (p. 96, Note 41 V), `532418_ANDHRABANK` 8.81% solo Tier 1 CRAR (p. 70, Pillar III (e)), `532652_KTKBANK` 10.56% (p. 82, Note 1.1), `533519_LTFH` 65.42% (p. 131, Note 24.14(1)), and `535322_REPCO` 20.77% (p. 83, Note 21(xvi)(a)).
5. **`alm_liab_lt1y` (5/5 `match`):** All 5 sampled entries are exact sums of all `<= 1 year` deposit and borrowing maturity buckets on the cited ALM table page: `500111_RELCAPITAL` 7,929 INR crore (p. 99), `532121_DENABANK` 69,488.47 INR crore (p. 219), `532401_VIJAYABANK` 86,038.61 INR crore (p. 269), `532505_UCOBANK` 125,931.44 INR crore (p. 100), and `532772_DCBBANK` 8,510.87 INR crore across 8 `<= 1y` buckets (p. 86). For the four banks, the memorandum Foreign Currency Liabilities row is appropriately excluded (matching Balance Sheet Schedule 3/4 totals).
6. **`cp_share_pct` (3/3 `match`):** `532505_UCOBANK` (p. 72, Schedule 4) and `532652_KTKBANK` (p. 75, Schedule 4) confirm no Commercial Paper borrowing (`not in document`; in UCO Bank, CP appears only under Investments on pp. 82 and 166; in Karnataka Bank, "commercial paper" does not appear at all). `590071_SUNDARMFIN` 8.2% (`8.20%`) is verified directly on p. 111 (Para 9BB Schedule item (1)): CP `1,034,53.01` / Total item (1) `12,620,15.43` = `8.197%` (note: excluding Public & Corporate Deposits of `2,246,27.49` lakhs from the denominator would give `9.97%`).
7. **`top20_conc_pct` (3/3 `match`):** All 3 sampled entries match the Concentration of Exposures % verbatim on the cited page: `511243_CHOLAFIN` 0.89% (p. 143, Note 36 ix & x), `539874_UJJIVAN` 0.04% decoded from font-shifted digits in Note 25.9.2 (p. 178; Note 25.9.1 Advances concentration is 0.03%), and `590071_SUNDARMFIN` 3.21% (p. 108, Note 27.13; Advances is 1.71% and Deposits is 3.83% on the same page).

### Fields with Non-Match Verdicts (3 fields; 13 / 15 non-match)

1. **`credit_cost_pct` (0/3 `match`, 3/3 `not on page` — 100.0% non-match, 0.0% hard error):**
   - None of the sampled annual reports directly publish a headline credit-cost percentage on the cited Provisions note page. In all three sampled rows — `500111_RELCAPITAL` (0.48%, p. 80 Note 27), `532121_DENABANK` (3.38%, p. 226 Note 18.17), and `539874_UJJIVAN` (0.61%, p. 173 Note 24) — the cited page accurately contains the P&L provision numerator (`100` INR crore, `2,724.07` INR crore, and `252,722,624` INR, respectively), but neither the ratio nor the average-advances denominator appears within ±1 page.
   - **Definitional inconsistency observed on cited pages:** `500111_RELCAPITAL` (p. 80) excludes `49` INR crore of "Provision and loss on repossessed stock" on the same table, and `532121_DENABANK` (p. 226) uses only NPA provisions (`2,724.07` crore) while excluding standard-asset, restructured-NPV, and FITL reversals (`-15.02`, `-162.64`, `-74.11` crore) on the same table.

2. **`restructured_pct` (0/7 `match`, 6/7 `not on page`, 1/7 `ambiguous` — 100.0% non-match, 0.0% hard error):**
   - In all 6 bank rows — `532209_JKBANK` (5.0%, p. 69 Note 13: `2,624.74` Cr), `532401_VIJAYABANK` (2.28%, pp. 266–267 Note 10(vi)(b)-(c): `2,067.31` Cr), `532418_ANDHRABANK` (8.19%, p. 246 Note 1.4.2: `11,169.54` Cr), `532505_UCOBANK` (3.95%, p. 98 Note 4.2: `5,350.44` Cr), `532652_KTKBANK` (4.51%, p. 86 Note 1.4.2: `1,546.69` Cr), and `532772_DCBBANK` (0.34%, p. 80 Note 5.6: `44.92` Cr) — the closing Standard Restructured Advances numerator is confirmed verbatim on the cited page, but neither the percentage nor the Gross Advances denominator is within ±1 page (for `KTKBANK`, p. 87 provides *Net* Advances of `33,902.45` Cr which would give 4.56% rather than 4.51%; for `DCBBANK`, p. 79 contains FY2015 advances rather than FY2016).
   - `535322_REPCO` (2.72%, p. 84) is **`ambiguous`**: both the numerator (`Rs. 209.49 crore`, p. 84 Note 21(xxi)) and the Gross Advances denominator (`Rs. 7,691.19 crore`, p. 83 ALM table, within ±1) are present and yield `2.72%`, but Note 21(xxi) describes these as Tamil Nadu flood-rephased advances (3–6 month repayment holiday) classified as Performing under NHB Directions rather than a formal Restructured Accounts disclosure.

3. **`alm_liquid_lt1y` (2/5 `match`, 3/5 `ambiguous` — 60.0% non-match, 0.0% hard error):**
   - `535322_REPCO` (`499.32` Rs. crore, p. 83) and `539874_UJJIVAN` (`37,793,436,164` INR, p. 176, decoded from font-shifted digits and verified against the plaintext total `50,643,879,629`) match their cited ALM tables exactly using `Advances <= 1y + Investments <= 1y` only.
   - By contrast, `500111_RELCAPITAL` (`7,695` vs ALM table `6,200` on p. 99), `532121_DENABANK` (`18,729.72` vs ALM table `13,351.83` on p. 219), and `532401_VIJAYABANK` (`26,017.48` vs ALM table `19,397.93` on p. 269) are **`ambiguous`** because `lenders.csv` added Balance Sheet Cash & RBI / Bank balances pulled from off-page Balance Sheet notes (`+1,495` from p. 78, `+5,377.89` from p. 204, and `+6,619.55` from p. 240 — all outside ±1 page), creating both an off-page verification gap and cross-lender definitional inconsistency with lenders that used the ALM table alone.

## 5. Recommendations for Downstream Use

1. **Directly reported fields (`gnpa_pct`, `nnpa_pct`, `crar_pct`, `tier1_pct`, `top20_conc_pct`), `alm_liab_lt1y`, and `cp_share_pct`** showed **0% errors and 100% page-level verifiability** in this 40-row audit (including successful decoding of font-shifted PDF text in `docs/UJJIVAN_AR_FY2016.txt`).
2. **Standardize `alm_liquid_lt1y` across lenders** (either strictly ALM table `<= 1y` assets for all 15 lenders, or consistently adding unrestricted Cash & Bank balances — excluding CRR where applicable — and citing both pages).
3. **Record multi-page citations (numerator page + denominator page)** for computed ratios (`credit_cost_pct`, `restructured_pct`) so single-page citation checks can verify both components without flagging off-page denominators as `not on page`.
