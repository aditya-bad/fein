NOTE FOR THE RECORD: this run is NOT blind - FEIN's own deep dive #12 on JKPAPER was already public in our repo when this ran (you were not given it). Write the line 'NON-BLIND RUN: FEIN dive #12 was public before this run' as the first line of every output file.

Extract every forward-looking, measurable management promise (guidance, targets, dated milestones, capacity, capex, margins, debt, launches) from EACH transcript.
Write promises.jsonl, one JSON object per promise: {"call_date","speaker","quote"(verbatim),"category","metric","target","deadline","page_or_line"}.
Skip vague statements without a number or date. Also write summary.md: per call, count of promises and the 3 most important. ALSO list guidance that management reaffirms or refers back to ("as we said earlier X", "within our target of X", "won't guide, but expect Y better than Z") and comparisons against a measurable base (e.g., H2 margin vs H1). For each item add "number_source": "management"|"analyst" (who first stated the number) and "publicly_reported": "yes"|"no" (is the metric one the company reports).

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (*.md, *.jsonl). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/JKPAPER_AR_2026-08-12.txt
- docs/JKPAPER_TR_2022-05-24.txt
- docs/JKPAPER_TR_2022-08-06.txt
- docs/JKPAPER_TR_2023-05-24.txt
- docs/JKPAPER_TR_2024-05-27.txt