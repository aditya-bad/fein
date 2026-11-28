# Antigravity (Gemini 4 Neon High) vs our pipeline — promise extraction, first pass (28-Nov-2026)

Crude automatic match (shared-word overlap ≥50% between quotes/titles; neither list is ground truth):
| Call | Pipeline | agy | Pipeline items agy also found | agy items pipeline also found |
|---|---|---|---|---|
| GREENLAM 2026-06-04 | 18 | 12 | 10 | 9 |
| GREENLAM 2026-08-10 | 16 | 14 | 10 | 9 |
| GREENLAM 2026-11-06 | 16 | 5 | 5 | 5 |
| INTELLECT 2026-01-30 | 8 | 7 | 5 | 5 |
| INTELLECT 2026-07-31 | 3 | 13 | 1 | 1 |
| INTELLECT 2026-10-30 | 14 | 7 | 4 | 3 |
| SUPRAJIT 2026-05-26 | 25 | 36 | 18 | 23 |
| SUPRAJIT 2026-08-07 | 22 | 18 | 13 | 13 |
| SUPRAJIT 2026-11-12 | 27 | 18 | 15 | 16 |
| **Total** | **149** | **130** | **81 (54%)** | **84 (65%)** |
Reading: the two extractors agree on only ~55–65% of items, and disagree most on a few calls (GREENLAM Nov: agy 5 vs 16;
INTELLECT Jul: agy 13 vs pipeline 3). Next: hand-check those two calls (who is right?) to get true recall/precision.
Until then: agy = cross-check that surfaces items the pipeline misses, not a replacement (same verdict as the SKIPPER test).
