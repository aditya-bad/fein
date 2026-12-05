# Is the decision card too strict? Historical yes-rate test (results, 2026-12-05)

**Stage:** 6 (decision). **Pre-registration:** `card_strictness_prereg.md`, committed b77ea7f (2026-12-05 15:47 UTC)
**before** the script was written or run. Script and outputs: `card_strictness_outputs/` (`card_strictness.py`,
`panel_cards.csv` one row per firm × variant, `live_cards.csv`, `results.json`). Card v1.5 and worksheet v1.4 used as a
library, unchanged. Weighted by stratum weight; 90% CIs from 2,000 company-clustered bootstrap draws.

## Verdict (rule A5): **SELECTIVE, NOT SHOWN TO DISCRIMINATE (rule 4) → no patch**
With neutral mechanical inputs the card is **not closed**: it says yes to about 1 in 9 random ₹1,000–20,000 cr Indian
non-financials (10.7%, CI 6.3–15.2%). But the yeses were **not better** than the nos: 17% of the yeses tripled vs 22% of the
nos (lift 0.79, CI 0–1.62), mean 5-yr multiple 2.10x vs 2.25x. So the 13/13 live zeros are not, on this evidence, a broken
machine — and the machine's yes, fed generic inputs, carried no edge in the 2016/2018 cohorts either.

## B1. Primary (variant P: neutral growth 4/10/20%, DCF-consistent exits), n = 205 rows, 129 companies
| Metric | Value | 90% CI |
|---|---|---|
| Yes-rate (size > 0) | **10.7%** (19 rows) | 6.3–15.2% |
| Sensitivity (yes among later ≥3x names) | **8.7%** | 0–16.7% |
| ≥3x rate among yes (precision) / among no | 17.3% / 21.8% | 0–33.5% / 15.2–28.2% |
| **Lift** | **0.79** | 0–1.62 |
| Mean 5-yr multiple yes / no (difference) | 2.10x / 2.25x (−0.16) | diff −0.76 to +0.52 |
| ≤0.5x rate yes / no | 12.5% / 11.1% | — |
| Blow-up rate yes / no | 19.3% / 15.0% | — |

Rule check: yes-rate ≥ 5% → rules 1–2 do not apply; 19 yes rows ≥ 10 but lift CI lower bound 0 (not > 1) and mean
difference CI includes 0 → rule 3 fails → **rule 4**.

**What blocks (share of the no's, weighted):**
| Reason | All no's | No's among later ≥3x names |
|---|---|---|
| EV gate (anchored EV < 1.76x hurdle) | 56.6% | 57.1% |
| Worksheet error: a scenario's 5-yr multiple ≤ 0 (deviation 1) | 33.2% | 39.7% |
| Not buildable (EBIT or PAT ≤ 0) | 10.2% | 3.2% |
| Kelly f* = 0 with EV passing / any other gate | 0 | 0 |

The EV gate is the only gate that ever binds; Kelly never disagreed with it. How far: among EV-gate no's the price would have
had to fall a median **61%** (later-≥3x names: 64%) for the card to say yes. Median anchored EV ÷ hurdle = 0.49 (≥3x names 0.46).

## B2. Variants and secondary items (context, not decisive)
| Variant | Yes-rate | Sensitivity | Precision / no-rate | Lift (90% CI) | Mean R yes / no | Yes-rate if gate used raw EV |
|---|---|---|---|---|---|---|
| **P** (primary) | 10.7% | 8.7% | 17.3% / 21.8% | 0.79 (0–1.62) | 2.10 / 2.25 | 14.4% |
| S1 own-P/E exits | 7.7% | 5.8% | 16.0% / 21.7% | 0.73 (0–1.69) | 2.50 / 2.22 | 18.8% |
| S2 optimist growth 8/18/30% | 16.2% | 14.5% | 19.0% / 21.7% | 0.87 (0.34–1.56) | 1.94 / 2.29 | 18.7% |

- Buildable-only (EBIT, PAT > 0; n 177): P yes-rate 11.8%, sensitivity 8.9%, lift 0.74 — same picture.
- By cohort (P): FY2016 yes 7.0%, lift 1.20 (7 yes rows); FY2018 yes 14.1%, lift 0.60 (12 rows). Noise, not a pattern.
- EV ÷ hurdle as a continuous score: AUC for ≥3x **0.49** (P), 0.53 (S1), 0.47 (S2) — no ranking power for winners;
  Spearman with R +0.19 / +0.21 / +0.20 (driven by the unbuildable/crash rows scored 0, which skew to blow-ups — it
  separates "valuable on trailing numbers" from "not", not winners from the rest).
- Anchoring costs a few points of yes-rate (P 14.4% raw-EV vs 10.7% anchored) — the 0.5-weighted 15.5% blow-up class tail.
- Raising growth to optimist levels (S2) raises the yes-rate (16%) and sensitivity (14.5%) **without** raising precision:
  more yeses, same hit rate. The card's strictness is a dial on the inputs, not a filter for winners.

## B3. Descriptive: the 13 live cards (v1.5 rebuild in memory; nothing written)
| Card | Anchored EV | Hurdle | Gap | Price fall to open | Base-case IRR | Kelly f* |
|---|---|---|---|---|---|---|
| SHK | 1.59x | 1.76x | −10% | **9%** | 7.3% | 0 |
| HARSHA | 1.58x | 1.76x | −10% | **14%** | 8.7% | 0 |
| SYMPHONY | 1.53x | 1.76x | −13% | 18% | 8.3% | 0 |
| INDRAMEDCO | 1.39x | 1.76x | −21% | 19% | 10.9% | 0 |
| AUTOAXLES | 1.40x | 1.76x | −21% | 21% | 10.4% | 0 |
| SUNFLAG ¹ | 1.44x | 1.76x | −19% | 22% | 11.7% | 0 |
| US-KEX ² | 1.12x | 1.47x | −24% | 24% | 6.8% | 0 |
| UTKARSHBNK ³ | 1.23x | 1.76x | −30% | 33% | 12.0% (CoE) | 0 |
| JKPAPER | 1.10x | 1.76x | −37% | 40% | 9.4% | 0 |
| VIYASH | 1.07x | 1.76x | −39% | 44% | 8.4% | 0 |
| CHENNPETRO | 0.97x | 1.76x | −45% | 48% | 10.4% | 0 |
| UTTAMSUGAR | 0.89x | 1.76x | −50% | 60% | 7.5% | 0 |
| INDIACEM | 0.65x | 1.76x | −63% | 70% | 6.3% | 0 |

All 13 are blocked by **one gate only: EV vs hurdle**; every other gate is clear or non-blocking; Kelly f* = 0 on all.
Every base case earns **below the 12.5% cost of equity** at the current price (6.3–12.0%) — the L43 reading holds: the
zeros come from our base cases, not from a hidden extra gate. Median price fall needed ≈ 22% (live) vs 61% (historical
EV-gate no's): the live names sit much closer to the line than a typical historical no under neutral inputs.
¹ SUNFLAG (issued v1.2): v1.5 rebuild EV 1.44x vs stored 1.38x, survival UNCHECKED (old card lacks the inputs; cap mode
only, not blocking). ² US-KEX names a deprecated class with null tails → no anchoring. ³ UTKARSHBNK rebuild 1.23x vs stored
1.29x (base-rate file has changed since issue). Dated cards are never re-issued; these rebuilds are information only.

**Is 13/13 surprising?** If live names behaved like the historical panel under P (10.7% yes), P(13 zeros) = 0.89^13 ≈ 23%
(CI-end yes-rates 6.3% → 43%, 15.2% → 12%; S2's 16% → 10%). Not rare enough to call the card broken.

## B4. Reading
1. **Not structurally closed.** With generic inputs the EV gate opens for ~11% of random small/mid caps (cheap on trailing
   core earnings vs a DCF value). The live zeros are "not cheap enough by our inputs" (L43), and several are near the line.
2. **But the card's yes is not (yet) an edge.** The valuation gate alone did not pick winners in 2016/2018: lift < 1, AUC ~0.5.
   Any edge must come from the inputs a deep dive supplies (growth, margins, ROIIC that differ from the generic) — which is
   exactly what stage-7 scoring of the live cards and their dated calls measures. This test cannot see that.
3. **Blind spot, not over-strictness:** 40% of the later-≥3x names the card rejected crashed the worksheet (deviation 1):
   low trailing ROIC (ROIIC floor 8%) plus 10% growth means reinvestment > NOPAT, the year-5 DCF equity goes ≤ 0, and
   `math.log` fails. These rows tripled at 26% (vs 21% overall). The card has no way to value a turnaround/cyclical-trough
   name on trailing numbers; a normalised-earnings start (worksheet v1.4 `eps_path`, L68) is the existing route, and the crash
   itself is a robustness bug to fix (a scenario with value ≤ 0 should give a "no", not an exception).

## B5. Deviations from the pre-registration
1. **Worksheet crash on non-positive scenario multiples (not anticipated):** `worksheet.scenario_analysis` takes
   `log(mult5)`; with DCF exits 67 rows (P) and 73 (S2) have a scenario multiple ≤ 0 and raise `ValueError`. Counted as
   "no" with their own reason (the card cannot produce a size; economically, value-destroying growth on these inputs). The
   pre-registered "buildable-only" secondary excludes only EBIT/PAT ≤ 0, as written; post-hoc, excluding the crash rows
   too: P 19/110 yes (17.5%), ≥3x 17.3% yes vs 22.0% no — same verdict.
2. Break-even price computed for P only, and only on rows whose card was valid (yes / EV gate) — n 90, 18 of them later ≥3x.
3. Worksheet ticker is a constant "HIST" (label only). Live-card rebuild differences as footnoted in B3.
4. The prereg's "S1 own-P/E" uses payout_of_fcf 1.0 as stated; with numeric exits negative FCF years are not subtracted
   (worksheet convention: distributions count max(FCF, 0)) — slightly generous to S1; noted, not changed.

## B6. Limits
Two start cohorts in a strong small-cap window; price-only R; one mechanical analyst convention (no other income or
investments, flat margins); stage 2/3/4 gates assumed clear (yes-rate is an upper bound on those); the base-rate class tails
are in-sample (level only). 19 yes rows: the lift CI is wide — "not shown to discriminate", not "shown useless".

## B7. What this unlocks
- No card patch (frozen until after the Jan–Feb 2027 season; none proposed under rule 4).
- Stage 7: the live paper calls are now the only test of whether *our* inputs add edge over the generic ones; track the
  card-level outcome of the near-the-line names (SHK, HARSHA, SYMPHONY) explicitly.
- Tool backlog: worksheet robustness — a scenario with mult5 ≤ 0 should yield EV/“no” instead of an exception (no change to
  any card output that exists today).

_Research, not SEBI-registered advice._

## Addendum 05-Dec-2026 (post-hoc, no effect on the pre-registered verdict)
- **Worksheet v1.4.1** fixes the deviation-1 crash: a scenario with a 5-yr multiple ≤ 0 is now a 0x point mass (limited liability) instead of
  `math.log` failing; `eps_cagr5` is n/a when year-5 EPS ≤ 0 (it went complex). Test: `tools/valuation/tests/test_worksheet_v141.py`; all stored
  outputs unchanged (135 tests pass).
- **A post-hoc rerun of the panel was attempted and stopped:** those 67 rows now get past the worksheet but crash in the frozen card
  (`decision_card.anchor_outcomes`: p_blowup / p_le_half arrive as None for these synthetic inputs, and `_outcomes_tagged` would carry negative
  multiples). The card stays frozen until after the Jan–Feb 2027 season; this goes into the post-season patch set with v1.6/v1.6b.
  **Practical rule until then:** for a turnaround or trough-cycle subject with a bear case below zero equity value, set that scenario's
  `eps_path` so year-5 EPS is ≥ 0 and carry the loss through the blow-up probability instead (document it in the dive).
