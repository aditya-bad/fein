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
