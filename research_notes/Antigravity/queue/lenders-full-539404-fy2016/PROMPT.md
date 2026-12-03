The file under ./docs is a public annual report of an Indian lender (539404_SATINCREDITCARENET) for the financial year ending 31 March 2016.
Page breaks are marked '=== PAGE n ==='; pages tagged [OCR] were read by OCR (check numbers carefully).
Extract ONLY values PRINTED in the report, as at 31 March 2016 (standalone unless only consolidated is given), each with the
PAGE number and a short verbatim snippet:
gnpa_pct (gross NPA % of gross advances), nnpa_pct (net NPA %), crar_pct (capital adequacy ratio %), tier1_pct (Tier-1 %, or CET1 %
if that is what is printed; say which), alm_liab_lt1y (total liabilities maturing within 1 year from the maturity-pattern / ALM
table: give the bucket totals you added, with unit), alm_assets_lt1y (total assets maturing within 1 year from the same table),
cp_share_pct (commercial paper as % of total borrowings: give the printed CP amount and total borrowings, both with pages),
top20_conc_pct (top-20 borrowers' share of total advances/exposure, or top-20 depositors' share of deposits; say which).
If a value is not printed, write "not in document". Do not estimate.
Write extract.json in this folder: {"lender": "539404_SATINCREDITCARENET", "fy": "FY2016", "fields": {<name>: {"value": ..., "unit": ...,
"page": n, "snippet": "...", "note": "..."}}, "notes": "..."}.

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (extract.json, *.md). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/539404_SATINCREDITCARENET_AR_FY2016.txt