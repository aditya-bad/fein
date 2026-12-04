# Lender blow-ups vs annual-report signals — results (backlog #16, 04-Dec-2026)

**Stage:** 2 (hard filters, lender version) → 6 (decision card blow-up floor for lenders). **Unlocks:** nothing new for the card;
it closes the "maybe the real AR signals work where L58's proxies failed" question and points the next lender effort elsewhere.
Research, not SEBI-registered advice.

**Pre-registration:** `research_notes/Backtests/lender_ar_signals_prereg.md`, committed 36913bf on 29-Nov-2026 08:28 UTC.
Results run 04-Dec-2026 12:10 UTC. Signals, thresholds, model, validation and decision rule were applied as written.
Script + outputs: `research_notes/Backtests/lender_ar_signals_outputs/` (`lender_ar_signals.py`, `signals.csv`, `summary.csv`,
`results.json`). Model code is the unchanged L54/L58 code (`tools/backtests/blowup_model/blowup_model.py`: L2 logistic,
prior variance 1, predictions clipped 0.02–0.60).

## Verdict: **NOT ADOPTED**

The lender card keeps the 27.1% class-rate floor. The AR-signal model scored **worse** than simply saying 27.1% in **both**
held-out cohorts and ranked lenders only slightly better than a coin toss (mean within-cohort AUC 0.59 vs the 0.65 bar).

| Held-out cohort | n | blow-ups | Brier model | Brier 27.1% | Brier train-cohort rate (L58 baseline) | AUC within |
|---|---|---|---|---|---|---|
| FY2016 (fit on FY2018) | 52 | 18 | 0.242 | **0.232** | 0.248 | 0.611 |
| FY2018 (fit on FY2016) | 55 | 11 | 0.193 | **0.165** | 0.181 | 0.570 |
| Mean within-cohort AUC | | | | | | **0.591** (< 0.65) |

Decision rule: Brier beats 27.1% in both → **no** (loses both); mean AUC ≥ 0.65 → **no**; sign-stable AR signals → only LOWCAP.
Cluster bootstrap (1,000 draws, resampling companies): Brier(model) − Brier(27.1%) 95% CI FY2016 [−0.044, +0.072],
FY2018 [−0.025, +0.077]; mean AUC [0.39, 0.79]. The model is not distinguishable from the base rate; if anything it is worse.
Even against L58's easier baseline (training-cohort rate) it loses in FY2018 (0.193 vs 0.181).

**Secondary (permanent blow-up, 21 events):** also fails — Brier 0.250 / 0.141 vs class 0.214 / 0.115 (and vs train-rate
0.260 / 0.130: wins FY2016 only), mean AUC 0.647 (FY2016 0.674, FY2018 0.620). L58's post-hoc hope (AUC 0.69/0.77 on permanent)
did **not** replicate with these signals.

**Complete-case sensitivity (81 rows, 18 blow-ups, no missing inputs):** same answer — Brier 0.184 vs 0.191 (FY2016, wins
narrowly) and 0.183 vs 0.161 (FY2018, loses); mean AUC 0.623. Not adopted.

**Reference — L58 controls alone (THINCAP + WHOLESALE):** Brier 0.242 / 0.172, AUC 0.600 / 0.618. Adding the five AR
signals made the FY2018 forecast worse (0.172 → 0.193): extra parameters fitted on one cohort's noise.

## What each signal did (univariate, 5-yr blow-up; on / off counts per cohort in results.json)

| Signal (prereg threshold) | n on | blow-up rate on | off | FY2016 on: n / blown | FY2018 on: n / blown | Sign in both LOCO fits |
|---|---|---|---|---|---|---|
| GNPA ≥5% bank / ≥4% NBFC-HFC | 46 | 28% | 26% | 21 / 9 | 25 / 4 | flips |
| LOWCAP Tier-1 <9% bank / CRAR <17% NBFC-HFC | 29 | **45%** | 20% | 14 / 9 | 15 / 4 | **+ / +** |
| ALMGAP <1y liabilities > 1.3× <1y assets | 47 | 26% | 28% | 23 / 9 | 24 / 3 | − / − |
| CPHEAVY CP ≥15% of borrowings | 6 | 17% | 28% | 2 / 0 | 4 / 1 | − / − |
| CONC20 top-20 borrowers ≥25% of advances | 14 | 36% | 26% | 6 / 4 | 8 / 1 | flips |
| THINCAP (L58 control) | 48 | 35% | 20% | 26 / 12 | 22 / 5 | + / + |
| WHOLESALE (L58 control) | 47 | 34% | 22% | 21 / 8 | 26 / 8 | + / + |

Read-out:
- **Capital is the one stable lender red flag.** Printed low Tier-1/CRAR (45% vs 20%) and L58's screener THINCAP (35% vs 20%)
  agree. That is the same finding as L58, now from primary documents.
- **High GNPA did not predict a 5-yr blow-up.** Banks that had *already* recognised big NPAs (FY2018 PSU banks at 15–25% GNPA)
  were mostly recapitalised or merged at swap ratios, not wiped; the blow-ups (DHFL, Reliance Capital/Home, LVB, SREI, IFCI) often
  printed low GNPA until late. A backward-looking asset-quality number arrives after the price has already fallen.
- **ALM gap pointed the wrong way.** Almost every PSU bank shows >1.3× (short deposits vs long loans is the normal bank shape),
  so the threshold mostly separates banks from NBFCs; it does not separate failures.
- **CP share ≥15%** fired on 6 rows only (IIFL ×2, Manappuram FY18, Indostar, PNB HF, L&T Finance holding co). DHFL's CP share was
  6.5–7.6% — the 2018 funding run was wider than CP alone. Too rare to test.
- **Missing data itself was a warning** (42% blow-up vs 22% complete): reports that omit GNPA % or concentration tables were
  disproportionately the troubled NBFCs. Its sign flipped across cohorts, so it is a curiosity, not a signal.

## Data and coverage

`python3 tools/agyq/lenders_full.py --combine` (cloud; no Pi needed) → `research_notes/Antigravity/lenders-full-2026-11/`.
104/107 jobs "done"; 1 of those had a broken JSON escape (GIC Housing Finance FY2018 — repaired in the test script by escaping
the stray backslash in an OCR snippet; contents unchanged), so **105/107 company-starts have an extraction**. No extraction:
United Bank of India FY2016 (agy run produced no output), Sundaram Finance FY2018 (no FY2018 AR on BSE).

Printed-field coverage (of 104 combined; GIC FY2018 adds one more in the test): GNPA 92, NNPA 100, CRAR 102, Tier-1 100,
ALM liabilities 97, ALM assets 98, CP share 49 (NBFC/HFC only — banks do not issue CP; structurally 0 for banks), top-20 91.
Signal inputs known out of 107: GNPA 92, capital 103, ALM 98, CP 105 (banks = 0), top-20 92. Complete rows: 81.

Rows with any missing signal input (26): Bharat Financial FY18, Can Fin FY16, CreditAccess FY18, DHFL FY16, Equitas Holdings
FY16/FY18, GIC HF FY16/FY18, GRUH FY16, IDFC FY16/FY18, IIFL FY16/FY18, L&T Finance FY16, MAS FY18, Muthoot FY18, Poonawalla FY16,
Reliance Capital FY16/FY18, Repco FY16, Satin FY16/FY18, Shriram City FY18, Sundaram FY18, United Bank FY16/FY18. Mostly GNPA %
not printed as a ratio (NBFCs) and top-20 concentration not disclosed (HFCs).

**Spot-check (L57: printed numbers high trust).** The source texts live on the Pi (agy-work), not in the repo, so the check is
value vs agy's own verbatim page snippet: 486/539 percentage values appear verbatim in their quoted snippet. The 53 that do not
are almost all CP share (the prompt asked agy to compute CP ÷ borrowings from two printed amounts — derived, not printed) and a
few OCR-garbled pages where agy decoded the number (e.g. Shriram City FY18 CRAR "2L37Vo" → 21.37, United Bank FY18 GNPA "24 10").
Ten random values checked by eye against snippet + page: PNB FY18 CRAR 9.20, IIFL FY16 NNPA 0.54, Poonawalla FY16 CRAR 18.7,
PTC FY16 CP 5,000 lakh, Reliance Home FY18 GNPA 0.8 (of AUM), BoI FY18 top-20 12.43, Muthoot Capital FY18 NNPA 3.02,
Chola FY18 Tier-1 13.24, IDBI FY16 CRAR 11.67, Muthoot FY16 CP nil — all consistent with the quoted text. The bank GNPA figures
(PNB 18.38, IOB 25.28, UCO 24.64, Dena 22.04, LVB 9.98 for FY18) match widely reported numbers from memory (not re-fetched).

**Known data flaws (not fixed — the prereg froze "printed fields"):** four listed entities were *holding companies* in that year
(IDFC Ltd, L&T Finance Holdings, Equitas Holdings, IIFL Holdings) and agy read the holding-company standalone (or consolidated
when standalone had no borrowings), e.g. L&T Finance FY16 CRAR 86% / CP 99%; IIFL FY18 CP from consolidated. One value looks
wrong: IDFC FY16 top-20 recorded 0 while the snippet shows 46% (probably prior year with "–" for FY16). None of these can rescue
the verdict: the model loses to the base rate by 0.01–0.03 Brier with AUC near 0.6.

## Deviations from the pre-registration (stated before running, in the script header)

1. **Missing data** — the prereg is silent. Rule used: a signal with missing inputs = 0, plus one indicator MISS (any AR input
   missing); complete-case run as sensitivity. Same verdict both ways.
2. **Banks' CP share** set to 0 (not missing): banks fund with CDs, not CP, so the field is structurally absent.
3. **Top-20 concentration** = borrowers' share of advances/exposure; a depositors'-only value would count as missing (none occurred).
4. **ALM ratio** converts both totals to rupees using each field's printed unit (crore/lakh/million/thousand/INR).
5. **"Sign stability"** read as: coefficient > 0 in both leave-one-cohort-out fits; adoption would also need ≥1 such AR signal.
6. **Brier benchmark**: the prereg's fixed 27.1% is the headline (it is the pooled rate, so slightly favourable to the baseline
   in FY2018 where the realised rate was 20%); L58's training-cohort rate is also reported. Fails against both.
7. **Bootstrap**: 1,000 cluster draws (L58 used 2,000) to keep run time down; CIs are wide either way.
8. Secondary outcome uses L58's permanent definition (blow-up and 5-yr ratio ≤ 0.5x or no price).

## Caveat (from the prereg, still true)

107 rows, 29 blow-ups, one credit cycle (2016–23: PSU-bank NPA clean-up, IL&FS/DHFL funding run, COVID). This was a screen for a
lender red flag, not a forecaster. A different cycle (e.g. an unsecured-retail or MFI bust) could reward different signals.

## What this changes

- **Card: nothing.** Lender blow-up floor stays at the 27.1% class rate; no patch to `tools/decision/decision_card.py`.
- **Deep dives:** keep low Tier-1/CRAR (and screener THINCAP) as a qualitative red flag in lender dives — it is the only sign
  that held in every cut (45% vs 20%). Do not treat high-but-recognised GNPA as a blow-up flag by itself; flows matter more
  (L2 insight mfi-gnpa-writeoff-arc-walk: rebuild the NPA walk).
- **Next lender idea (not pre-registered yet):** *changes* rather than levels — Tier-1 falling + fast book growth + rising
  short-term funding share over two years, and auditor/RBI-inspection divergence notes. Needs FY2015/FY2017 extractions too.
