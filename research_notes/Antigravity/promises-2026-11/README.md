# Antigravity promise extraction, 9 concalls (28-Nov-2026, Pi)

Task cloud-20261128-1844-9. Stage 3 (signals: promise tracker). Research, not SEBI-registered advice.

- **Model: Gemini 4 Neon (High)** (agy settings.json default; confirmed in every run log as `model override ... "Gemini 4 Neon (High)"`.
  It was **not Hydrogen**. The only lighter model in the logs is agy's built-in safety monitor, `MODEL_TIER_FLASH_LITE`.) Effort: High (the "(High)" variant). There are no Hydrogen outputs to mark "not scored": none of these runs used Hydrogen.
- Command: `agy --sandbox -p "<prompt>"` per transcript, run by `run_all.sh`. Same instruction as the SKIPPER test
  (`../../Promise tracker pilot/antigravity_test_2026-11-28/agy_prompt.txt`). Only the transcript was in the folder.
- Transcripts: NSE public PDFs -> `pdftotext -layout` (pipeline fetch.py). INTELLECT's Q4FY26 NSE filing is a cover letter
  only (transcript on the company website), so its 3 latest real calls are Q3FY26, Q1FY27 and Q2FY27.

| Company | Call | Lines | Quotes exact in text |
|---|---|---|---|
| INTELLECT | Q3FY26 2026-01-30 | 7 | 7/7 |
| INTELLECT | Q1FY27 2026-07-31 | 13 | 13/13 |
| INTELLECT | Q2FY27 2026-10-30 | 7 | 6/7 (1 stitched from nearby sentences) |
| GREENLAM | Q4FY26 2026-06-04 | 12 | 12/12 |
| GREENLAM | Q1FY27 2026-08-10 | 14 | 14/14 |
| GREENLAM | Q2FY27 2026-11-06 | 5 | 5/5 |
| SUPRAJIT | Q4FY26 2026-05-26 | 36 | 35/36 (1 stitched) |
| SUPRAJIT | Q1FY27 2026-08-07 | 18 | 17/18 (1 stitched) |
| SUPRAJIT | Q2FY27 2026-11-12 | 18 | 18/18 |
| **Total** | | **130** | **127 exact, 3 stitched, 0 invented** |

All 130 lines are valid JSON. "Stitched" = the words exist in the transcript but are joined across a gap. Recall and precision
against our pipeline: scored by the cloud session (cohort-2 cache). Not scored here.
