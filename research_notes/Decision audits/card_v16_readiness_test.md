# Card v1.6 / v1.6b / v1.6c season readiness — RESULT: READY (06-Dec-2026)

Pre-registration: `card_v16_readiness_prereg.md` (commit 0af967b, before any run). Stage 6 → stage 7. Readiness test, not an
edge question. Live card stays v1.5, FROZEN; everything ran on a scratch copy of HEAD.

## Verdict
| Rule | Result | Pass |
|---|---|---|
| R1 patches apply in order; v1.6c ≤ 40 lines | v1.6 ✓, v1.6b ✓, v1.6c = 30 added / 3 removed lines in decision_card.py (+ 1 test file) | ✓ |
| R2 test suite | 148 passed, 1 skipped (stored-card rebuild check skips by design until cards are issued at the new version) | ✓ |
| R3 every live card rebuilds | 13/13, no error | ✓ |
| R4 L73 panel run completes | 205 rows, 0 crash rows (was 67 under v1.5) | ✓ |
| R5 India non-fin blow-up calibration within ±3 pp | mean predicted 14.4% vs realised 14.9% → **−0.5 pp** (n 177 buildable rows) | ✓ |

**READY.** The 20-Jan-2027 patch set = `tools/decision/patches/` v1.6 → v1.6b → v1.6c, applied in that order (checked on a
fresh copy of HEAD: applies cleanly, 148 tests pass).

## What v1.6c fixes (two bugs, one of them silent)
1. **Crash (known, L73):** when no scenario multiple is > 0 the worksheet leaves P(≤0.5x), P(blow-up), hurdle and EV empty, and
   `anchor_outcomes` raised a TypeError. v1.6c derives them from the card's own outcome list (hurdle from `hurdle_cagr`).
2. **Silent error (new, found in this test; also present in live v1.5):** when *some* scenarios have a multiple ≤ 0, `_outcomes`
   fed the negative multiples into the outcome distribution (e.g. 30% at −2.0x, 70% at 2.0x → distribution mean 0.85x instead of
   1.49x with limited liability). v1.6c makes a ≤ 0 scenario a 0x point mass, as worksheet v1.4.1 does.
   **No live card is affected:** none of the 13 has a scenario multiple ≤ 0 (checked in R3).

## Live cards, v1.5 vs v1.6c (information only — dated cards are never re-issued)
| Card | v1.5 size / EV | v1.6c size / EV | Hurdle |
|---|---|---|---|
| AUTOAXLES | 0 / 1.40x | 0 / 1.45x | 1.76x |
| CHENNPETRO | 0 / 0.97x | 0 / 1.09x | 1.76x |
| HARSHA | 0 / 1.58x | 0 / 1.61x | 1.76x |
| INDIACEM | 0 / 0.65x | 0 / 0.69x | 1.76x |
| INDRAMEDCO | 0 / 1.39x | 0 / 1.45x | 1.76x |
| JKPAPER | 0 / 1.10x | 0 / 1.18x | 1.76x |
| SHK | 0 / 1.59x | 0 / **1.69x** | 1.76x |
| SUNFLAG | 0 / 1.44x | 0 / 1.55x | 1.76x |
| SYMPHONY | 0 / 1.53x | 0 / 1.57x | 1.76x |
| US-KEX | 0 / 1.12x | 0 / 1.17x | 1.47x |
| UTKARSHBNK | 0 / 1.23x | 0 / 1.10x | 1.76x |
| UTTAMSUGAR | 0 / 0.89x | 0 / 0.95x | 1.76x |
| VIYASH | 0 / 1.08x | 0 / 1.15x | 1.76x |

All stay size 0, as L54 expected. v1.6's mean-of-distribution EV is a little higher on 12 of 13 (the lognormal mean > median);
the blow-up floor pulls UTKARSHBNK down. Closest to opening: SHK (1.69x vs 1.76x) — flag for the season review, no action.

## L73 panel under v1.6c (reported, not gated — L73 already decided)
| Variant | Yes-rate | Lift (≥3x among yes vs no) | AUC EV/hurdle for ≥3x |
|---|---|---|---|
| P (generic) | 12.0% (v1.5: 10.7%) | 0.70 (v1.5: 0.79) | 0.47 (v1.5: 0.49) |
| S1 (own P/E) | 12.7% | 1.17 | 0.55 |
| S2 (optimist growth) | 17.5% | 0.99 | 0.50 |
Same picture as L73: the card is price discipline, not shown to pick winners. The 67 former crash rows are now ordinary
EV-gate "no"s.

## Deviations
1. The L73 analysis script reads the hurdle from the worksheet output, which is empty for all-≤0 rows; the scratch copy falls back
   to the India hurdle 1.12^5 = 1.762x (the value every India row uses). Analysis-script only; the card computes its own hurdle.
2. R5 used the L73 panel's buildable rows (n 177, India non-fin, FY2016+FY2018) rather than re-running the full L54 fitting panel.
   Same population; the check is the level of the floor, which is what L54 claimed.
3. The prereg's v1.6c unit test said "P(blow-up) ≥ the bear weight"; that is wrong as written — a 0x scenario lands in P(≤0.5x),
   not in the separate blow-up point. The test asserts P(≤0.5x) ≥ bear weight instead, plus an all-negative case that must build
   and give EV < 1x. The all-negative test fails on v1.6b and passes on v1.6c; the one-negative test passes on both (it does
   not crash on v1.6b; the silent error in fix 2 is shown by the direct `_outcomes` check above, not by this test).

Files: `tools/decision/patches/v1.6c_nonpositive_multiple.patch` (card + `tests/test_decision_card_v16c.py`).
