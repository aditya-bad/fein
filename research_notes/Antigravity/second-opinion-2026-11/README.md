# Antigravity second opinion: HARSHA and SHK (28-Nov-2026, Pi)

Task cloud-20261128-1848-10. Stage 4 (deep dive), as an independent cross-check. Research, not SEBI-registered advice.

- **Model: Gemini 4 Neon (High)** (`--model gemini-4-neon-high`; confirmed in the run logs). Effort: High.
- **Inputs (only these):** FY26 annual report text (NSE, pdftotext -layout, `=== PAGE n ===` markers added, whitespace
  squeezed; HARSHA 150k words, SHK 125k words; not copied here, about 1 MB each, re-fetch with ar_fetch.py) and the last 4 concall
  transcripts (copied here). agy got no deep dives, memory, memdb or predictions.
- **Run:** `run_so.sh`: `agy --sandbox --mode accept-edits --settings '{"permissions":{"allow":["command(grep)"]}}' -p ...`.
  The user allowed agy to use grep inside ~/Desktop/money. The prompt tells it to use grep as one plain command (no pipes).
  Three earlier attempts failed: print mode denied piped or unlisted commands ("unquoted_shell_operators", "unknown_command").
  HARSHA 439 s, 4,856 words; SHK 483 s, 5,442 words.
- **Pi spot-check (automatic):** HARSHA 22 quotations, 18 verbatim; SHK 16, 12 verbatim. The other 8 are real text too, but
  pdftotext interleaves two-column pages, so the words are split by the next column. **No invented quotes found.** About 200 PAGE
  citations each; "not in the documents" used 8 and 13 times. Numbers and PAGE numbers were NOT checked one by one.
- To score against our live dives (`research_notes/Deep dives/HARSHA_live.md`, `SHK_live.md`): cloud session.
