# Pre-registration — lender blow-ups vs annual-report signals (written 29-Nov-2026, before the full extraction exists)

Stage 2/6. Follows L58 (public-page proxies not adopted) and the 15-lender FY2016 pilot (agy extraction; 40-value check:
0 wrong; printed fields 100% match; derived fields credit cost / restructured % / liquid assets not page-verifiable).
Outcome data already exists (research_notes/Backtests/lender_blowup_signals_outputs/flags.csv: o_fail = 5-yr blow-up), so this
test is NOT blind to outcomes in aggregate; the extraction itself is blind (agy is never shown outcomes).

**Sample:** all 107 company-starts in flags.csv (FY2016 and FY2018 snapshots), using each lender's annual report for that FY.
**Signals (printed fields only, decided now):** GNPA % ≥ 5 (banks) / ≥ 4 (NBFC/HFC); Tier-1 % < 9 (banks) / CRAR < 17 (NBFC/HFC);
ALM: liabilities maturing <1 yr > 1.3 × assets maturing <1 yr; CP share of borrowings ≥ 15%; top-20 concentration ≥ 25% of book.
Plus L58's stable proxies THINCAP and WHOLESALE as controls.
**Model and validation:** same as L54/L58 — L2 logistic, leave-one-cohort-out (FY2016 ↔ FY2018); primary outcome = 5-yr blow-up;
secondary = permanent blow-up (never back above 0.5x).
**Adopt as a card floor for lenders only if:** Brier beats the 27.1% class rate in BOTH held-out cohorts, mean within-cohort AUC ≥ 0.65,
and each adopted signal keeps its sign in both cohorts. Otherwise record "not adopted".
**Caveat stated now:** ~107 rows, 29 blow-ups, one credit cycle; this is a screen for a lender red-flag, not a forecaster.
