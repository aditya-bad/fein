# Pre-registration — card v1.6 / v1.6b / v1.6c season readiness (written 06-Dec-2026, before any run)

Stage 6 (decision) → unlocks stage 7: the post-season card patch can be applied on 20-Jan-2027 without surprises.
Weekly pre-registered test for the week of 07-Dec (focus plan L66 queue: "card v1.6/v1.6b readiness on historical panels").
**This is a readiness / engineering test, not a new edge question** — said plainly so it is not counted as one.

The live card stays v1.5 and FROZEN. Everything below runs on a scratch copy (outside tools/decision), never on the live tool.

Seen before writing: the headers of tools/decision/patches/v1.6_fix1_mean_median_fix5_shape_warning.patch and
v1.6b_blowup_model_floor.patch (first ~30 lines each); `git apply --check` of v1.6 on the current tree passes. L48, L54, L73
results as recorded in memory/lessons.md. No v1.6/v1.6b output on any card or panel has been produced since L54.

## Steps (fixed now)
1. Scratch copy of tools/{decision,valuation} at HEAD. Apply v1.6 then v1.6b (`git apply`, in that order).
2. **v1.6c (written in this test):** decision_card `anchor_outcomes` and `_outcomes_tagged` treat a scenario multiple ≤ 0
   as a 0x point mass (same convention as worksheet v1.4.1, L73). No other change. Unit test: the L73 forced-bear example
   (`eps_path=[-500]*5` on examples/CHENNPETRO_v14_path.json) builds a card without error and P(blow-up) ≥ the bear weight.
3. Run `python3 -m pytest -q tools/scoreboard tools/valuation tools/decision` on the scratch copy. Allowed edits to tests:
   version-string swaps only (as already done for ws_v14).
4. Rebuild all live cards in tools/decision/live/ with the scratch card (no --with-worksheet) into a scratch output dir.
   Record per card: v1.5 size / EV gate value vs v1.6c size / EV gate value / P(blow-up). **Dated cards are never re-issued**;
   this is information for the season only.
5. Re-run the L73 card-strictness panel (research_notes/Backtests/card_strictness_*) with the scratch card, same rows, same
   seed, same rules. Record yes-rate, AUC, lift, and whether it completes (it crashed under v1.5 on ≤0 multiples).
6. Reproduce the L54 claim on the India non-fin panel: mean card P(blow-up) vs realised o_fail rate.

## Pass rules (fixed now)
- R1: both patches apply cleanly in order; v1.6c is ≤ 40 changed lines in decision_card.py.
- R2: test suite passes (only version-string test edits).
- R3: every live card rebuilds without error.
- R4: the L73 panel run completes without error (all rows).
- R5: India non-fin calibration gap (mean predicted P(blow-up) − realised) within ±3 pp (L54 said ≈ +1 pp).
- **READY** if R1–R5 all pass → the 20-Jan patch set = v1.6 + v1.6b + v1.6c exactly as tested (diff committed under
  tools/decision/patches/). **NOT READY** if any fails → list blockers; fix and re-test before 15-Jan.
- Reported, not gated: live-card size changes (L54 expects all stay size 0; any card that would open is flagged for the season
  review, not acted on), L73 yes-rate/AUC/lift under v1.6c (no adoption decision rides on them — L73 already decided).
