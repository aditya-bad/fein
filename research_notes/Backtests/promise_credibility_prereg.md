# Pre-registration — does past promise-keeping predict the next promises (and returns)? (written 04-Dec-2026, before any split-half outcome)

**Stage 3 (signal: management credibility)** → feeds the stage-6 card input `stage3.credibility` (card frozen; this test only decides
whether credibility deserves weight there). **Unlocks:** if adopted, credibility can carry weight in cards before the cohort 1+2 forward test
scores (~Jun-2027); if not, it stays a descriptive line + the existing −15 pt open-flag only. Research, not SEBI-registered advice.

## 0. What has and has not been seen before writing this
Seen: per-company totals of resolved promises and their overall status counts (already published in the pilot notes, cohort-2 README and
JKPAPER credibility.md). **Not seen:** any split of a company's record into an early (credibility) and later (test) half, any correlation,
and no prices/returns for these companies over these windows. The extraction and resolution of every ledger were done before this question
was asked (they were built for other purposes), so the ledgers are blind to this test.

## 1. Sample (which ledgers, inclusion rules)
Resolved-promise ledgers in the repo (one row = one promise statement with a status):
| Source | Companies | Notes |
|---|---|---|
| memdb `promise` records (`memory/store/promise/`) | KEC, KPIL, SKIPPER, UNIPARTS, COFORGE, ENDURANCE, SANSERA, HAPPYFORGE, MPHASIS, SONACOMS, PERSISTENT, KPITTECH, REPRO, GULFPETRO, SUNFLAG, US-AOS, US-WTS, US-LECO, US-SSD | pilot ledgers (Claude pipeline + Claude review) |
| Cohort 2 `past_c2.json` | GREENLAM, LANDMARK, SUPRAJIT (+ INTELLECT, RATEGAIN, SFL) | LLM resolver + Claude review |
| Hand ledger `Deep dives/JKPAPER_promises/promises.csv` | JKPAPER | 2018–2026, hand-scored |
| Cohort 1 `forward_test_2026-11/ledger.json` (past) | 12 cos | 1–6 resolved each → cannot pass the rule below |
| CHENNPETRO live dive §8 | CHENNPETRO | n = 9 → fails the rule |
| **Antigravity ledgers** `Antigravity/queue/promises-*/` (18 cos) | — | **promises only, no delivery status** → cannot be scored without a resolution pass; excluded here. Not edited. A resolution job is the follow-up (agy queue). |

- **Resolved** = status in {delivered, partly, missed, moved-goalpost, withdrawn, silently-dropped}; excluded: pending, unverifiable,
  not yet due, empty. memdb records: latest merged version per id.
- **Speaker-bug companies (L67): INTELLECT, RATEGAIN, SFL excluded** from the primary run (not re-extracted). Reported once as a labelled
  sensitivity "with them"; it carries no decision weight.
- **Per-company cutoff C_i** (split in time): sort the company's resolved promises by `said_on` (call date). C_i = the earliest call date
  such that the number of resolved promises said on or before C_i is ≥ max(10, ceil(N_i/2)). Credibility set = said_on ≤ C_i; test set =
  said_on > C_i. **Include a company only if credibility set ≥ 10 and test set ≥ 5.** (Ties: whole calls stay on one side.)
- All rows are used as recorded (re-dated / reaffirmed promises are separate rows, as each ledger records them). No row is re-scored for
  this test; the hand-check in §5 is reported, not used to change scores.

## 2. Credibility and outcomes
- **Credibility (primary)** = delivered / resolved in the credibility set (strict: partly, moved-goalpost, missed, withdrawn,
  silently-dropped = 0). **Sensitivity:** partly = 0.5 (both in credibility and outcome).
- **(a) Primary outcome: next-period delivery rate** = delivered / resolved in the test set (same scoring).
- **(a′) Secondary: subsequent earnings delivery** = test-set delivery restricted to revenue + margin promises (groups below); companies
  with < 3 such test promises dropped from this line.
- **(a″) Mix-adjusted sensitivity (L18/L26: dates slip, margins get met):** each promise gets an expected rate = pooled delivery rate of
  its group (revenue / margin / dates / balance_sheet / other) computed from all OTHER companies' credibility sets (leave-one-company-out);
  credibility and outcome are re-expressed as mean(y − expected). Group map: cohort-2/pilot GROUP table from
  `forward_test_2026-11-c2/build.py` (memdb rows use `data.category_group` when present); JKPAPER: debt, capital_allocation → balance_sheet;
  margins, costs, earnings → margin; revenue, volume, packaging_business → revenue; capacity, capex, pulp_integration,
  acquisition_integration → dates; rest → other.
- **(b) Secondary: 12-month excess return after the cutoff** vs Nifty 500 (Yahoo `^CRSLDX`, price index — not TRI; stock = Yahoo `adjclose`
  of `<SYM>.NS`). Start = first close strictly after C_i; end = last close on or before C_i + 365 days; only if end ≤ 2026-12-03. India
  only (US-AOS excluded from (b)). To avoid look-ahead, (b) uses **real-time credibility**: credibility-set promises whose deadline
  ≤ C_i (deadline = ISO date if parseable, else said_on + 365 days); company kept in (b) only if ≥ 8 such promises.

## 3. Test
- **Spearman rank correlation** ρ(credibility, outcome) across companies (average ranks for ties).
- **Top-vs-bottom tercile difference** of the outcome: k = floor(n/3) highest-credibility vs k lowest-credibility companies (ties broken
  by larger credibility-set N, then ticker).
- **95% CIs by bootstrap over companies**: 10,000 resamples with replacement, `numpy.random.default_rng(20261204)`, percentile method.
  ρ is recomputed per resample (resamples with zero rank variance are skipped and counted). Tercile difference: companies resampled within
  their fixed tercile (stratified), difference of means.
- Also reported (descriptive): promise-level pooled test-set rates for top vs bottom tercile companies.

## 4. Decision rule (stated now)
- **ADOPT credibility as a card signal** (i.e. recommend that a company's past delivery rate be given weight beyond the sector base rate at
  the next card revision) **only if** for the primary outcome (a), strict scoring: **ρ ≥ 0.30 AND the 95% CI lower bound > 0 AND the
  top-minus-bottom tercile difference > 0.** Otherwise: **NOT ADOPTED** — credibility stays a descriptive line + the existing open-flag;
  the pre-registered cohort 1+2 forward test (~Jun-2027) remains the decider.
- (a′), (a″), partly-½ and (b) are **descriptive only**. They can be reported as agreeing or disagreeing but cannot flip the verdict.
  A negative or null (b) is not evidence against (a) at this n, and a positive (b) is not evidence for adoption.

## 5. Checks
- **Hand-check (L65):** 10 resolved rows drawn with `random.Random(20261204)` from the pooled included rows; for each, read the quote and
  the recorded evidence and judge whether the status follows. Report agree / disagree; scores are NOT changed for the primary run.
- Report n companies, n promises in each set, per-company table, and every deviation from this document.

## 6. Honest caveats (stated now)
- **n will be ~9 companies** (expected: KEC, KPIL, SKIPPER, UNIPARTS, GREENLAM, LANDMARK, SUPRAJIT, JKPAPER, US-AOS). A Spearman CI on 9
  points spans most of [−1, 1]; the rule will most likely return NOT ADOPTED unless the effect is large. This is a **descriptive** check of
  whether promise-keeping is a stable trait, not a proof.
- Sectors are confounded with credibility (T&D, auto parts dominate); the mix-adjusted line is the partial guard.
- The two halves share management, analysts and the resolver, so a positive ρ partly reflects consistent *resolver* style per ledger,
  not only management behaviour; the ledgers came from 3 different methods (pipeline, LLM resolver, hand).
- Returns over one 12-month window per company on ≤ 8 stocks are noise-dominated.
