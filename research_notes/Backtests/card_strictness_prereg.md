# Is the decision card too strict? Historical yes-rate test (pre-registration, 2026-12-05)

**Stage:** 6 (decision). **Edge question:** all 13 live cards came out size 0. Is card v1.5 structurally closed (it would
almost never say yes, even to companies that later tripled), or is it doing its job (most random small/mid caps should not
be bought)? **Unlocks:** either a pre-registered post-season patch to the gate that over-blocks, or a recorded "the zeros
are the inputs, not the machine" so the Jan–Feb 2027 season runs on the frozen card with that reading.
**Status: this file is written and committed BEFORE any outcome in §B is computed.** The card code
(`tools/decision/decision_card.py`, v1.5) and the worksheet are used as a library, read-only. Nothing is re-issued.
Parents: L43 (size 0 = "not cheap enough by our inputs"), L48 (historical panel, card shape), L54 (blow-up floor).

## A1. Panel (the L48 / L54 India non-financial panel; known 5-yr outcomes)
- Rows: `research_notes/Backtests/solvency_india_outputs/panel.csv`, mcap ₹1,000–20,000 cr at T, the L48 `load()` row rule:
  R = `r5` (price-only 5-yr multiple); R missing and `o_fail` = 1 → R = 0; R missing and not failed → excluded.
- **n = 205 rows** (129 companies; FY2016 cohort 105, FY2018 cohort 100), start dates = FY-end + the panel's T.
  Weight = stratum `weight` (survivorship-free design, as L48). Lenders and US are out of scope (the live zeros are
  India non-fin except UTKARSHBNK and US-KEX; the lender/US panels lack the fields needed for a per-firm worksheet).
- Known before this test (published in L48, not outcomes of this test): weighted ≥3x rate 21.3%, ≤0.5x 11.3%, blow-up 15.5%.
- Pledge from `hard_filters_india_v2_outputs/panel_v2.csv` (`pledge`, percent → fraction; missing → unchecked).

## A2. Mechanical card inputs for a historical firm (no outcome, no hindsight)
L48 gave every firm the same forecast, so it could not test who the card says yes to. Here each firm gets its **own**
worksheet built mechanically from its FY0 numbers in the panel, then the **real card code** (`decision_card.build`) runs on it.

Worksheet (units ₹ cr; shares = 1, price = mcap at T):
- base EBIT = `ebit` (core EBIT, panel); PAT = (EBIT − `interest`) × 0.75; EPS = PAT; FCF = `fcf`; EBITDA = EBIT.
- revenue = 10 × EBIT (scale only: margins are held at their base level in the base case, so revenue scale cancels).
- net_debt = `debt0` − `cash` (investments not counted: they may be group stakes; conservative, stated).
- tax 0.25; CoE / TG / hurdle = worksheet India defaults (12.5% / 5% / 12%); years 10; payout_of_fcf = 1.0 (5-yr FCF counts
  1:1); dispersion σ = 0.35 (the L48 card default).
- ROIIC = clip(EBIT × 0.75 ÷ (net_worth + debt0 − cash), 0.08, 0.40); denominator ≤ 0 → 0.40.
- Scenarios (the live-card pattern from L48: bear 0.25 / base 0.50 / bull 0.20 / blow-up 0.05 at 0.10x):

| Variant | bear (g start→end, margin) | base | bull | exit P/E |
|---|---|---|---|---|
| **P (primary)** | 4%→4%, margin × 0.80 | 10%→7%, × 1.00 | 20%→10%, × 1.15 | `"dcf"` (DCF-consistent, every scenario) |
| S1 own-multiple exits | same | same | same | own P/E at T = mcap ÷ PAT, clipped [5, 50] |
| S2 optimist growth | 8%→5%, × 0.80 | 18%→10%, × 1.00 | 30%→12%, × 1.15 | `"dcf"` |

- **Not buildable:** EBIT ≤ 0 or PAT ≤ 0 (10 and 28 rows of 205 respectively; counted before any outcome was looked at).
  The card cannot value them on trailing earnings. **Primary: counted as "no"** (reason "not buildable"); secondary: excluded.

Card per firm: v1.5 as coded; `practice: true` (no effect on size); stage 2 = one hard rule `pass` ("not checked
historically; assumed pass" → generous to the card); no graded flags; stage 3 PEAD `applicable: false` (SUE not observable
on the start-cohort panel, as L54 A2); no soft flags; survival = panel pledge and ICR (`icr`), `is_financial: false`;
tail anchor default (w 0.5); base-rate class `india_nonfin_1000_20000cr_5y` (from `base_rates.json` as coded: built on
the same panel, so the class tails are in-sample — level only, same for every firm; stated); sizing default
(satellite 4% cap, Kelly ¼, no ADV); one dated kill criterion. So the only gates that can bind are **EV vs hurdle** and
**Kelly f* = 0**; the survival cap can only cap a yes at 1%, never block it.

## A3. Definitions
- **Card says yes** = `size_after_gates` > 0 in the decision record returned by `build()`.
- Outcomes: **≥3x** = R ≥ 3; **≤0.5x** = R ≤ 0.5; **blow-up** = `o_fail`.
- Blocking reason for each "no", in this order: not buildable → EV gate blocks → (EV passes) Kelly f* = 0 → other gate.
- **Distance:** EV_anchored ÷ hurdle; and the **break-even price** = the price at which the anchored EV equals the hurdle
  (bisection on the worksheet price, everything else fixed), reported as the % price fall needed.

## A4. Metrics (weighted by stratum weight; 90% CIs from 2,000 bootstrap draws clustered by company, seed 20261205)
1. Yes-rate overall (P, S1, S2).
2. **Sensitivity** = yes-rate among later ≥3x names.
3. **Precision** = ≥3x rate among yes; rate among no; **lift** = precision ÷ ≥3x rate among no.
4. Mean 5-yr multiple, yes vs no, and the difference.
5. ≤0.5x and blow-up rates among yes vs no (reported).
6. Share of each blocking reason among all no's and among later ≥3x names.
7. Secondary (reported, never decides): EV_anchored ÷ hurdle as a continuous score — AUC for ≥3x and Spearman with R;
   yes-rate if the gate used the **raw** (un-anchored) EV; by cohort (FY2016 / FY2018).

## A5. Decision rule (primary variant P only; S1/S2 and the secondary items are context)
1. **TOO STRICT (structural):** yes-rate < 5% AND sensitivity < 10% AND one blocking reason accounts for ≥ 70% of the
   no's among later ≥3x names → that gate/reason is named, and a patch **proposal** for it is written under
   `tools/decision/patches/` (not applied; the card stays frozen until after the Jan–Feb 2027 season; any patch needs its
   own pre-registered held-out test before adoption).
2. **STRICT BUT DISCRIMINATING:** yes-rate < 5% AND sensitivity ≥ 10% → no patch.
3. **DOING ITS JOB:** yes-rate ≥ 5% AND ≥ 10 yes rows AND lift ≥ 1.5 with the 90% CI lower bound > 1.0 AND mean R(yes) −
   mean R(no) with the 90% CI lower bound > 0 → no patch.
4. Otherwise **SELECTIVE, NOT SHOWN TO DISCRIMINATE** (yes-rate ≥ 5% but lift/mean not shown) → no patch; the zeros are
   not evidence of over-strictness, but neither are the yeses evidence of skill.
Scope of the verdict: the **card mechanics** fed with neutral mechanical inputs. It cannot say whether our deep-dive inputs
are too pessimistic; the descriptive part (A6) speaks to that.

## A6. Descriptive part: the 13 live cards (no outcomes; in memory, nothing written)
Rebuild each `tools/decision/live/*_card.json` with the v1.5 library: blocking gate(s), anchored and raw EV vs hurdle,
gap (EV ÷ hurdle − 1), break-even price fall, Kelly f*, base-case IRR, survival-cap status. SUNFLAG and US-KEX were
issued under older versions; their v1.5 rebuild is reported next to the stored number.

## A7. Known limits (stated now)
Two start dates in a strong small-cap window (FY2016, FY2018 → 2021–23); price-only R; the mechanical inputs are one
analyst convention (no other income, no investments, flat margins), so a "yes" here is not a "yes" a deep dive would
give; stage 2/3/4 gates are assumed clear (upper bound on the yes-rate); class tails in-sample (level only).

Outputs: `research_notes/Backtests/card_strictness_outputs/` (script, per-firm CSV, results JSON). Results:
`research_notes/Backtests/card_strictness_test.md`. Deviations will be listed there.

_Research, not SEBI-registered advice._
