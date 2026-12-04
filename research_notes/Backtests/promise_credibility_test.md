# Does past promise-keeping predict the next promises? — results (04-Dec-2026)

**Stage:** 3 (signal: management credibility) → 6 (card input `stage3.credibility`). **Unlocks:** nothing new for the card; it says the
existing credibility scores (n ≈ 10–40 per company) are not yet a usable predictor, and points the effort at more resolved history
(agy resolution of the 18 agy ledgers) and the cohort 1+2 forward test (~Jun-2027). Research, not SEBI-registered advice.

**Pre-registration:** `research_notes/Backtests/promise_credibility_prereg.md`, committed **6a747e1** (6a747e12fe151b0a7805dc5232fcb08c17278e8a)
on 04-Dec-2026 19:30 UTC, before any split-half number or return was computed. Results run 04-Dec-2026 ~19:40 UTC.
Script + outputs: `research_notes/Backtests/promise_credibility_outputs/` (`promise_credibility.py`, `companies.csv`, `promises_used.csv`,
`handcheck_sample.csv`, `results.json`; exploratory `exploratory_returns.py` + `exploratory_returns.csv`).

## Verdict: **NOT ADOPTED**

Companies that kept more of their early promises did **not** keep more of their later ones. The primary rank correlation is
**negative** (ρ = −0.27) and its 95% CI spans almost the whole range; the top-credibility tercile delivered *less* of its next promises
than the bottom tercile. Credibility stays a descriptive card line + the existing −15 pt open-flag; the cohort 1+2 forward test decides.

## Sample
9 companies, 402 resolved promises (224 in the credibility halves, 178 in the test halves). Sources: memdb pilot ledgers (KEC, KPIL,
SKIPPER, UNIPARTS, US-AOS), cohort-2 past ledger (GREENLAM, LANDMARK, SUPRAJIT), JKPAPER hand ledger. Exactly the 9 names the prereg
expected. Excluded by the rule (credibility half < 10 or test half < 5): COFORGE, ENDURANCE, SANSERA, HAPPYFORGE, MPHASIS, SONACOMS,
PERSISTENT, KPITTECH, REPRO, GULFPETRO, SUNFLAG, US-WTS, US-LECO, US-SSD, all cohort-1 names, CHENNPETRO (n = 9). The 18 Antigravity
ledgers have no delivery status and could not enter (prereg §1).

| Company | Ledger | Cutoff C_i | n cred / test | Credibility (strict) | Next-period delivery | partly=½: cred → test | Mix-adj: cred → test |
|---|---|---|---|---|---|---|---|
| US-AOS | memdb | 2025-07-24 | 10 / 8 | **0.90** | 0.13 | 0.90 → 0.25 | +0.43 → −0.30 |
| KPIL | memdb | 2025-05-19 | 39 / 24 | 0.62 | 0.63 | 0.67 → 0.73 | +0.15 → +0.17 |
| SKIPPER | memdb | 2025-04-30 | 29 / 19 | 0.45 | 0.16 | 0.57 → 0.26 | +0.02 → −0.25 |
| JKPAPER | hand | 2022-08-02 | 42 / 27 | 0.43 | 0.44 | 0.56 → 0.50 | +0.01 → +0.00 |
| SUPRAJIT | cohort 2 | 2024-11-12 | 19 / 19 | 0.42 | 0.68 | 0.42 → 0.71 | −0.04 → +0.27 |
| GREENLAM | cohort 2 | 2024-02-05 | 15 / 12 | 0.40 | 0.42 | 0.40 → 0.42 | −0.12 → −0.09 |
| UNIPARTS | memdb | 2025-02-07 | 24 / 23 | 0.33 | **0.78** | 0.46 → 0.80 | −0.10 → +0.35 |
| KEC | memdb | 2025-05-27 | 29 / 29 | 0.31 | 0.14 | 0.38 → 0.19 | −0.18 → −0.37 |
| LANDMARK | cohort 2 | 2024-11-12 | 17 / 17 | 0.29 | 0.53 | 0.44 → 0.62 | −0.11 → +0.13 |

## Results (bootstrap over companies, 10,000 draws, seed 20261204)
| Line | n | Spearman ρ [95% CI] | Top − bottom tercile [95% CI] | Weight |
|---|---|---|---|---|
| **(a) next-period delivery, strict (PRIMARY)** | 9 | **−0.27 [−0.93, +0.56]** | **−0.18 [−0.56, +0.20]** (top US-AOS/KPIL/SKIPPER vs bottom UNIPARTS/KEC/LANDMARK) | decides |
| (a) partly = ½ | 9 | +0.12 [−0.82, +0.86] | −0.02 [−0.36, +0.31] | descriptive |
| (a′) revenue + margin test promises only | 9 | −0.23 [−0.95, +0.59] | −0.15 [−0.55, +0.24] | descriptive |
| (a″) mix-adjusted (leave-one-out group rates) | 9 | +0.05 [−0.86, +0.83] | −0.02 [−0.34, +0.31] | descriptive |
| (b) 12-m excess return vs Nifty 500, real-time credibility | 2 | not run (too few) | — | descriptive |
| (a) strict incl. speaker-bug INTELLECT/RATEGAIN/SFL | 12 | −0.26 [−0.83, +0.46] | −0.14 [−0.43, +0.17] | none |

Pooled promise level: top-tercile companies delivered 19/51 (37%) of their next promises, bottom tercile 31/69 (45%).
Decision rule: ρ ≥ 0.30 → **no**; CI lower bound > 0 → **no**; tercile difference > 0 → **no**.

## What it says (and doesn't)
- **No sign that promise-keeping is a stable, rankable trait at this sample size.** The best "early" record (US-AOS 9/10) fell to 1/8 when it
  cut/re-based its 2026 guidance in Apr–Oct 2026 (China demand, then China sold → discontinued ops; 5 rows scored withdrawn); SKIPPER fell 0.45 → 0.16 and KEC 0.31 → 0.14 as T&D execution and revenue
  guides slipped in FY26; UNIPARTS and SUPRAJIT rose sharply. Dropping US-AOS (not pre-registered, descriptive) gives ρ = +0.05 — flat, not
  positive. The **period** (sector/macro shock in the test window) moved delivery more than the company's history did.
- The mix-adjusted and partly-½ lines are ~0: part of the negative primary ρ is mix (US-AOS/SKIPPER test halves heavier in revenue/dates).
  Nothing in any line approaches the 0.30 bar.
- **What it does not show:** that credibility is useless. n = 9, 8–42 promises per half, three different ledger methods, one 1–2-year
  window per company. A real ρ of +0.3 would be missed most of the time at this n (prereg §6). It does show that our current scores
  (absolute, ~20–40 promises) should **not** carry weight beyond the sector base rate — consistent with L18 (sector-adjust) and with
  P_cred's heavy shrinkage (N/(N+20)) in the forward tests.

## Exploratory (NOT pre-registered; deviation 3) — returns
The prereg's (b) needed ≥ 8 promises *due by* the cutoff; only JKPAPER (23) and LANDMARK (9) had that, so (b) could not run. With
full-hindsight credibility (look-ahead), 12-m excess returns after C_i for the 8 Indian names (`exploratory_returns.csv`): UNIPARTS +36 pp,
KPIL +14, SKIPPER −2, GREENLAM −2, SUPRAJIT −6, LANDMARK −9, JKPAPER −24, KEC −43. Spearman(credibility, excess return) = +0.41 (n = 8,
no CI computed, no weight). Spearman(**same-window** delivery, excess return) = +0.55 — delivery and returns move *together* (KEC missed
and fell 43 pp vs Nifty 500), which is coincident news, not a forecast. Worth a pre-registered test only with many more companies.

## Hand-check of 10 scores (L65; `handcheck_sample.csv`, random.Random(20261204))
| # | Row | Status | Our read |
|---|---|---|---|
| 1 | UNIPARTS normalised margin 18–20% (Nov-25) | delivered | agree (reported 21–23%, above range) |
| 2 | SKIPPER +75k t capacity (Jul-24) | partly | agree (installed ~1 qtr late) |
| 3 | GREENLAM FY24 EBITDA ≥ Q1 12.5% (Jul-23) | delivered | agree (12.8%); the "quote" is the resolver's paraphrase, not verbatim |
| 4 | KPIL FY26 revenue +20% (May-25) | delivered | agree (+21.6% consol) |
| 5 | JKPAPER debt Rs 2,500–2,600 cr (Feb-21) | missed | **debatable** — Mar-21 Rs 2,790 cr is +7% over the top (= partly by the ledger's own 5–15% rule); "missed" holds only if Mar-22 (+21%) is the target date |
| 6 | KEC FY26 growth ≥15% (Feb-25) | missed | agree (+7.6%) |
| 7 | US-AOS 2025 capex ~$75 mn (Oct-25) | partly | agree by the ±5% rule ($70.8 mn, −5.6%); source is a Motley Fool summary, not a verbatim quote |
| 8 | JKPAPER "expand footprint in corrugation" (May-24) | delivered | agree on facts, but it is a vague, non-measurable promise that a strict extractor would have dropped |
| 9 | JKPAPER Sirpur to 100% by Q1 FY23 (Aug-21) | missed | agree (80–85%) |
| 10 | SKIPPER polymer "much healthier" FY26 (Feb-25) | partly | **debatable** — record revenue +11% could be read as delivered; vague target |

7 agree, 3 debatable (2 of them vague promises), 0 clearly wrong. Re-scoring the two debatable status calls would not move any company by
more than ±0.04 and cannot reach the 0.30 bar; scores were not changed (prereg §5). Two ledgers hold paraphrases/secondary summaries in the
quote field — another reason to move to verbatim Neon extraction (L67).

## Deviations from the prereg
1. **Group mapping fix (secondary lines only).** memdb `category_group` holds raw categories for KEC/KPIL/US-AOS (`revenue_growth`,
   `capacity`, `debt_reduction`…), so "use category_group when present" put them outside the five groups. Mapped through the cohort-2 GROUP
   table, plus `capacity → dates`. Primary (a) is unaffected. Before the fix: (a′) n = 8, ρ +0.14 [−0.84, +0.74], tercile +0.18 [−0.10, +0.47];
   (a″) ρ +0.05. After: as in the table. Neither version passes the bar.
2. (b) could not run (2 companies met the ≥ 8 due-by-cutoff rule). Reported as "not run", as the prereg's minimum implies.
3. Exploratory returns section above (look-ahead credibility) — clearly labelled, no decision weight.
4. The speaker-bug sensitivity's bootstrap CI shifted slightly between the two runs (shared RNG stream; −0.26 point estimate unchanged).
5. Spearman ranks implemented in-script (scipy not available under `python3 -I`); average ranks for ties as pre-registered.

## Next
- agy job (no Claude usage): resolve the 18 agy ledgers' FY25/FY26-dated promises against later calls + results (would add ~15 companies with
  ≥ 10 resolved promises each and a common time window, so period shocks can be separated from company traits). Then re-run this exact
  script with a pre-registered addendum.
- Keep cards' credibility as sector-adjusted, descriptive (L18); no extra weight until the forward test scores (~Jun-2027).
