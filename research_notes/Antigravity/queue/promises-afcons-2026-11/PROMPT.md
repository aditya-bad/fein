Extract every forward-looking, measurable management promise (guidance, targets, dated milestones, capacity, capex, margins, debt, launches) from EACH transcript.
Write promises.jsonl, one JSON object per promise: {"call_date","speaker","quote"(verbatim),"category","metric","target","deadline","page_or_line"}.
Skip vague statements without a number or date. Also write summary.md: per call, count of promises and the 3 most important.

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (*.md, *.jsonl). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/AFCONS_TR_2025-02-18.txt
- docs/AFCONS_TR_2025-06-02.txt
- docs/AFCONS_TR_2025-08-13.txt
- docs/AFCONS_TR_2025-11-17.txt
- docs/AFCONS_TR_2026-02-16.txt
- docs/AFCONS_TR_2026-05-22.txt
- docs/AFCONS_TR_2026-08-13.txt
- docs/AFCONS_TR_2026-11-06.txt