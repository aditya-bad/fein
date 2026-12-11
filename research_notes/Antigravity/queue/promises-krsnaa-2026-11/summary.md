Extracted by Claude (cloud subagent) on 2026-12-11 for queue job promises-krsnaa-2026-11 (cloud lane, not agy). Inputs: 8 NSE transcripts Feb-2025..Nov-2026.

Output: `promises.jsonl` (125 records). Every quote was string-checked against its source text, with whitespace normalised and hyphen line-breaks rejoined. Each record also has `status_in_later_calls` and `later_evidence`, which cites a later call and page. This is research, not SEBI-registered advice.

## What each file is

| File | Filed | Call date | Event |
|---|---|---|---|
| KRSNAA_20022025122422_543328_Signed.txt | 20-Feb-2025 | 2025-02-13 | Q3 FY25 earnings call (host JM Financial) |
| KRSNAA_19052025204023_543328_signed.txt | 19-May-2025 | 2025-05-13 | Q4/FY25 earnings call (Equirus) |
| KRSNAA_19082025192818_543328-Signed.txt | 19-Aug-2025 | 2025-08-12 | Q1 FY26 earnings call (JM Financial) |
| KRSNAA_14112025215032_543328_Signed.txt | 14-Nov-2025 | 2025-11-10 | Q2 FY26 earnings call (PhillipCapital) |
| KRSNAA_11022026112906_543328_Signed.txt | 11-Feb-2026 | 2026-02-06 | Q3 FY26 earnings call (PhillipCapital); no CFO on the call |
| KRSNAA_29052026173048_543328.txt | 29-May-2026 | 2026-05-26 | Q4/FY26 earnings call (Equirus); interim CFO |
| KRSNAA_19082026164027_543328_Transcript.txt | 19-Aug-2026 | 2026-08-14 | Q1 FY27 earnings call (Equirus) |
| KRSNAA_07112026191611_543328_Signed__1_.txt | 07-Nov-2026 | 2026-11-03 | Q2/H1 FY27 earnings call (Stellar IR) |

All 8 files are quarterly earnings-call transcripts filed under Reg 30. None is another kind of event. The filename stamp is the filing date, which is 4–7 days after the call.

## Per call: counts and the 3 most important items

| Call | Records (P/R/C) | 3 most important |
|---|---|---|
| 2025-02-13 | 20 (16/4/0) | 1) Reaffirmed FY25 revenue growth of 25% (the figure came from an analyst) → **missed**, actual 16% (-012/-013). 2) Receivable days: HP+Karnataka to 90 days by FY25, company to 65–70 days by FY26 → **both missed** (-005/-006). 3) Maharashtra: 15 CT + 17 MRI live, earning revenue from Q1 FY26 → **missed**, MRIs only went live in Q1 FY27 (-002). |
| 2025-05-13 | 10 (7/1/2) | 1) Receivables at 90–100 days by FY26 end → **missed**, actual 139 (-005). 2) Retail at 5–8% of FY26 revenue → **kept**, about 8% (-002). 3) FY26 growth to beat FY25's 16% → **missed**, about 7.8% (-006). |
| 2025-08-12 | 18 (13/3/2) | 1) Rajasthan award (42 mother labs, 135 satellite labs, 1,300+ collection centres) fully operating by FY26 → **missed** (-001). 2) Rajasthan capex INR200–250 cr for INR300–350 cr a year of revenue → revenue **walked back** (-005/-006). 3) Retail EBITDA breakeven by FY26 end → **missed**; retail at 18–20% of revenue in 2 years → **walked back** (-014/-015). |
| 2025-11-10 | 19 (16/3/0) | 1) Rajasthan: 10 labs in Nov, 25 labs + 500 centres in Dec, the rest by Q4 → **missed** (-002/-003). 2) Receivables from 150 days to about 100 by FY26 end → **missed** (-008). 3) Retail at 8–10% in FY26 (**kept**), 15–20% in FY27 and 40–50% within 5 years (**both walked back**) (-005/-006/-010). |
| 2026-02-06 | 13 (7/4/2) | 1) Rajasthan about INR200 cr revenue in FY27 → **walked back** to INR100–150 cr (-009). 2) Rajasthan implementation done within Q4 → **missed** (-004). 3) FY27 EBITDA margin at least the FY26 level → open (-011). |
| 2026-05-26 | 20 (13/5/2) | 1) Receivables under 120 days for FY27, explicitly lowered from 100 → open, off track (-005/-006). 2) All Rajasthan installations done by Q2 FY27 → **missed**, 75–80% done (-008). 3) INR500 cr capital investment in FY27; Rajasthan FY27 revenue INR100–150 cr → open (-007/-010). |
| 2026-08-14 | 11 (8/1/2) | 1) Retail EBITDA positive by Q2 FY27 → **missed** (-003). 2) Karnataka dues collected by Q2 → **missed** (-009). 3) Retail at 10–15% of FY27 revenue; Rajasthan revenue to double in Q2 → open / not disclosed (-010/-005). |
| 2026-11-03 | 14 (8/4/2) | 1) About INR200 cr of collections in Q3 FY27, against receivables of about INR470 cr → open (-001/-002). 2) Cash-based revenue at 40–45% (about INR400 cr) by FY27 end → open (-003). 3) Retail fully breakeven by Q3 or early Q4; double-digit retail share at FY27 exit → open (-012/-009). |

P = promise, R = reaffirmation, C = comparison. IDs are `KRSNAA-<call_date>-NNN`.

## Already resolvable

These are items whose deadline has passed and whose outcome a later call in this set states.

| ID | Promise | Outcome | Later evidence (file, page) |
|---|---|---|---|
| 2025-02-13-001 / -018 | Jharkhand 2 centres + lab by Q1 FY26 | missed | Pushed to Q2 FY26 (19082025 file, p8) |
| 2025-02-13-002 / -004 | Maharashtra 15 CT + 17 MRI, revenue from Q1 FY26; balance after 6 in Q4 | missed | "Almost 15 MRIs are under implementation" (14112025, p7); 8 inaugurated Q1 FY27 (19082026, p5) |
| 2025-02-13-005 / -014 / -015 | HP+Karnataka receivables 90 (or 90–100) days by FY25; Karnataka normal by March | missed | "150plus kind of days for Karnataka and HP" (19052025, p13) |
| 2025-02-13-006 | Company receivables 65–70 days by FY26 | missed | DSO 139 days (29052026, p5) |
| 2025-02-13-008 | 500+ retail touch points in FY26 | kept | "surged from 362 to 2,414" (19082025, p3) |
| 2025-02-13-012 / -013, 2025-05-13-001 | FY25 growth of 25% (later restated as 20–25%) | missed | "delivered a strong 16% revenue growth" (19052025, p3) |
| 2025-02-13-016, 2025-08-12-018 | Apulki Pune hospital in April 2025, then "next couple of months" | missed (about 9–10 months late) | Launch first reported in the Feb-2026 call (11022026, p5) |
| 2025-02-13-019 | Apulki Kalyan-Dombivli within 18 months | missed | KDMC still "in progress" (07112026, p5) |
| 2025-05-13-002, 2025-08-12-003, 2025-11-10-005 / -007 | Retail at 5–8% (later 8–10%) of FY26 revenue | kept | "approximately 8%" (29052026, p4–5) |
| 2025-05-13-004, 2025-08-12-009 / -016, 2025-11-10-013 / -018 | Maharashtra MRIs: 15 in H1 FY26, 7–8 in Q2, majority by Q3, live by December | missed (all 5) | "Not yet, not yet" (11022026, p12) |
| 2025-05-13-005, 2025-11-10-008 / -009 | Receivables 90–100 days, later about 100, by FY26 end | missed | 139 days (29052026, p5–6) |
| 2025-05-13-006, 2025-08-12-012 / -013 | FY26 growth above 16% / above 15–16% / above Q1's 13% | missed | FY26 INR7,728m vs INR7,171m, about 7.8% (29052026, p6); Q3 and Q4 about 4% |
| 2025-05-13-007, 2025-08-12-011 | EBITDA margin held or improved (27%; analyst's 25–26%) | kept | FY26 27.81% (29052026, p6) |
| 2025-08-12-001 / -008, 2025-11-10-002 / -003, 2026-02-06-004 | Rajasthan rollout: full by FY26, within 6–9 months, Nov/Dec/Q4 milestones, done in Q4 | missed (all 5) | 27 mother labs and 800+ centres, no revenue in Q4 (29052026, p3, p7) |
| 2025-08-12-014, 2025-11-10-014, 2026-02-06-012 | Retail EBITDA breakeven by FY26 end / Q4 | missed | "in the first year, the EBITDA was negative" (29052026, p17) |
| 2025-11-10-004 | Rajasthan revenue adding from Q4 FY26 | missed | "no contribution of Rajasthan" (29052026, p7) |
| 2025-11-10-015 | Retail run-rate of about INR25 cr a quarter at Q4 exit (analyst's figure) | missed | FY26 retail INR60 cr; Q1 FY27 INR19.3 cr (29052026, p6; 19082026, p7) |
| 2025-11-10-019 | Rajasthan cost and revenue in the P&L from Q3 FY26 | partly | Costs from Q3 (11022026, p5); revenue only from Q1 FY27 |
| 2026-02-06-001 / -002 | Some Maharashtra MRI sites live in Q4 | partly | "started launching in the last couple of months" (29052026, p7) |
| 2026-02-06-005 | Most of Rajasthan done by Q4, spillover into Q1 | partly | End Q1 FY27: 31 mother labs, 62 hub labs, 1,228 centres (19082026, p5) |
| 2026-02-06-013 | Touch points up 15–25% | kept | 3,000+ → 3,500+ → 4,000+ (29052026, p5; 19082026, p2) |
| 2026-05-26-008 | All Rajasthan installations by Q2 FY27 | missed | "75% to 80% has been implemented" (07112026, p13) |
| 2026-05-26-009 | Rajasthan revenue from Q1 FY27 | kept | About INR26 cr in Q1 (19082026, p8) |
| 2026-05-26-016 | 10 MRIs in Q1 FY27 | partly | 8 inaugurated (19082026, p5) |
| 2026-05-26-018 | 297 pathology labs by Q2 (analyst's figure, confirmed "Yes") | missed | 259 labs (07112026, p5) |
| 2026-08-14-003 | Retail EBITDA positive by Q2 | missed | "operationally breakeven in the month of September more or less" (07112026, p14) |
| 2026-08-14-007 | Margin up from Q1's 25% | kept | Q2 27% before CSR/ESOP, about 26% after (07112026, p6) |
| 2026-08-14-009 | Karnataka dues by Q2 | missed | Receivables about INR470 cr; Karnataka still delayed (07112026, p4, p8) |

**Totals:** 54 items: 10 kept, 39 missed, 5 partly met.

- **New promises and comparisons only:** 7 kept, 32 missed, 3 partly met.
- **Which kept:** retail share of revenue, touch points, the FY26 EBITDA margin, the Rajasthan revenue start date, and one quarter-on-quarter margin uptick.
- **Which missed:** almost every dated milestone for capacity, receivables or breakeven.

**Not resolvable (12):** other income of INR5 cr a quarter; FY26 capex of INR100–150 cr (later restated as 150–170 cr); 489 collection centres; United Imaging equipment deliveries; Jharkhand in Q2 FY26; the strategic alliances promised by end Q1 FY27; Rajasthan revenue doubling in Q2 FY27 (later reported only "offline"). Two items are unclear: the 6 Maharashtra centres in Q4 FY25 (an analyst said about 2) and lower finance costs.

## Walked back or restated before the deadline

1. **Receivable days:** 65–70 days by FY26 (Feb-25) → 90–100 (May-25) → about 100 (Nov-25) → 139 at FY26 end → "sub 120 days" for FY27. Management said: "we have now looked at bringing it down to 120 days" (May-26). Nov-26 moved to INR terms (about INR470 cr) and a 90–100 day aim over 2–3 years.
2. **Retail share of revenue:**

   | Call | FY26 | FY27 | Longer term |
   |---|---|---|---|
   | May-25 | 5–8% | – | – |
   | Aug-25 | – | – | 18–20% in 2 years |
   | Nov-25 | 8–10% | 15–20% | 40–50% in 5 years |
   | May-26 | – | "double digits" | 25–30% in 3–5 years |
   | Aug-26 | – | 10–15% | – |
   | Nov-26 | – | double digits at FY27 exit | "higher teens going towards 20-plus" in 2–3 years |
3. **Retail EBITDA breakeven:** FY26 end → at about INR100 cr revenue → Q4 FY26 → "positive" in FY27 → Q2 FY27 → Q3 or early Q4 FY27. That is six dates in five calls.
4. **Rajasthan revenue:**
   - Aug-25: INR300–350 cr a year, full in 1.5–2 years.
   - Feb-26: about INR200 cr in FY27, full by FY27 end.
   - May-26 and Aug-26: INR100–150 cr in FY27, with a "headline" of INR200 cr+ and 150–175 at steady state.
   - Nov-26: about INR250 cr annualised, in FY28.
5. **Rajasthan rollout:** full by FY26 / within 6–9 months → Nov / Dec / Q4 FY26 milestones → Q4 with spillover into Q1 → all by Q2 FY27 → 75–80% done in Nov-26.
6. **Maharashtra MRIs:** 8 separate dates, Q1 FY26 → H1 → Q2 → Q3 → December → Q4 → Q1 FY27 (8 of 10 done) → the rest by Q3 FY27.
7. **Other restatements:**
   - FY26 capex: INR100–150 cr (May-25) → INR150–170 cr excluding Rajasthan (Nov-25).
   - FY25 growth: the 25% guidance was recast afterwards as a "20–25% aspiration".
   - HP+Karnataka receivables: the CFO's 90 days became 90–100 days in the same call.

## Key open promises to score next

| Deadline | ID | Promise |
|---|---|---|
| Q3 FY27 (Dec-2026) | 2026-11-03-001 | About INR200 cr of collections |
| Q3 FY27 (Dec-2026) | 2026-08-14-002 | Remaining MRIs (about 9) live |
| Q3 / early Q4 FY27 | 2026-11-03-012 | Retail fully breakeven |
| FY27 | 2026-05-26-005 | Receivables under 120 days |
| FY27 | 2026-05-26-010 | Rajasthan revenue INR100–150 cr |
| FY27 | 2026-05-26-013 | EBITDA margin at least 27.8% |
| FY27 | 2026-05-26-014 / 2026-08-14-008 | PAT margin at least FY26's (about 13%) / "double digits" (H1 was about 8%) |
| FY27 | 2026-05-26-004 / 2026-08-14-010 / 2026-11-03-009 | Retail at 10–15% / double digits |
| FY27 | 2026-11-03-003 | Cash-based revenue 40–45% (about INR400 cr) |
| FY27 | 2026-05-26-007 | INR500 cr capitalised |
| FY27 | 2026-05-26-015 | Retail EBITDA margin equal to the group margin by FY27 end |
| FY27 | 2025-11-10-016 | High-teens revenue growth (H1 FY27: +27%) |
| FY28 | 2026-11-03-007 | Rajasthan about INR250 cr annualised |
| Longer / undated | 2026-11-03-010, -008, -011; 2026-05-26-003; 2026-08-14-001; 2026-11-03-013 | Retail 20%+; ROCE high-teens; working capital 90–100 days; 200+ CT/MRI centres; Himachal Pradesh 34-CT and Punjab PET-CT contracts |

## Oddities and data caveats

- **Wrong year:** Nov-25 says revenue accretion "from Q4 FY '25"; it must mean Q4 FY26.
- **Disputed FY26 growth:** a May-26 analyst says FY26 growth was 1%. The figures management stated give about 7.8%.
- **Rajasthan centre count:** 1,300+ (or 1,335) collection centres in Aug-25, but the Nov-25 schedule adds up to 500 + 1,100 = 1,600. The lab count (177) is consistent.
- **Contradiction within one answer (Aug-25):** retail at "5–8% in 1–1.5 years" and "18–20% in 2 years".
- **HP CT contract length:** "next 10 years" in Aug-26, "15 years plus" in Nov-26.
- **Nov-26 slips:**
  - Accreditation labels are swapped: "NABH-accredited pathology labs" and "NABL-accredited radiology centers".
  - The MD says "almost 35%" growth; the CFO reports Q2 at 32% and H1 at 27%.
- **Unnamed metric:** the Aug-26 "margins … back to double digits" does not say which margin; PAT is the likely reading.
- **Gaps in disclosure:**
  - Rajasthan revenue was given for Q1 FY27 (INR26 cr) and then withheld in Q2.
  - Nov-26 gave receivables in INR, not days. About 158 days is my own estimate (INR470 cr against INR271 cr × 4 of annualised revenue), not a company figure.
- **FY26 PAT** includes about INR22 cr of Apulki value gain, which flatters the FY26 PAT-margin base.
- **Management turnover:**
  - The CFO (Pawan Daga) left by Feb-26; an interim CFO has run the calls since May-26.
  - The ED (Pallavi) left. She is called "Pallavi Jain" in Feb-25 and "Bhatevara" afterwards.
- **Number source:** several targets were first stated by analysts and only confirmed with "Correct", "Yes" or "aspiration". These are marked `number_source: analyst`; weight them lower.
- **Typos kept:** transcript typos ("the r aspirations", "stablise") are left as they appear.
- **Not true earnings promises:** `publicly_reported: no` marks figures the company does not report regularly (retail EBITDA, Rajasthan revenue, cash-based share, ROCE).
