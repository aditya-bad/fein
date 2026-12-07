# Pi verification of 3 numbers in agy's JKPAPER second opinion (cloud-20261207-2139-2)

Source: the AR text agy read, `agy-work/q/j10b49bc90b/docs/JKPAPER_AR_2026-08-12.txt`, which is pdftotext from `AR_30299_JKPAPER_2025_2026_U_4164909_12082026124227.pdf`.
Method: I used plain grep on the text only, with no agy. `=== PAGE n ===` is the PDF page; **p.NNN** is the printed AR page number at the foot of that page (agy cited printed pages).
Checked by Claude on the Pi, 07-Dec-2026.

## 1. "Excess Provision no longer required written back": **MATCH** (all 4 numbers and both note locations)

Standalone Note 28, PDF page 206 = **p.179**:
```
NOTE 28 : OTHER OPERATING REVENUES                    2025-26   2024-25 (Restated)
Insurance Charges Recovered                              2.22      2.99
Excess Provision no longer required written back        77.41     80.00
Miscellaneous Income *                                   7.78      6.61
TOTAL                                                   87.41     89.60
```
Consolidated Note 30, PDF page 280 = **p.253**:
```
NOTE 30 : OTHER OPERATING REVENUES                    2025-26   2024-25 (Restated)
Insurance Charges Recovered                              2.22      2.99
Excess Provision no longer required written back        85.43     80.00
Miscellaneous Income *                                  19.06     11.17
TOTAL                                                  106.71     94.16
```
Cash-flow statements: the same amounts are deducted as non-cash items.
- Standalone, PDF page 233: `Provision for earlier years no longer required (77.41) (80.00)`
- Consolidated, PDF page 301: `Provision for earlier years no longer required (85.43) (80.00)`

**What provisions these are:** the AR does not say. I searched 'written back', 'no longer required', 'write back', 'reversal of provision', 'excess provision', 'provision ... earlier/prior years' and 'other operating revenue'. The only hits are the 4 lines above plus the P&L line `Other Operating Revenue 28 87.41 89.60` (consolidated: `30 106.71 94.16`). The cash-flow label "Provision for earlier years" is the only description given. Context: the item is 89% of standalone other operating revenue. It recurs at about 80 cr a year, and the FY25 figure is the same 80.00 in both the standalone and consolidated accounts.

## 2. CARO vii(b) disputed income tax: **MATCH on 65.56 + 91.47**

The 157.03 total is not printed; it is agy's sum, and the sum is correct.
CARO annexure table (statute / nature / amount / period / forum), PDF page 173 = **p.146**:
```
Income Tax Act, 1961   Income Tax   65.56   AY 2020-21 ITAT
                                    91.47   AY 2023-24 CIT(A)
@ Net of pre-deposit
(Refer Note No. 36(a))
```
Standalone Note 36, PDF page 209 = **p.182**:
```
NOTE 36 : CONTINGENT LIABILITIES & COMMITMENTS (TO THE EXTENT NOT PROVIDED FOR)   Mar-26   Mar-25
Contingent Liabilities:
a) Claim against the company not acknowledged as debts #
   Excise duty/ Custom duty/Service tax/GST liability in respect of matter in appeals   14.50   18.36
   Sales tax/ VAT/Octroi liability in respect of matter in appeals                       1.28    1.57
   Other matters                                                                          7.66   24.59
b) Commitments:
   Contracts remaining to be executed on capital account (Net of Advances)              93.64  226.08
# In respect of certain disallowances and additions made by the income tax authorities, appeals are pending before the
appellate authorities and adjustments , if any, will be made after the same are finally determined.
```
Consolidated Note 40, PDF page 284 = **p.257**: identical a) lines (14.50 / 1.28 / 7.66) with the same `#` footnote. Commitments there are 99.75 (234.53).

**Flag, not judged:** CARO lists 157.03 cr of disputed income tax (net of pre-deposit) and points to Note 36(a). Note 36(a) has **no income-tax amount**, only the `#` footnote. Its total is 23.44 cr, against 157.03 cr in CARO.

## 3. 'Loan to Body Corporate': **MATCH** (133.00 standalone, 183.00 consolidated)

The borrower, interest rate and purpose are **not named** anywhere in the AR, except "general business purpose".

Standalone Note 5, PDF page 198 = **p.171**:
```
NOTE 5 : NON CURRENT FINANCIAL ASSETS - LOANS              Mar-26   Mar-25 (Restated)
Unsecured considered good :-
Loans to related parties (Subsidiaries)-at amortised cost
   JKPL Packaging Products Limited                          60.50    33.50
   Borkar Packaging Private Limited                         20.00     -
   Songadh Infrastructure & Housing Limited                  1.00     1.00
   The Sirpur Paper Mills Limited                           50.00     -
Loans to Other (at amortised cost)
   Body Corporate                                          133.00     -
   Others                                                   15.00    15.00
TOTAL                                                      279.50    49.50
```
Consolidated Note 6, PDF page 268 = **p.241**:
```
NOTE 6 : NON CURRENT FINANCIAL ASSETS - LOANS   Mar-26   Mar-25 (Restated)
Unsecured considered good :- At Amortised Cost
Loan to Body Corporate                          183.00     7.00
Loan to Others                                   15.00    15.00
TOTAL                                           198.00    22.00
```
Standalone Note 39(ii), s.186(4) disclosure, PDF page 210 = p.183:
```
The company has given loan to Subsidiaries amounting to Rs. 47.00 Crore (Previous year Rs. 14.50 Crore ) and other parties
amounting to Rs. 133 Crore (Previous year Rs.NIL) for general business purpose.
```
CARO iii(a)–(c), PDF page 171 = **p.144**:
```
A. Aggregate amount granted / provided during the year:  - Subsidiaries Rs. 47.00 Crores  - Others Rs. 133.00 Crores
B. Balance outstanding as at balance sheet date:           - Subsidiaries Rs. 47.00 Crores  - Others Rs. 133.00 Crores
(b) ... terms and conditions of the grant of all the above-mentioned loans are, in our opinion, prima facie, not prejudicial
    to the Company's interest.
(c) ... the schedule of repayment of principal and payment of interest has been stipulated and the repayments ... regular
```
Directors' report, PDF page 103: it says only that the s.186 particulars and the purpose "are given in the financial statements".

Other searches: 'body corporate' finds only the two note lines and a director-declaration boilerplate line. 'inter corporate loan/deposit' and 'ICD' find only the AOC-2 line for Sirpur Paper Mills ("interest on ICD"), which is a subsidiary and not the 133.

The consolidated figure is 50 cr higher (183 − 133). The text does not say who lent or borrowed that 50. Loans to subsidiaries such as Sirpur should cancel out in the consolidated accounts, so the 50 is probably a loan from a subsidiary to an outside body corporate. That is an unverified inference; the AR does not name the borrower.

Side note, not judged: the Note 39 table on PDF page 209 shows Sirpur at 50.00 / 50.00 for Mar-26 and Mar-25. Note 5 shows Sirpur at 50.00 / "-". The Mar-25 figure may have been classified as current then; I did not check the current-loans note.
