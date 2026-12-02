# Promise-credibility forward test — cohort 2 (Nov-2026; 6 companies, 28 forward calls)

Completed 2026-11-29 (prereg written 2026-11-26). Roadmap **stage 3 (signal: management credibility) → stage 7 (scorekeeping)**.
Same question and rule as cohort 1 (`../forward_test_2026-11/`), built to fix lesson L49 (cohort 1 had only 1–6 scored past promises per
company). Results are **pooled with cohort 1's 38 calls** for the verdict. Unlocks: credibility as a stage-6 decision-card input if the pooled
test passes. Research, not SEBI-registered advice.

- **Pre-registration:** [`prereg.md`](prereg.md) (sha256 43f23229…4563, saved before the frame). Draw: `draw.py`, `selection_order.json`
  (`random.Random(20261211)`, mcap ₹1,000–20,000 cr at the 25-Nov-2026 close; sectors IT, Consumer Durables, Auto & Auto Components).
- **Reading:** full pipeline v1.4 over 13–17 earnings calls per company since Jul-2023 (cache `/root/pt_cache_c2`, backup
  `extraction_cache.tgz`); past promises resolved by `resolve_past.py` (LLM resolver over later-call evidence + screener numbers), then
  Claude-reviewed into [`past_c2.json`](past_c2.json) by `finalize_past.py` + [`review_overrides.json`](review_overrides.json).
- **Rule:** P_base = p0 = leave-one-out sector-peer strict delivery rate in the promise's group (Consumer Durables: pooled all-India group
  rate, no peer ledger); SAC = mean(y − p0) over the company's scored past promises; **P_cred = clip(p0 + N/(N+20)·SAC, 0.05, 0.95)**.
- **Files:** `build.py` → `ledger.json`, `specs_lines.txt`, memdb seed `memdb/seeds/2026-11-26_promise_forward_test_c2.json`
  (28 thesis records, ids end `-pft2`, tags `paper-call`, `promise-forward-test`, `credibility-generated`, `cohort-2`);
  resolver specs appended to `tools/scoreboard/specs.json` (scoreboard tests 37/37 pass).

## Selection and Check B (≥ 10 scored past promises)
All six drawn names that passed Check A also pass Check B — **no Check-B skips, no replacements needed** (next names in each sector's
order, unused: IT AURUM, Consumer Durables MAYURUNIQ, Auto MMFL). Check-A skips (no transcripts at all): BOSCH-HCIL, LAOPALA, BANCOINDIA.
Pool: 187 cohort-2 past promises + 36 cohort-1 + 273 pilot-ledger rows.

## Credibility table (sorted by SAC)
| Company | Sector | N scored | Delivered | SAC | w | Tercile | By group (delivered/N) |
|---|---|---|---|---|---|---|---|
| Suprajit Engineering (SUPRAJIT) | Automobile and Auto Components | 38 | 21 (55%) | +0.065 | 0.66 | top | dates 6/12, margin 6/10, other 3/4, revenue 6/12 |
| Greenlam Industries (GREENLAM) | Consumer Durables | 27 | 11 (41%) | -0.073 | 0.57 | top | balance_sheet 1/4, dates 1/3, margin 4/8, other 1/6, revenue 4/6 |
| Landmark Cars (LANDMARK) | Automobile and Auto Components | 34 | 14 (41%) | -0.074 | 0.63 | middle | balance_sheet 2/2, dates 6/17, margin 0/2, other 4/8, revenue 2/5 |
| Sheela Foam (SFL) | Consumer Durables | 35 | 13 (37%) | -0.090 | 0.64 | middle | dates 3/7, margin 4/7, other 3/13, revenue 3/8 |
| RateGain Travel Technologies (RATEGAIN) | Information Technology | 27 | 13 (48%) | -0.107 | 0.57 | bottom | balance_sheet 0/1, dates 2/5, margin 3/5, other 3/5, revenue 5/11 |
| Intellect Design Arena (INTELLECT) | Information Technology | 26 | 12 (46%) | -0.182 | 0.56 | bottom | dates 2/3, margin 2/8, other 1/5, revenue 7/10 |

Read: five of six companies deliver below their peer/pooled base rate; only SUPRAJIT is above. With N = 26–38 (w ≈ 0.57–0.66), P_cred moves
-0.11 to +0.04 from P_base (cohort 1: ≤ ±0.10, often 0). Pooled cohort-2 delivery by group: revenue 27/52 (52%), margin 19/40 (48%), dates 20/47 (43%), other 15/41 (37%), balance sheet 3/7 — the margin-vs-dates gap seen in cohort 1 (L49: margins 8/10, dates 1/6) is much smaller here.

## Forward calls by due month (28; per company: INTELLECT 4, GREENLAM 6, SFL 5, RATEGAIN 4, SUPRAJIT 6, LANDMARK 3)
| Due | Ticker | Group | Claim | P_cred | P_base | Resolver |
|---|---|---|---|---|---|---|
| 2026-12-31 | SUPRAJIT | dates | starts production of its first EV two-wheeler drum brake system by 31-Dec-2026 | 0.41 | 0.37 | assisted |
| 2027-02-28 | LANDMARK | dates | opens the merged Mumbai (Jogeshwari) workshop replacing three workshops by 28-Feb-2027 | 0.39 | 0.44 | assisted |
| 2027-03-31 | INTELLECT | revenue | FY27 consolidated revenue growth >= 11.4% (12% low end less 5% of target) | 0.44 | 0.55 | structured |
| 2027-03-31 | GREENLAM | revenue | FY27 consolidated revenue growth >= 15.2% (16% low end less 5% of target) | 0.42 | 0.46 | structured |
| 2027-03-31 | GREENLAM | dates | starts commercial production on the two new Andhra Pradesh laminate lines by 31-Mar-2027 | 0.32 | 0.36 | assisted |
| 2027-03-31 | RATEGAIN | revenue | FY27 consolidated revenue >= Rs 2,945 cr (95% of the Rs 3,100 cr upper end) | 0.61 | 0.67 | structured |
| 2027-03-31 | SUPRAJIT | revenue | FY27 consolidated revenue growth >= 9.5% (double-digit less 0.5 pp) | 0.62 | 0.58 | structured |
| 2027-06-15 | INTELLECT | revenue | reports consolidated quarterly revenue >= Rs 900 cr in Q3FY27 or Q4FY27 | 0.44 | 0.55 | assisted |
| 2027-06-15 | INTELLECT | other | Q4FY27 consolidated operating expenses (revenue - EBITDA) <= Rs 735 cr (105% of the Rs 700 cr ceiling) | 0.56 | 0.67 | assisted |
| 2027-06-30 | INTELLECT | margin | FY27 gross margin as the company reports it >= 55.7% (56% less 0.3 pp) | 0.67 | 0.77 | assisted |
| 2027-06-30 | GREENLAM | balance_sheet | cuts net debt by >= Rs 95 cr in FY27 (95% of ~Rs 100 cr) | 0.42 | 0.47 | assisted |
| 2027-06-30 | GREENLAM | margin | FY27 plywood (and allied) segment EBITDA >= 0 | 0.54 | 0.58 | assisted |
| 2027-06-30 | GREENLAM | margin | FY27 chipboard (particle board) segment EBITDA >= 0 | 0.54 | 0.58 | assisted |
| 2027-06-30 | GREENLAM | revenue | FY27 laminate segment revenue growth >= 9.5% (10% less 0.5 pp) | 0.42 | 0.46 | assisted |
| 2027-06-30 | SFL | revenue | FY27 revenue excluding Furlenco >= Rs 4,085 cr (95% of the Rs 4,300 cr low end) | 0.42 | 0.47 | assisted |
| 2027-06-30 | SFL | margin | FY27 EBITDA excluding Furlenco >= Rs 428 cr (95% of ~Rs 450 cr = Rs 400 cr FY26 + Rs 50 cr low end) | 0.51 | 0.57 | assisted |
| 2027-06-30 | SFL | balance_sheet | net debt excluding Furlenco at 31-Mar-2027 <= Rs 578 cr (105% of the Rs 550 cr ceiling) | 0.39 | 0.45 | assisted |
| 2027-06-30 | SFL | revenue | Furlenco FY27 full-year revenue >= Rs 475 cr (95% of ~Rs 500 cr) | 0.42 | 0.47 | assisted |
| 2027-06-30 | SFL | margin | Furlenco FY27 EBITDA margin >= 39.7% (40% less 0.3 pp), as the company reports it | 0.51 | 0.57 | assisted |
| 2027-06-30 | RATEGAIN | revenue | FY27 organic revenue growth over pro forma FY26 >= 11.4% (12% less 5% of target), as the company reports it | 0.61 | 0.67 | assisted |
| 2027-06-30 | RATEGAIN | margin | FY27 adjusted EBITDA margin >= 22.2% (22.5% less 0.3 pp), as the company reports it | 0.50 | 0.56 | assisted |
| 2027-06-30 | RATEGAIN | revenue | FY27 DaaS segment revenue growth (INR) >= 9.5% | 0.61 | 0.67 | assisted |
| 2027-06-30 | SUPRAJIT | margin | FY27 consolidated operational EBITDA margin >= 11.7% (12% less 0.3 pp), as the company reports it | 0.59 | 0.55 | assisted |
| 2027-06-30 | SUPRAJIT | margin | FY27 Global Cables & Mechatronics (GCM) EBITDA margin >= 9.7% (10% less 0.3 pp) | 0.59 | 0.55 | assisted |
| 2027-06-30 | SUPRAJIT | revenue | FY27 Global Cables & Mechatronics (GCM) revenue growth >= 9.5% | 0.62 | 0.58 | assisted |
| 2027-06-30 | SUPRAJIT | dates | FY27 capex >= Rs 190 cr (95% of Rs 200 cr) | 0.41 | 0.37 | assisted |
| 2027-06-30 | LANDMARK | dates | FY27 capex >= Rs 76 cr (95% of ~Rs 80 cr = Rs 50 cr guide + Rs 30 cr) | 0.39 | 0.44 | assisted |
| 2027-06-30 | LANDMARK | margin | Q4FY27 new-car pro forma EBITDA margin >= 1.2% (1.5% less 0.3 pp), as the company reports it | 0.58 | 0.63 | assisted |

`structured` = scoreboard resolves from XBRL/screener; `assisted` = doc scan proposes, a human confirms (company KPIs, segment figures, events).

## Honest caveats
1. **RATEGAIN: 26 of 82 chain heads were not resolved** — the last two resolver batches (promises said Aug-2025 onward) never ran, and the
   numbers check could not be trusted for them (Sojern acquisition inflates screener growth; company "adjusted" metrics differ from screener).
   They are excluded, not guessed. N = 27 still passes Check B, but RATEGAIN's SAC leans on 2023–25 promises. Two more past rows
   (FY26 consolidated / MarTech growth "delivered" only via the Sojern acquisition) were excluded on review. Finishing those 2 batches
   is a cheap job for the Pi/Antigravity; per the prereg it may not change any probability already published.
2. **Past statuses are mostly LLM-resolver output** (Claude reviewed disagreements with the numbers check and a sample; overrides in
   `review_overrides.json`). Error rate unknown; treat SAC as ±0.05-ish noisy.
3. **Many calls are correlated within a company** (e.g. SFL revenue/EBITDA/net debt ex-Furlenco; GREENLAM two segment-breakeven calls), so the
   effective sample is closer to the number of companies (6) than calls. The pooled bootstrap is by company for this reason.
4. **SFL calls use ex-Furlenco figures** (Furlenco became a subsidiary 1-Oct-2026); if the company stops giving the split, the stated fallbacks apply.
5. Cohort 2 alone is "insufficient" by the minimum-data rule (6 < 8 companies); the verdict is the pooled cohort 1 + 2 test after FY27 results (~Jun-2027).

## Flag added 03-Dec-2026 (L67) — calls unchanged (pre-registered)
INTELLECT's past-promise ledger was built with a speaker-role bug (CMD labelled analyst; roster not parsed on all 14 calls), so its
SAC (−0.182) and P_cred are unreliable. RATEGAIN and SFL have noisy speaker labels. Their dated calls stand; at scoring time report
results with and without these three companies.
