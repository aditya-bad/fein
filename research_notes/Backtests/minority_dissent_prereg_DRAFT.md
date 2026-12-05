# DRAFT pre-registration — minority-shareholder dissent as a governance edge (written 05-Dec-2026, before any data is collected)

Status: **DRAFT** (not yet frozen: data source and sample still to be confirmed; freeze with a commit before any outcome is looked at).
Stage 2/3 (hard filter / signal). Research, not SEBI-registered advice.

**Why (three live dives, same pattern):** L70 JKPAPER (scheme moved ~₹360–500 cr of value to promoter entities; non-promoters 1.05% against),
L72 SYMPHONY (loans/investments limit: 6.6% headline against but **34.5% of non-promoter votes against** → ₹217 cr to a loss-making unit within
10 months), L68 CHENNPETRO (institutions 76–92% against every parent-nominated director, net of promoter votes). L73: the valuation card has no
ranking power, so any edge must come from information a formula doesn't use. Voting results are public (Reg 44 / scrutiniser reports, XBRL on
NSE/BSE) but the headline % hides minority dissent because promoter votes are counted in.

**Hypothesis:** companies where non-promoter (public) shareholders vote heavily against a capital-allocation or related-party resolution
subsequently (a) do more value-moving related-party/capital transactions and (b) underperform peers.

**Signal (to be fixed before data):** for each AGM/EGM/postal ballot, compute *non-promoter* against-% = votes against ÷ (votes cast − promoter
votes) per resolution. Flag = any resolution in {related-party transaction approval, loans/investments/guarantee limit (s.186), borrowing limit
(s.180), scheme of arrangement, preferential allotment to promoter group, promoter/KMP remuneration above limits} with non-promoter against ≥ 25%
(threshold set now; sensitivity at 15% and 35%).

**Sample (proposed):** NSE companies ₹1,000–20,000 cr (our usual band), meetings FY2017–FY2021 (so 3–5 yr outcomes exist). Data: NSE/BSE voting
result XBRL / scrutiniser PDFs — collection is bulk reading → **Antigravity/Pi job** (public documents only), Claude verifies a sample.

**Outcomes:** (1) 3-yr total return vs Nifty 500 (and vs sector median); (2) 5-yr blow-up (L54 definition); (3) count of later related-party /
promoter-favouring transactions (descriptive).

**Test:** flagged vs matched unflagged (same year, size tercile, sector); difference in mean/median excess return with bootstrap CIs by
company; logistic for blow-up with leave-one-cohort-out (as L54/L58/L69). **Decision rule (proposed):** adopt as a card soft flag only if flagged
firms underperform by ≥ 5 pp/yr over 3 years with the CI excluding 0 in both halves of the sample, AND the effect survives the size/sector match.
Otherwise record "not adopted".

**Known risks stated now:** headline against-% is easy to find but wrong for this purpose (promoter votes inside); institutional "against" can
be proxy-advisor driven (box-ticking) rather than informed; survivorship (delisted firms must stay in); small n of flagged events.

**Next steps:** (1) confirm a cloud/Pi-reachable source for voting XBRL for 2017–2021 and a promoter-vote split (scrutiniser reports give
category-wise votes); (2) a 20-company pilot to check extraction accuracy; (3) freeze this file (remove DRAFT) and commit before outcomes.

## Source check — 05-Dec-2026 (step 1 done)
- BSE announcements (category AGM/EGM, sub-category "Scrutinizer's Report" / "Voting Results") are reachable from the cloud with the repo's
  `tools/bse_fetch.py announcements <scrip>`; attachments download from bseindia.com/xml-data/corpfiling/AttachHis|AttachLive (curl --http2).
- Tested on SYMPHONY (517385) 38th AGM, 01-Aug-2025: the scrutiniser PDF has the Reg 44 category table for every resolution — **Promoter &
  Promoter Group / Public Institutions / Public Non-Institutions × (E-voting, Poll, Postal ballot)** with shares held, votes polled, for, against —
  plus "Whether promoter/promoter group are interested". So non-promoter against-% can be computed directly; no estimation needed.
- pdftotext -layout keeps the table columns → a parser is feasible; scanned reports need OCR (tesseract is on the Pi, not the cloud) or agy.
- **Next:** 20-company pilot for FY2017–FY2021 meetings (check coverage of older AttachHis files, scanned share, parser accuracy vs hand count),
  then freeze this prereg.

## Pilot result — 05-Dec-2026 (step 2 done; extraction only, no outcomes looked at)
Full write-up: `research_notes/Backtests/minority_dissent_pilot.md`; tool `tools/governance/votes.py`; data
`research_notes/Backtests/minority_dissent_pilot/`.
- **Source:** BSE's structured Voting Results filings (`VotingResults/w` API → XBRL per meeting, 2017+) give the Reg 44 category
  table exactly. 20 seeded companies (13 had meetings in FY2017–21; 7 listed later): **70/72 meetings (97%) read from XBRL, 390
  resolutions, all pass the accounting checks**; the 2 misses are early-FY18 AGMs with no XBRL (one image-only scan).
- PDFs: 117/117 downloadable (pre-2019 only via `CorpAttachment/<yyyy>/<m>/`), but **81% of vote-table PDFs are scans**; the PDF
  table reader agrees with XBRL on all vote counts in 70% of pairs (92% within 0.1 pt on the measure) → fallback only.
- **Hand check:** 16 resolutions × 12 numbers vs the PDF text: 191/192 equal, 0 wrong (1 illegible). **SYMPHONY AGM-2025 s.186:
  34.54% non-promoter against (headline 6.57%)** from both XBRL and PDF — L72 confirmed.
- **Counts only:** flag categories with non-promoter against ≥ 25%: 11 resolutions at 4 of 13 companies (draft definition);
  6 at 4 with the turnout floor / narrow definition below. Headline ≥ 25% would have caught 2.

### Proposed definition changes (DRAFT — the coordinator decides and freezes)
1. **Sample frame point-in-time:** listed on 01-Apr-2017 with market cap ₹1,000–20,000 cr *at that date*, delisted/merged firms kept
   (BSE scrip master + `tools/universe/dead_companies.py`); not today's universe/market cap (look-ahead; 7/20 pilot draws listed after 2021).
2. **Turnout floor:** count a resolution only if non-promoter votes polled ≥ 5% of non-promoter shares held (sensitivity 10%)
   — pilot case: 95% "dissent" at 0.7% turnout (one institution).
3. **Categories:** preferential only when the promoter group is interested; remuneration = executive/promoter/KMP pay (not cost-auditor
   fees or NED commission); split **asset sale** (s.180(1)(a) disposal, subsidiary/stake divestment) from s.180 borrowing/charge and
   decide whether it joins the flag set.
4. **Unit:** company-meeting with ≥ 1 flagged resolution is one event; cluster by company.
5. **Control-change guard:** drop meetings where the promoter group holds < 10% (e.g. an IBC acquirer still tagged as public).
6. **Source:** structured XBRL primary; PDFs (agy/Pi OCR + check) only for meetings without XBRL.
7. Optional, coordinator's call before freeze: a *secondary* arm for heavy dissent on director appointments (most common heavy-dissent
   item in the pilot, 11 at ≥ 25% with turnout ≥ 5%; L68 pattern). Not recommended as primary.
Full run estimate: ~800 companies ≈ 7–9 h of polite BSE requests on the XBRL path, no LLM tokens; ~70–100 gap meetings to agy/Pi OCR.

## FROZEN DEFINITIONS — 05-Dec-2026 (coordinator decisions; written before any outcome was looked at; supersede the proposals above)
Decisions on the pilot's D1–D6 (method choices; the user delegated these calls):
- **D1 Frame → the existing L48/L54/L73 India non-financial panel** (`research_notes/Backtests/solvency_india_outputs/panel.csv`, the same
  row rule and weights as `card_strictness_outputs/card_strictness.py`: 205 rows / 129 companies, mcap ₹1,000–20,000 cr at T, failures and
  delistings kept). This removes the look-ahead of today's universe and reuses outcomes built before this hypothesis existed.
- **Primary design (cohort):** FY2018 cohort only (vote XBRL starts 2017, so the FY2016 cohort cannot be flagged). Flag a row if, at any
  meeting dated 01-Apr-2017 … T (the row's start date), a flag-category resolution had non-promoter against ≥ 25% with turnout ≥ 5% (D2).
  Outcomes = the panel's own columns, unchanged: `r5` (5-yr return), `winner` (≥3x), `o_fail` (blow-up), with the panel's `weight`.
  Test: weighted difference flagged − unflagged in mean r5 and in rates of winner / o_fail, bootstrap CIs by company (10,000 draws, seed
  20261205); plus the same within size tercile. **Expected n: ~100 rows, perhaps 10–20 flagged → low power; stated now.**
- **Secondary (event study, all 129 companies, meetings 01-Apr-2017 … 31-Mar-2021):** for each company-meeting with ≥1 flagged resolution
  (D4: one event per company-meeting), 3-yr total return from the meeting date vs the Nifty 500 (Yahoo/NSE public prices; delisted → the
  panel's last price / o_fail rule), compared with all unflagged company-meetings in the same quarter; bootstrap by company.
- **D2 Turnout floor:** non-promoter votes polled ≥ 5% of non-promoter shares held (sensitivity 10%).
- **D3 Categories (flag set):** related-party transactions; s.186 loans/investments/guarantee limits; s.180(1)(c) borrowing limits;
  **s.180(1)(a) asset sales / sale of a subsidiary or stake (included — a classic value-transfer route; sensitivity excluding it)**; schemes of
  arrangement; preferential issues **only when the promoter group is interested**; remuneration **only executive / promoter / KMP** pay.
  Director appointments are **not** in the flag set; they are a separate exploratory line (no weight).
- **D4 Unit:** one event per company-meeting; clustering by company in all CIs.
- **D5 Control-change guard:** drop meetings where the promoter group holds < 10% (sensitivity: keep them).
- **D6 Source:** BSE vote XBRL first (`tools/governance/votes.py`), PDFs only where XBRL is missing; scanned PDFs without XBRL → count as
  "unknown" (not unflagged) and report how many.
- **Threshold sensitivity:** 15% and 35% against (descriptive). **Single-holder check:** report how many flags rest on one holder's votes
  where identifiable (descriptive).
**Decision rule (unchanged in spirit, made concrete):** adopt "minority dissent" as a card **soft flag** only if, in the primary design,
flagged rows have lower weighted mean r5 by ≥ 0.5x (5-yr multiple) **or** a higher o_fail rate by ≥ 10 pp, with the bootstrap CI excluding 0,
**and** the secondary event study points the same way (3-yr excess return ≤ −5 pp/yr, CI excluding 0). Otherwise "not adopted"; if only one
design passes, "promising, re-test forward" (log events from 2026 onward and score in 2029).
**Status: FROZEN.** (File name keeps "DRAFT" for link stability; this section governs.)
