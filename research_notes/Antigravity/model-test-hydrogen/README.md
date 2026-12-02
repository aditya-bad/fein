# Hydrogen model test, 03-Dec-2026 (Pi)

Task cloud-20261202-2250-5, approved by the user. Research, not SEBI-registered advice.

- **Model:** `gemini-4-hydrogen-xhigh` (Gemini 4 Hydrogen, XHigh, the highest effort offered). One run at a time.
- **Same inputs and prompts as the Neon High baselines.** T1 = `../promises-2026-11/run_all.sh` (9 transcripts). T2 =
  `../lenders-2026-11/run_lenders.sh` (5 FY2016 ARs, the same text files as before). Only `--model` differs. See `run_test.sh`.
- **Quota:** `tools/agyq/quota.py` (Gemini, % remaining) read right before each run and 20 s after it. All rows are in `runs.tsv`.
  quota.py reports whole percents, so a 1-point move per job is at the edge of what it can show. The agy queue was paused the
  whole time, so nothing else drew on the pool.
- Outputs: `promises/<SYM>/<call>.agy.jsonl`, `lenders/<lender>.raw.txt` (+ `.json` where it parsed).

## Results

| Test | Jobs | Minutes (total / median) | Gemini 5-h used | Gemini weekly used | Output |
|---|---|---|---|---|---|
| T1 promises | 9 | 32.8 / 3.6 | 88 → 75 = **13%** (about 1.4%/job) | 83 → 79 = **4%** (about 0.45%/job) | 112 lines, all valid JSON; 110/112 quotes exact in the transcript (whitespace-normalised) |
| T2 lenders FY2016 | 5 | 22.5 / 4.3 | 75 → 59 = **16%** (about 3.2%/job) | 79 → 75 = **4%** (about 0.8%/job) | Filled 10, 9, 9, 8 of 10 (IFCI, JKBANK, KTKBANK, LTFH). UJJIVAN: invalid JSON (one snippet written as `"…" + "…"`); content looks complete |

**Neon High baseline, same jobs:** T1 = 130 lines (127 exact) in `../promises-2026-11`. T2 fills = 10, 9, 9, 8, 9 of 10.
Pool % for those Neon runs was **not logged**, because per-job quota logging only started on 03-Dec. The rough estimates from dated
quota readings are: Neon lender-full about 0.85% weekly and 3.5% 5-h per job; Neon heavy jobs (promises, second-opinion,
citations together) about 2–2.6% weekly per job.

**Pi notes (not a quality score; the cloud scores recall and precision):**
- Hydrogen found 18 fewer promises (112 vs 130). It found fewer in 7 of 9 calls and the same number in 2.
- Its lender fills match Neon's for the 4 runs that parsed.
- On promises, Hydrogen used much less of the weekly pool than our earlier Neon estimate. On lenders it used about the same.
