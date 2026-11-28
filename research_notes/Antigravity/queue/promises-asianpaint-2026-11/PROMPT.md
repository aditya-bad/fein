Extract every forward-looking, measurable management promise (guidance, targets, dated milestones, capacity, capex, margins, debt, launches) from EACH transcript.
Write promises.jsonl, one JSON object per promise: {"call_date","speaker","quote"(verbatim),"category","metric","target","deadline","page_or_line"}.
Skip vague statements without a number or date. Also write summary.md: per call, count of promises and the 3 most important.

The documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. Write your outputs as files in this folder (*.md, *.jsonl). Quote page/section for every claim; write 'not in the documents' instead of guessing.
Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.
Files:
- docs/ASIANPAINT_TR_2025-07-08.txt
- docs/ASIANPAINT_TR_2025-08-02.txt
- docs/ASIANPAINT_TR_2025-11-18.txt
- docs/ASIANPAINT_TR_2026-02-02.txt
- docs/ASIANPAINT_TR_2026-06-03.txt
- docs/ASIANPAINT_TR_2026-07-16.txt
- docs/ASIANPAINT_TR_2026-08-03.txt
- docs/ASIANPAINT_TR_2026-11-03.txt