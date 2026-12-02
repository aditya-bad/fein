# Promise ground truth — GREENLAM 2026-11-06 and INTELLECT 2026-07-31 (02-Dec-2026, cloud)

Research, not SEBI-registered advice. Stage 7 (scorekeeping) input quality → unlocks trust in agy promise lists for stage 3/6 credibility signals (L65).

## Ground-truth definition (written 2026-12-02T21:02Z, BEFORE reading either transcript)
A **scoreable promise** is a forward-looking statement made by **management** (not an analyst or moderator) that names a
**measurable target** — a number (growth %, margin, revenue, capacity, utilisation, capex, debt), a date/period, or a specific
event (plant start, launch, approval, deal closure) — such that a later quarter's result or disclosure could judge it **met or
missed**. Excluded: vague aspirations ("we will grow strongly", "focus on profitability") with no number/date/event; statements
of past or current fact (what was done this quarter); analyst numbers that management merely agrees with ("yes", "broadly") unless
management restates the number itself; generic risk caveats. A guidance restated several times in one call counts **once**
(the clearest instance); distinct targets in the same sentence (e.g. revenue growth AND margin) count separately. Conditional
targets ("if demand holds, 18%") count, marked conditional.

**Scoring rule (fixed with the definition).** Each extractor item is matched to the truth list by meaning (same target, same
speaker statement). **TP** = matches a core truth item. **FP** = matches nothing that meets the definition (reason given).
**Neutral** = matches a *borderline* item (has a number or date but fails one test: no deadline, analyst's number only agreed to,
metric not publicly disclosed so it cannot be judged, or an internal "potential"); neutrals are reported but neither rewarded nor
punished in *lenient* precision, and counted as wrong in *strict* precision (TP items / all items). Recall = core truths found /
core truths. One annotator (Claude, cloud) — a single hand read, not a consensus label.

Inputs: transcripts `promises-2026-11/<SYM>/<SYM>_*<date>.txt` (line numbers below), Neon = `promises-2026-11/<SYM>/*.agy.jsonl`
(Gemini 4 Neon High), Hydrogen = `model-test-hydrogen/promises/<SYM>/*.agy.jsonl` (Gemini 4 Hydrogen xhigh), pipeline =
`/root/pt_cache_c2/<SYM>/promises.jsonl` filtered `said_on`.

## Ground truth — GREENLAM Q2FY27 call, 06-Nov-2026 (6 core, 6 borderline)
| ID | Speaker | Line | Quote (short) | Target |
|---|---|---|---|---|
| G1 | Saurabh Mittal (MD) | 111–113 | "adding two more lines in Andhra Pradesh plant … begin commercial production by Q4 of this FY" | AP laminate lines live by Q4 FY27 |
| G4 | Mittal | 338–339 | "probably FY 2029 will be a relevant year where we can have a full capacity utilization" | Plywood full utilisation FY29 |
| G10 | Ashok Sharma (CFO) | 571–572 | "revenue guidance … in the range of around 16%-18%, which we have earlier also guided 18%-20%" | FY27 consol. revenue +16–18% (cut) |
| G11 | Sharma | 580–581 | "margin guidance, specifically for the H2, we will refrain … we believe that it will be better than the H1" | H2 FY27 EBITDA margin > H1 (10.0%) |
| G12 | Sharma | 590–593 | "Difficult to say whether it will be exact 100, but it will be very near to that figure" | FY27 debt reduction ≈ ₹100 cr |
| G13 | Sharma | 617–618 | "Whether 10%, 12% … probably it will be in that range, but may not be 10% to 12%" | FY27 laminate growth ≈10–12% (hedged; number restated by mgmt) |
| *G2* | Mittal | 124–126 | "we should stop losing money at the EBITDA level in the plywood and allied business" | borderline: no deadline |
| *G3* | Mittal | 144–145 | "H2, in our view, will be better than what we have done in H1" | borderline: no metric (G10/G11 carry it) |
| *G5* | Mittal | 355–358 | "current asset base can … deliver about INR5,000 crores of revenue" | borderline: capacity, not a dated target |
| *G7a* | Mittal | 463–464 | "with this plant, we can go up to about INR450 crores of revenue in plywood" | borderline: capacity |
| *G7b* | Mittal | 462 | "at some point at least need one more plant … at least a INR1,000 crores" | borderline: no date, not a commitment |
Excluded (vague/past/analyst): international "numbers will improve" (320), laminates back to "better profit margin and better
revenue growth" (105–108), "pull up the business in laminates" (105), doors/floors "can grow … more profitable" (407–410), "some
more new products" (483), HMR 15–20% / prelam 45–50% (533–535, current mix), Q3 "signs are better" (549).

## Ground truth — INTELLECT Q1FY27 call, 31-Jul-2026 (9 core, 10 borderline)
| ID | Speaker | Line | Quote (short) | Target |
|---|---|---|---|---|
| I1 | Manish Maakan (Pres./CRO) | 152–153 | "The 20% promise, LTM basis, we continue to live up to that in that plus-minus 2-3%" | LTM revenue growth 17–23% |
| I7 | Arun Jain (CMD) | 436–437 | "it will be ₹180 to ₹200 crores with the R&D budget for this year" | FY27 R&D ₹180–200 cr |
| I8 | Jain | 462 | "No shift. Every three quarters, ₹100 crores." | +₹100 cr quarterly revenue every 3 quarters |
| I9 | Jain | 508–511 | "₹950 crores … my cost … ₹700 crores, it will be ₹250 crores EBITDA … next two to three quarters" | Quarterly EBITDA ≈ ₹250 cr by Q3–Q4 FY27 |
| I10a | Jain | 518–520 | "we will be ₹4000 crores by 2028" | Revenue ₹4,000 cr by 2028 |
| I10b | Jain | 519–520 | "₹4000 crores and ₹1000 crores" | ₹1,000 cr (profit/EBITDA, metric unstated) by 2028 |
| I14 | Jain | 698–699 | "designed a technology … will be launched in the next two months" | Deterministic-AI product launch by ~Sep-2026 |
| I16 | Maakan / Jain | 725, 731 | "In the next two months, we'll do the AI conference call" / "We'll do it" | Investor AI call by ~Sep-2026 |
| I20 | Vasudha Subramaniam (CFO) | 843–844 | "we would like to hover around 56-57% of gross margin. So, we are anyway within our target" | Gross margin 56–57% (reiterated) |
| *I2* | Jain | 336–337 | "we will not come back to a ₹550 crore cost base" | borderline: floor statement, not a target |
| *I3* | Jain (to analyst) | 346–350 | Analyst: "improving the EBITDA margin on a FY27 to FY26 basis?" Jain: "Sure, sure. You can assume that." | borderline: analyst's proposition agreed |
| *I4* | Maakan | 356–357 | "how soon we can get to the 900-crore mark" | borderline: no date |
| *I6* | Jain | 421–422 | "iGTB will be … next two to three years, closer to the Flexcube profit margin" | borderline: segment margin not disclosed → unjudgeable |
| *I12* | Jain (to analyst) | 673–676 | Analyst: "15-20% … even with these trends, right?" Jain: "Yeah!" | borderline: analyst's number |
| *I15* | Jain | 707–709 | "another three months … to reverse-engineer our processes … SDLC to AI-DLC" | borderline: internal, not observable |
| *I17* | Jain | 780–782 | "potential to save 60% of development efforts … maybe two quarters later" | borderline: "potential", internal |
| *I22* | Misra (to analyst) | 925–928 | "can we expect something in the next couple of quarters…?" "Definitely we can" | borderline: analyst framing, no amount |
| *I23* | Subramaniam | 306–307 | "We don't see any major increase in the cost" | borderline: no number |
| *I25* | Maakan (to analyst) | 284–287 | Analyst: "15-20% of growth" Maakan: "That's where we are investing and moving towards." | borderline: analyst's number |
Excluded: platform revenue "nothing like de-growth" (245), "operating leverage can start coming now" (343), ₹60–80 lakh revenue per
employee (380, "we don't measure that"), margins "one day … go up" (493), 9th/10th markets "over the period of time" (662),
win-rate "you're going to continue to see" (566–568), Q4 go-lives in Q3 / six weeks early (786, 803–804), no demerger (880).

## Matching
**GREENLAM.** Pipeline (16): TP P5=G10, P6=G13, P7=G12, P8=G11, P14=G4, P16=G1; neutral P1=G5, P3=G7a, P9=G3, P13=G2, P15=G7b;
**FP 5, all "vague"**: P2 doors/floors grow, P4 international improve, P10 laminates recover, P11 laminate margin better, P12 new
products. Neon (5): N1=G1, N2=G4, N3=G10, N4=G12, N5=G13 → **missed G11** (H2 margin > H1). Hydrogen (5): identical to Neon, same miss.
**INTELLECT.** Pipeline (3): P2=I20 TP; P3=I23 neutral; **P1 FP (vague win-rate)**. Missed 8/9 — every Arun Jain promise and Maakan's
20% LTM promise. Neon (13): TP N1=I1, N5=I7, N6=I8, N7=I9, N8=I10a+b, N9=I14, N11=I16; neutral N2=I25 (quote is only "That's where we
are investing…" — the 15–20% is the analyst's), N3=I3, N4=I6, N10=I15, N12=I17, N13=I22; FP 0; **missed I20** (gross margin 56–57%).
Hydrogen (10): TP H1, H3–H7, H9 (same 8 truths); neutral H2=I6, H8=I15, H10=I17; FP 0; **missed I20**.

## Scores (core truths: GREENLAM 6, INTELLECT 9, pooled 15)
| Extractor | Call | Items | TP items | Truths found | Neutral | FP | Recall | Precision lenient TP/(TP+FP) | Precision strict TP/items |
|---|---|---|---|---|---|---|---|---|---|
| Pipeline | GREENLAM | 16 | 6 | 6 | 5 | 5 | **100%** | 55% | 38% |
| Pipeline | INTELLECT | 3 | 1 | 1 | 1 | 1 | **11%** | 50% | 33% |
| Pipeline | pooled | 19 | 7 | 7 | 6 | 6 | **47%** | 54% | 37% |
| Neon | GREENLAM | 5 | 5 | 5 | 0 | 0 | 83% | 100% | 100% |
| Neon | INTELLECT | 13 | 7 | 8 | 6 | 0 | 89% | 100% | 54% |
| Neon | pooled | 18 | 12 | 13 | 6 | 0 | **87%** | **100%** | 67% |
| Hydrogen | GREENLAM | 5 | 5 | 5 | 0 | 0 | 83% | 100% | 100% |
| Hydrogen | INTELLECT | 10 | 7 | 8 | 3 | 0 | 89% | 100% | 70% |
| Hydrogen | pooled | 15 | 12 | 13 | 3 | 0 | **87%** | **100%** | 80% |

## Answer to the L65 trust question
1. **Both sides were partly wrong, but differently.** On GREENLAM our pipeline *over-extracts*: it finds every real promise but adds
   5 vague hopes ("international will improve", "laminates will recover") — 31% of its list is non-scoreable, another 31% borderline.
   On INTELLECT our pipeline *under-extracts badly* (1 of 9). **Root cause found:** `turns/2026-07-31.json` has `roster: 0` and
   labelled **Arun Jain (Chairman & MD) as "analyst"** by a tied content vote (+0.0), so all 27 of his turns were dropped before
   extraction (26 candidates, none from Jain). That is a pipeline bug, not a model judgment: the call's roster is written
   "Mr Arun Jain, Chairman and Managing Director." and was not parsed. Credibility scores already built for INTELLECT from this cache
   miss the CMD's promises (the ₹4,000 cr/2028, ₹250 cr EBITDA, ₹100 cr-per-3-quarters targets).
2. **Neon does not miss much and invents nothing.** 13/15 core promises found, 0 false positives (no vague hopes, no past facts).
   Its two misses are the same type: **targets restated in a hedged or backward-looking way** — "we will refrain from margin
   guidance … but believe H2 will be better than H1" and "we said we would hover around 56–57% … we are anyway within our target".
   Its non-truth items are all *borderline*, mostly **analyst numbers management merely nodded to** (N2, N3, N13) or internal /
   undisclosed targets (N4 iGTB margin, N10, N12) that cannot be judged later.
3. **Hydrogen = Neon on recall (same 13, same 2 misses) and slightly cleaner** (3 vs 6 borderline items) — consistent with L65's
   "not better enough to switch".
4. **Verdict:** Neon promise lists are **usable for credibility scoring** with two guards: (a) Claude drops items whose number is
   the analyst's or whose metric is not publicly reported; (b) a 2-minute sweep for reiterated earlier guidance. Small sample (2 calls,
   15 truths, one annotator) — a third hand-checked call with a different shape (e.g. SUPRAJIT, many promises) would firm this up.
5. **Prompt change for Neon (main error type = missed reiterated/hedged guidance):** add — "Also list guidance that management
   *reaffirms or refers back to* ('as we said earlier, X'; 'we are within our target of X'; 'we will not guide, but we expect Y to be
   better than Z') and directional comparisons with a measurable base (H2 vs H1 margin). For every item output
   `number_source: management|analyst` and `publicly_reported: yes|no`; if the number came only from the analyst and management only
   agreed, set `number_source: analyst`." The second clause turns its borderline items into a filterable flag instead of noise.
6. **Pipeline fixes (higher priority than the agy prompt):** (i) speaker-role fallback — never label as analyst a name that appears
   in the call's management list in the first ~60 lines or that answers questions; on a tied vote default to management for names
   that speak > N turns with no firm affiliation; re-run INTELLECT (and audit other caches for `roster: 0` + high-turn "analysts");
   (ii) tighten the extractor's "vague hope" filter (no number/date/event ⇒ not a promise).

Stage: 7 (scorekeeping) — input quality for the credibility signal (stage 3). Unlocks: using Neon as the bulk promise reader for the
≥10-past-promises-per-company target (L49) once the roster bug is fixed.

**Roster audit (all 87 cached calls in /root/pt_cache_c2/*/turns).** The no-roster content vote is noisy wherever `roster` is empty:
INTELLECT (all 14 calls, no roster parsed) also tags CEOs Rajesh Saxena and Banesh Prabhu as "analyst" on 2025-10-31 and the IR
host Praveen Malik as analyst on 6 calls; RATEGAIN and SFL have junk "management" names ("Sub", "Memb. No.", "AHMAD Date").
Calls with a parsed roster look clean (the high-turn "analysts" there are real analysts). Fix the roster parser for the
"Mr <Name>, <Title>." list format before trusting any INTELLECT credibility number.
