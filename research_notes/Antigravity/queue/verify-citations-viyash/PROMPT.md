second_opinion.md (in this folder) was written from the documents in ./docs. For EVERY claim that cites a page, open that page (±1) in the docs and write citations_check.csv: claim (short), cited_page, quote_or_number, found (yes/no/partly), page_found, note. Then summary.md: totals by result, and a list of every 'no' or 'partly' with the correct page/number if you found it. Be strict: a number must match exactly.

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (*.md, *.csv). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/VIYASH_AR_2026-07-17.txt
- docs/VIYASH_TR_2026-02-09.txt
- docs/VIYASH_TR_2026-05-22.txt
- docs/VIYASH_TR_2026-08-16.txt
- docs/VIYASH_TR_2026-11-17.txt
Also in this folder (inputs, do not overwrite): second_opinion.md