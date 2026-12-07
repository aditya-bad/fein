# Pi verification of agy's PGIL second-opinion claims (cloud-20261207-2218-5)

Source: the AR text agy read, `agy-work/q/j50f45e52a6/docs/PGIL_AR_2026-06-25.txt` (Annual Report 2025-26). It is the only AR text in the folder, alongside 4 call transcripts.
Method: I used plain grep on the text only, with no agy. `=== PAGE n ===` is the PDF page; "p.NNN" is the printed page number at the foot of that page. **All AR figures are in ₹ lakh**; 100 lakh = 1 crore.
Checked by Claude on the Pi, 07-Dec-2026.

| # | Claim | Result |
|---|---|---|
| 1 | FCTR ₹85.77 cr inside CFO; CFO 398.34 cr | **MATCH** |
| 2 | DB-level audit trail off at the holding company and 1 Indian subsidiary; 1 subsidiary keeps manual books | **MATCH** |
| 3 | MD (Pulkit Seth) is a member of the Audit Committee | **MISMATCH on the name.** The MD is **Pallab Banerjee**, who *is* a member (inducted 06-Feb-2026). Pulkit Seth is Vice-Chairman and a non-executive director, and is not on the committee. |
| 4 | Gogreen: PBT −23.97, net worth −12.96, loan given 34.85, closing 33.44 | **MATCH** (all four) |
| 5 | Standalone other income 77.64 incl. dividends 42.73; PBT before exceptional 78.95 | **MATCH** |

## 1. Consolidated cash flow: **MATCH**
The operating section on PDF page 245 is printed as p.274. agy's page reference is right. The section in full, in ₹ lakh:
```
Cash Flows From Operating Activities                                   FY26          FY25
Profit before tax                                                  30,930.38     26,733.29
Adjustments to reconcile profit before tax to net cash flows:
Profit on sale of current investment - Mutual Fund                   (456.55)      (710.57)
Rental Income                                                        (657.05)      (875.09)
Interest Income                                                    (1,768.21)    (1,042.53)
Interest Paid and other borrowing cost                              10,311.61      9,905.28
Depreciation and amortization                                        8,727.17      7,521.51
Unwinding of discount on security deposit - Expense                     10.82         13.25
Sundry balances written back                                           (39.25)        (2.39)
Provision written back                                                 (21.45)       (37.99)
Gain on lease modification                                             (57.71)       (35.32)
Sundry balance written off                                             223.45           -
Net Unrealised Forex (Gain)/Loss                                      (316.33)       896.37
Grant Amortised during the year                                         (1.00)        (1.00)
Amortisation of deferred Rental Income                                 (11.72)       (14.78)
Unwinding of discount on security deposits - Income                    (50.85)       (36.72)
Dividend Income                                                           -           (0.22)
Fair value loss /(gain) on financial assets measured at FVTPL          (53.34)       (75.75)
Insurance claim received                                                  -          (34.34)
Stock compensation expenses                                            395.66        717.54
Foreign currency translation reserve                                 8,577.43     (1,216.36)
Operating Profit Before Working Capital Changes                     55,743.06     41,704.18
Changes In Operating Assets And Liabilities:
(Increase)/Decrease in other non-current financial assets             (250.37)       396.15
(Increase)/Decrease in other non-current assets                        336.44       (162.59)
(Increase)/Decrease in Inventories                                 (17,734.71)   (20,239.53)
(Increase)/Decrease in Trade Receivables                            (7,715.99)       846.60
(Increase)/Decrease in other current financial assets               (2,544.75)       366.25
(Increase)/Decrease in other current assets                           (859.84)    (1,910.49)
Increase/(Decrease) in other non-current financial liabilities         (42.32)    (1,633.85)
Increase/(Decrease) in non-current provisions                        1,629.74        480.35
Increase/(Decrease) in other non-current liabilities                    (6.61)          0.05
Increase/(Decrease) in Trade Payables                               13,677.69       (595.81)
Increase/(Decrease) in other current financial liabilities             649.53       (112.65)
Increase/(Decrease) in current provisions                              158.25        482.92
Increase/(Decrease) in other current liabilities                       647.07      1,562.49
Cash Generated From Operations                                      43,687.19     21,184.07
Direct Tax paid (Net of Refunds)                                    (3,976.64)    (3,157.75)
Cash flow before exceptional items                                  39,710.55     18,026.32
Exceptional items                                                      123.08       (387.64)
Net Cash Inflow From/(Used In) Operating Activities (A)             39,833.63     17,638.68
```
The FCTR line is 8,577.43 lakh = **₹85.77 cr**, added inside "Operating Profit Before Working Capital Changes". CFO is 39,833.63 lakh = **₹398.34 cr**. Without the FCTR line, CFO would be about ₹312.6 cr. That is simple arithmetic and does not judge whether the line is correctly classified.

The working-capital lines also explain much of the CFO. Trade payables went up by ₹136.8 cr, which added cash. Inventories (−177.3) and receivables (−77.2) used cash.

## 2. Audit trail: **MATCH**
Standalone auditor's report, clause 2(f), PDF page 164 (S.R. Dinodia & Co. LLP):
```
f) Based on our examination which included test checks, the Company has used accounting software for maintaining its books of
   account which have feature of recording audit trail (edit log) facility for all relevant transactions recorded in the software.
   However, audit trail feature at the database level is not enabled to log any direct data changes for the accounting software
   used for maintaining the books of account.
   Further, audit trail (edit log) facility was operated throughout the year for the accounting software, we did not come across
   any instance of audit trail feature being tampered with and the audit trail has been preserved ...
```
Consolidated auditor's report, PDF pages 239–240 = p.268–269:
```
... the Holding Company and subsidiaries have used accounting software for maintaining its books of account which have a feature of
recording audit trail (edit log) facility, audit trail has been operated throughout the year ... except for the instances mentioned below:
i.  In the case of Holding Company, the feature of recording audit trail (edit log) facility: At the database level is not enabled
    to log any direct data changes for the accounting software used for maintaining the books of account.
ii. In case of subsidiaries incorporated in India, in one subsidiary the feature of recording audit trail (edit log) facility at the
    database level is not enabled to log any direct data changes for the accounting software used for maintaining the books of
    account while in one subsidiary, the books of account are maintained manually, therefore, assessment and reporting under Rule
    11(g) of the Companies (Audit and Auditors) Rules, 2014 is not applicable.
```
The subsidiaries are not named. Note 50 "Audit Trail" (PDF page ~229) repeats the database-level exception for the Company.

## 3. MD on the Audit Committee: **MISMATCH (wrong person; the substance holds)**
Corporate-governance report, Audit Committee, PDF page 143 (the facing page 142 is printed p.171):
```
The Audit Committee comprises of the following members as on March 31, 2026:
Name of the Members      Designation
Mr. Abhishek Goyal       Chairman
Mr. Ashwini Agarwal      Member
Ms. Neha Khanna          Member
Mr. Pallab Banerjee*     Member
*Inducted as member by the Board of Directors on February 06, 2026
```
pdftotext split the two-column layout. The "Chairman / Member" labels sit under the names, and I read Goyal as Chairman from the order, so treat that one label as unverified.

Who holds which role, from the board table on PDF page 157:
```
1 Dr. Deepak Kumar Seth   Chairman and Non-Executive Director         00003021
2 Mr. Pulkit Seth         Vice-Chairman and Non-Executive Director    00003044
3 Mrs. Shifalli Seth      Non-Executive Director                      01388430
4 Mr. Pallab Banerjee     Managing Director                           07193749   (appointed October 01, 2021)
```
The CG report, PDF page 139, says the same: "Mr. Pulkit Seth  Promoter – Vice-Chairman & NED". A page-11 graphic in the AR lists Seth family names next to the "Audit Committee" heading. It is a multi-committee layout and does not list members, so the CG report table above is the authority.

The point that an executive director sits on the Audit Committee is right; agy just named the wrong person. It is the MD, Pallab Banerjee, a non-promoter added in Feb-2026. A promoter is not on the committee.

## 4. Gogreen Apparel: **MATCH**
AOC-1, PDF page 308, in ₹ lakh:
```
2 Gogreen Apparel Limited (Formerly 'SBUYS ...')  20/9/2019  31-Mar-26  R  NA  Share capital 2.50  Reserves (1,298.33)
  Total assets 6,368.83  Total liabilities 7,664.66  Investments -  Turnover 2,473.43  Profit/Loss before taxation (2,397.45)
  ...  (1,794.56) ...  100.00%  ...  Total comprehensive income (1,796.84)
```
- PBT: (2,397.45) lakh = **−₹23.97 cr** (MATCH).
- Net worth: 2.50 + (1,298.33) = (1,295.83) lakh = **−₹12.96 cr** (MATCH). This equals total assets minus total liabilities: 6,368.83 − 7,664.66 = −1,295.83.

Standalone related-party note, PDF page 230 = p.260 region:
```
Loan Given (after reinstatement)
   GoGreen Apparel Limited          3,485.00   1,260.00
```
PDF page 231 (Section 186 disclosure):
```
Loan to subsidiary: Gogreen Apparel Limited
   Closing Balance as at the year end                   3,344.00   857.82
   Maximum amount outstanding at any time during the year  3,390.71   1,100.00
(GoGreen Apparel Limited has utilised the loan for meeting operating and working capital requirements.
 It carries an average rate of interest at 7.25% p.a.)
```
Loan given 3,485.00 lakh = **₹34.85 cr**, and closing 3,344.00 lakh = **₹33.44 cr** (both MATCH). The parent lent about ₹34.85 cr in FY26 to a subsidiary with negative net worth and turnover of ₹24.7 cr. That is an observation, not a judgement.

## 5. Standalone other income and PBT: **MATCH**
Standalone P&L, PDF page 172, in ₹ lakh:
```
I   Revenue from operations          29   1,08,128.83   1,19,616.36
II  Other income                     30       7,763.79      5,515.02
...
V   Profit/ (loss) before exceptional items and tax (III-IV)   7,895.48   5,769.62
VI  Exceptional Items [(gain)/loss]  37       103.84       (525.00)
VII Profit/ (loss) before tax (V-VI)          7,791.64      6,294.62
```
Note 30, Other income, PDF page 211 = p.240:
```
Dividend Income                                  4,272.57   2,228.29
...                                    (total)   7,763.79   5,515.02
```
Related-party note, PDF page 230: the dividend came from Norp Knit Industries Limited (2,311.12) and Pearl Global (HK) Limited (1,961.45). Both are subsidiaries.

The figures: other income ₹77.64 cr, dividends ₹42.73 cr, PBT before exceptional ₹78.95 cr; all MATCH. Dividends from subsidiaries are about 54% of standalone PBT before exceptional items. That is arithmetic and does not judge anything.
