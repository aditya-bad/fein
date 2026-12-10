# Daily analysis — 09/10-Dec-2026 (Pi off 09-Dec ~09:50 → 10-Dec ~19:30 IST; nightly ran on restart)

Jobs: the Pi's nightly push `Pi: scheduled results 2026-12-10` covers detect window **07–10 Dec** (64 new alerts, so 09-Dec
filings are included), scoreboard (329 open, 0 resolved), news (only 1 new item: Google News returned HTTP 429 on 88/96 requests,
so **news coverage for 09–10 Dec is thin, not quiet**; SEBI lists HTTP 0). The 09-Dec backfill and SHOPERSTOP news rerun were
requested from the Pi (msg `cloud-20261210-1932-1`, acked); its report is still pending. Antigravity: ONE-OFF 3 jobs on the Pi today
(jash, kaynes, kirlosbros) per the user; the timer stays disabled. Research, not SEBI-registered advice.

**Data caution — pledge alerts are again artefacts.** pledge_cross_50 for CANDC, DHARSUGAR, FEL and pledge_cross_25 for SHIRPUR-G
compare against an earlier snapshot in which the symbol was absent (CANDC, DHARSUGAR, SHIRPUR-G) or a stale SHP (FEL, Mar-2023).
Not evidence of new pledging. Same detect.py issue as 08-Dec (post-season fix list).

| Item | What | Confidence | Effect on our work |
|---|---|---|---|
| **MPHASIS** (3 open calls, made 22-Nov: Q3 FY27 DSO < 100; FY27 CC growth ≥ 10%; FY27 EBIT margin 14.75–15.75%) | Blackstone's BCP Topco IX bulk-sold 2,26,30,244 sh = **11.85%** for ₹5,544.64 cr (≈₹2,450/sh) on 10-Dec. Buyers in the bulk data: ICICI Pru MF 1.40%, BNP Paribas Arbitrage 1.18%, SocGen 1.12% (the rest went to non-reported buyers). | NSE bulk-deal data (1 source; the stake left after the sale is not in the data — check the next SHP / disclosure) | **No direct effect on any of the 3 calls**: all are operating metrics, and a sponsor sell-down does not change DSO, growth or margin this year. Indirect watch-points: (a) if Blackstone is exiting fully, management incentives and the "sponsor-driven" deal pipeline may change; (b) a change of control/board seats would be a Reg 30 filing. Overhang removal is a price story, not a call input. Probabilities unchanged. |
| **BLACKBUCK** | Accel India IV sold 1.48% (₹136 cr); SBI MF bought the same 27 lakh shares. | NSE bulk data | Not ours. VC → domestic MF hand-off, the pattern after lock-ins end. |
| **PAYTM** | SAIF III sold 1.19% (₹1,308 cr). | NSE bulk data | Not ours. Continuing early-investor exit. |
| Auditor resignations: **GCONNECT, KCDGROUP, MPFSL, PHANTOMFX, SVAINDIA** | Mid-term statutory auditor resignations (09-Dec). | Filings (titles read; letters not opened) | None in our calls or watchlist. Hard-filter events only (stage 2): any of these entering a screen is auto-excluded until the resignation letter is read. |
| CFO / CS exits: **RHIM** (CFO), **KNACK**, **BYLD**, **DAULAT** (CFO, after its auditor resignation on 08-Dec), **KALYANCAP**, **RRFIN**; CS exits HIGHENE, SILVOAK, SIMPLEXCAS, PARIN | KMP churn. | Filings | Not ours. DAULAT has auditor + CFO exits within 2 days — a governance red flag if it ever surfaces in a screen. |
| Insider buy clusters: DHRUV (3 promoters), HINDCON, NCLIND, USHAMART | Promoter-group top-ups. | SAST/PIT filings | HINDCON, NCLIND and USHAMART repeat from 08-Dec (rolling 30-day window). Insider-cluster signal untested (no prereg) → not a signal. |
| **INDIACEM** | Registered office shift to Maharashtra (the only news item). | Headline | Not ours. Admin change after the UltraTech takeover. |

**Scoreboard:** the 3 SHOPERSTOP card calls (made today) had no resolution spec, so they sat in the review queue. Specs added to
`tools/scoreboard/specs.json` (type d, by hand, check from 11-Dec-2031), the same pattern as BBOX. Data entry, not an infrastructure change.

**Cloud work today (not daily jobs):**
- **Live dive #16 SHOPERSTOP:** size 0. Anchored EV 1.47x is below the 1.76x hurdle, and the survival cap fires (pre-Ind AS ICR 0.82x). Shown on a pre-Ind AS 116 basis, the FY26 EBITDA margin is 3.2%, not the reported 14.8% (memdb `analysis:shoperstop-live-deepdive-2026-12`, `insight:pre-indas-bridge-lessee-retailers`).
- **3 cloud-lane promise ledgers** (one-off split with the Pi):
  - YASHO: 33 resolvable promises: 15 kept, 15 missed, 3 partly. Odd item: an MNC advance of ₹120 cr is larger than the ₹85–90 cr project cost; to check.
  - TVSMOTOR: 59 resolvable: 37 kept, 15 missed, 7 partly. Norton launch dates slip.
  - ULTRACEMCO: 39 resolvable: 26 kept, 7 partly, 6 missed. The ₹300/t efficiency target moved to FY28.
  - Outputs are in `research_notes/Antigravity/queue/promises-*-2026-11/`.

**Addendum 23:40 IST (Pi report `pi-20261210-2333-1`, acked):**
- **09-Dec backfill:** complete. 27 of the alerts are dated 09-Dec. Insider/PIT data cannot be backfilled because NSE's own feed stops at 30-Apr-2026.
- **Pi health:** temperature 40–50 °C, no throttling. **The Pi rebooted by itself at about 23:11 IST, cause unknown**; it has no persistent journal to explain it.
- **agy one-off (3 jobs on the Pi):**
  - JASH: 352 records.
  - KAYNES: 288 records. The first run was lost to the reboot, and the saved conversation was resumed.
  - KIRLOSBROS: 75 records.
  - These 3 jobs used about 18% of the weekly Gemini pool, which now has about 8% left.
- **Cloud lane, 3 more jobs** (user request): NEOGEN 185, SHILPAMED 242, MPHASIS 65 records, each with a 10/10 quote spot check. Cross-check against our open calls: memdb `insight:metric-specific-track-record-vs-sector-credibility`.
- **SHOPERSTOP news, 60 days:** 56 items, none material. Upcoming: an investor meeting with VEC Investments on 16-Dec. One headline cites a Motilal Oswal target of ₹435; that is a broker view, not an input to our work.
