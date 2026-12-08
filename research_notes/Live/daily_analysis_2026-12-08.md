# Daily analysis — 08-Dec-2026 (Tue; scheduled jobs ran on the Pi)

Jobs: all of tonight's Pi jobs ran rc=0 — PEAD update (24 companies announced results in 4 days), collect (11/11 steps), detect (window
05–08 Dec, 59 new alerts), scoreboard (326 open, 0 resolved), news (1,777 new items, 27 material with the company named), pushed 22:39 IST
(`Pi: scheduled results 2026-12-08`). Antigravity queue stopped by the user at 10:00 IST. Research, not SEBI-registered advice.

**Data caution — the 15 pledge alerts are mostly an artefact.** Every pledge_cross / pledge_up alert compares the 08-Dec snapshot with a
04-Dec snapshot in which the symbol was **absent** (the Pi was down 04–07 Dec), so "0% → X%" means "first seen", not "newly pledged".
Several carry stale shareholding dates (RAJVIR SHP Jun-2021, EDUCOMP/SELMC/NITINFIRE Mar-2026), and FEL's "pledge_down 61%→0%" rests on a
Mar-2023 SHP. Do not read any of them as new pledging without the NSE pledge filing. (Post-season, infra frozen: detect.py should
not fire pledge alerts when the earlier snapshot lacks the symbol.)

| Item | What | Confidence | Effect on our work |
|---|---|---|---|
| **EICHERMOT** (1 open call: Q3 FY27 OPM ≥24%) | Board appointed Walker Chandiok & Co as statutory auditor for 5 years from the 2027 AGM. | Filing read (Reg 30, 08-Dec); reason cited: Sec 139(2) — mandatory rotation | Routine rotation, not a resignation. No effect on the call. |
| **ICICIBANK** (1 open call: Q4 NIM > Q3 NIM) | ICICI among 9 banks raising lending rates after the 04-Dec RBI hike. | Headline (1 source) | Repo-linked loan repricing is the mechanism management cited for the Q4 NIM recovery (memdb analysis:agy-promises-icicibank-2026-11). Mildly supportive; call frozen. |
| **GODREJCP** | CFO Vishal Kedia ceases w.e.f. 10-Jan-2027. | NSE filing | Not ours. Third large-cap CFO exit in two days (JUBLFOOD, PGHH on 07-Dec). |
| **ADANIPOWER** | GQG Partners fund bulk-sold 44.4 cr shares (2.30% of equity, ₹8,043 cr). | NSE bulk-deal data | Not ours. Large foreign-holder exit, noted. |
| Auditor exits: **DAULAT** (resignation), **ECS** (casual vacancy after resignation), **AIFL**, **UWCSL** | Mid-term auditor changes at small caps. | Filings | Not in our universe of calls; hard-filter events only. |
| **DPWIRES** rating downgrade; CFO/CS exits at ALKOSIGN, GARNET, BOSCH-HCIL, IXIGO, AIKPIPES, RHETAN, VAMAWOVEN | KMP/rating events. | Filings | Not ours. |
| Insider buy clusters: HEXAGON (4 promoters), NCLIND, HINDCON, CENTURYPLY, USHAMART; GALLANTT promoter sold 0.66% | Mostly tiny top-ups (≤0.03%). | SAST filings | Insider-cluster signal untested (no prereg); not signals. |
| US: **NVDA** | Board/legal headlines continue (shareholder suit, probe of donations). | Several headlines | US universe only; no open call. |

**Cloud work today (not daily jobs):** Antigravity promise-ledger drafts checked against our open calls for HCLTECH, HDFCAMC, HDFCLIFE,
HINDALCO, HINDUNILVR, HONASA, ICICIBANK, ICICIGI, INFY (memdb `analysis:agy-promises-*`); HAPPYFORGE recall 19/19. Notable: INFY's FY27
guide was cut twice in a row (mid 2.5→2.25→1.5%), which leans against our "Q3 midpoint raised" call (P=0.55). SHP download for test #22:
1,114/1,547 at 21:35 IST, 2 retryable errors (FLEXITUFF, PFC).
