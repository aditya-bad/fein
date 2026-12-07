You are transcribing shareholder vote results from BSE filings (scrutinizer reports / voting results under SEBI LODR Reg. 44) of Indian listed companies, 2017-2021. resolutions.csv in this folder lists the resolutions to transcribe (company, BSE scrip code, meeting date, resolution number and text) and which text files under ./docs hold that meeting's vote-result filings. Many pages are OCR of scans (marked [OCR]) - OCR errors are possible; read digits carefully.
For EACH row of resolutions.csv, find that resolution's vote table and copy the numbers exactly as printed. Write transcription.csv with columns: row, company, meeting_date, res_no, category (promoter / public-institutions / public-non-institutions / total, one line per category shown), shares_held, votes_polled, pct_polled, votes_for, votes_against, pct_for_of_polled, pct_against_of_polled, invalid_or_abstain, doc, page, ocr (yes/no), confidence (high/medium/low), note.
Also add a derived line per resolution with category 'non-promoter (derived)': non-promoter for = institutions for + non-institutions for; against likewise; turnout = (institutions polled + non-institutions polled) / (institutions held + non-institutions held). Show the formula inputs in note.
Rules: copy, don't compute, except the derived line. If a number is illegible write 'illegible' and quote what you see in note. If the resolution's table is not in the documents write one line with note 'not in the documents' and the files/pages you searched. If the resolution number in the filing differs from resolutions.csv, match by resolution text and say so in note. Do not guess; do not use outside knowledge.
Also write summary.md: one line per row (found / partial / not found, doc + page), a list of every low-confidence or illegible cell, and at the top the model name and reasoning effort you ran with.

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (*.md, *.csv). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/500185_2019-09-09_7f89a15a.txt
- docs/532144_2020-03-18_af65944e.txt
- docs/532527_2020-04-01_18de7091.txt
- docs/532778_2017-12-22_d6c19a46.txt
- docs/532778_2017-12-22_d9632aaf.txt
- docs/533261_2017-09-28_fb8d4b89.txt
- docs/533326_2020-09-30_928e0730.txt
- docs/533326_2020-09-30_d0beee3e.txt
- docs/533326_2020-09-30_d4bb10e0.txt
- docs/533326_2021-03-25_2a340c0d.txt
- docs/533326_2021-03-25_a4e07da7.txt
Also in this folder (inputs, do not overwrite): resolutions.csv