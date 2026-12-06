# Daily analysis — 06-Dec-2026 (Sun; cloud run, Pi down)

Jobs run in the cloud (FEIN_DATA=/root/fein-data): weekly solvency screen 1547 symbols (ok 1399, financial_alm 146, 2 no data;
6,743 s — first attempt hit the 2-h shell limit at 400 and resumed from cache) · scoreboard ok · news ok (1,088 new, 35 material).
Pi still down (no commits/mailbox activity since 04-Dec). Research, not SEBI-registered advice.

| Item | What | Confidence | Effect on our work |
|---|---|---|---|
| **Solvency screen 06-Dec** | 66 graded red — **same 66 names as 29-Nov** (same FY Mar-2026 annual data; the screen only moves when annual numbers change). | Screen output | No new names. Published to Live/solvency/solvency_2026-12-06.md. |
| **SEPC — a MISS, not a coverage gap** (corrects 05-Dec note) | SEPC *is* in the universe. FY26: net worth +₹1,919 cr, interest cover 2.17x, CFO **−₹263 cr**, short-term debt 112 > cash 75 + ½CFO. Fired only S2b (untested India variant) + S3. India S5 = ≥2 of S1/S2/S4 (S3 deliberately excluded) → not red. Lenders classified accounts NPA on 04-Dec, ~8 months after FY-end. | Screen CSV + company filing | Scorekeeping: one miss. Pattern = working-capital/CFO stress in a contractor, which an annual balance-sheet screen sees late. **One case is not a reason to change a frozen tool** (L66); log it and count S3+negative-CFO misses at the post-season review. |
| **ORIENTPPR rating rationale (read)** | CARE downgraded bank facilities A → A− (Stable), ST A1 → A2+, "weaker-than-expected operating performance, resulting in **operating losses during FY26 and H1 FY27**". LT facilities enhanced ₹232 → ₹343 cr. Screen: EBIT −79, interest cover −3.2x, S2+S3 (not red: S3 doesn't count in India S5). | Company letter (NSE PDF, read in full); CARE's own rationale not fetched (rating-agency sites not automated) | 18 months of operating losses at an integrated peer = sector-wide realisation pressure, not one bad quarter. **Supports our normalised (not trailing) EPS for JKPAPER (dd12)** and raises the risk on our JKPAPER Q3 profit call. JKPAPER itself: S3 only, interest cover 2.6x, net worth ₹5,520 cr — no solvency concern. |
| Paper anti-dumping | DGTR recommends 5-yr anti-dumping duty on Chinese sublimation paper (and rubber). | Headlines (several) | Niche grade; small help to the sector's import problem at most. Note in the JKPAPER watch, no call change. |
| Markets | Sensex −852 (second day down) on oil prices and rate-hike fears. | Headlines | Consistent with the 04-Dec re-weight (inflation-sticks 30%). FOMC 8–9 Dec is the next signpost. |
| H-1B / PERM audit | US Labor Dept launches nationwide H-1B/PERM fraud audit. | Several headlines | IT services cost/visa risk; no live call depends on it. Watch. |
| SpiceJet | Auditors disclaim FY26 opinion, "significant doubt" on survival. | Headlines | Not in our universe (screen cannot see it). |
| UTTAMSUGAR | SKM protest over cane prices in Punjab (07-Dec). | Headline | Cane-price politics continue; UP SAP already set (450/430/380). No change. |

**Finished this weekend:** minority-dissent test (#21) **NOT ADOPTED** (L74): primary r5 +0.89x [−0.85, +3.39], o_fail −6.6 pp;
event study −0.8 pp/yr [−20.4, +14.5]. Kept as a reading habit in deep dives, not a score.
**Post-season list (+2):** solvency md label "S5 ≥2 of S1-S4" is misleading for India (S3 excluded) — relabel; review SEPC-type misses (S3 + negative CFO).
**Next:** live dive #14 and this week's pre-registered test; Pi return → agy queue.
