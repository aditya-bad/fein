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
