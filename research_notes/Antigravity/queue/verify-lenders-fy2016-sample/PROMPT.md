The folder ../../../fein/research_notes/Antigravity/lenders-2026-11 is NOT available to you; instead the Pi will place two inputs here before this job runs: lenders.csv (values extracted earlier, with page numbers) and the FY2016 annual-report text files (docs/). Pick 40 rows at random (seed 29), and for each re-read the cited page (±1) and write verify.csv: lender, field, value_in_csv, value_found, page_found, verdict (match | wrong | not on page | ambiguous), note. Then summary.md with the error rate by field.

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (*.md, *.csv). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/ANDHRABANK_AR_FY2016.txt
- docs/CHOLAFIN_AR_FY2016.txt
- docs/DCBBANK_AR_FY2016.txt
- docs/DENABANK_AR_FY2016.txt
- docs/IFCI_AR_FY2016.txt
- docs/JKBANK_AR_FY2016.txt
- docs/KTKBANK_AR_FY2016.txt
- docs/LTFH_AR_FY2016.txt
- docs/RELCAPITAL_AR_FY2016.txt
- docs/REPCO_AR_FY2016.txt
- docs/SUNDARMFIN_AR_FY2016.txt
- docs/UCOBANK_AR_FY2016.txt
- docs/UJJIVAN_AR_FY2016.txt
- docs/UNITEDBNK_AR_FY2016.txt
- docs/VIJAYABANK_AR_FY2016.txt
Also in this folder (inputs, do not overwrite): lenders.csv