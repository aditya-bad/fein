Extract every forward-looking, measurable management promise (guidance, targets, dated milestones, capacity, capex, margins, debt, launches) from EACH transcript.
Write promises.jsonl, one JSON object per promise: {"call_date","speaker","quote"(verbatim),"category","metric","target","deadline","page_or_line"}.
Skip vague statements without a number or date. Also write summary.md: per call, count of promises and the 3 most important. ALSO list guidance that management reaffirms or refers back to ("as we said earlier X", "within our target of X", "won't guide, but expect Y better than Z") and comparisons against a measurable base (e.g., H2 margin vs H1). For each item add "number_source": "management"|"analyst" (who first stated the number) and "publicly_reported": "yes"|"no" (is the metric one the company reports).

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (*.md, *.jsonl). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/JASH_TR_2025-02-19.txt
- docs/JASH_TR_2025-05-12.txt
- docs/JASH_TR_2025-08-14.txt
- docs/JASH_TR_2025-11-20.txt
- docs/JASH_TR_2026-02-20.txt
- docs/JASH_TR_2026-06-01.txt
- docs/JASH_TR_2026-08-18.txt
- docs/JASH_TR_2026-11-12.txt
Also in this folder (inputs, do not overwrite): agy_stdout.txt