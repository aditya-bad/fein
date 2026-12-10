# promises-sonacoms-2026-11 — PARTIAL, pending (Gemini limit hit 11-Dec 00:08 IST)
- Gemini 5-h pool ran out mid-run (RESOURCE_EXHAUSTED 429). 7 of 8 transcripts extracted (promises.jsonl, 155 lines); Q1 FY27 transcript + summary.md missing.
- Saved agy conversation: 3aca4ac9-e058-4a6c-9dd0-52413746c041 (workdir agy-work/q/<work_name>).
- Resume after the weekly reset (Mon 14-Dec 20:49 IST): `agy --sandbox --model gemini-4-neon-high --conversation 3aca4ac9-e058-4a6c-9dd0-52413746c041 -p "<RESUME prompt>"` via run_queue.run_job (see 10-Dec kaynes resume), not a fresh run.
- Job is pending again and reserved for Gemini (.state/<id>.reserved_gemini); the runner will otherwise re-run it from scratch.
