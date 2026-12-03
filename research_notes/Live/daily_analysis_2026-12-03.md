# Daily-check analysis — 03-Dec-2026

Inputs: research_notes/Live/alerts/2026-12-03.{md,csv} (34 new alerts, window 30-Nov..03-Dec; **none on a company we cover**),
research_notes/Live/news/2026-12-03.md (1,801 new items), exchange filings in fein.sqlite for covered names (02–03 Dec),
NSE bhavcopy 26-Nov / 02-Dec / 03-Dec (primary, for price moves). Job health: deploy/pi/healthcheck.sh at 03:01 IST 04-Dec —
collect, detect, pead-update, scoreboard, news all exit 0 on 03-Dec; solvency (weekly) and macro (monthly) not due.
Gaps: SEBI orders/press HTTP 0 again (same as last window). Research, not advice.

## Material for our open calls / dives
| Company | What happened | Verified? | Bears on |
|---|---|---|---|
| **Uttam Sugar (UTTAMSUGAR)** | **UP raised the 2026-27 cane SAP** (cabinet, 03-Dec): "up to ₹50/qtl" (TOI, Indian Express, Business Standard, Zee), "₹20–50/qtl" by variety (Financial Express), "~10% across varieties" (BusinessLine), "SAP to ₹450" (one outlet). Prior: ₹400 early / ₹390 general (2025-26). Haryana farmers protesting for ₹600. Stock −1.8% on the day (₹390.05), +2.2% vs 26-Nov | **Hike: verified (5+ outlets).** Exact variety-wise table: **not yet verified** — need the UP GO / cabinet note | **Biggest item today.** UP is ~74% of Uttam's crush. Our calendar sensitivity: +₹10/qtl ≈ ₹30–39 cr EBITDA (15–19% of TTM). If the general variety also rises ~₹50, that is ≈ ₹150–195 cr of extra cane cost for a full season before any sugar-price/MSP offset — directionally against all three margin/profit calls (Q3 OPM ≥12% P 0.45, FY27 OPM ≥10% P 0.35, FY27 PAT ≥₹100 cr P 0.25). Our low P's already priced a hike; this confirms the size is at the top of the range we feared. Don't edit frozen calls; log as evidence. Uttarakhand SAP usually follows ~4 weeks later. |
| **India Cements (INDIACEM)** | −3.45% on 03-Dec (₹305.35), −1.4% vs 26-Nov. Upstox: NIFTY Cement −4.8% in 3 days (UltraTech, Ambuja, India Cements all down >5%). **UltraTech (parent) filed Reg 30(11) rumour verification**: material price move on 03-Dec, "no event or information … purely market driven" | Price: primary (bhavcopy). UltraTech filing: primary (NSE) | Sector-wide de-rating, not company news. No direct effect on Q3 OPM ≥13% / revenue ≥₹1,200 cr; mildly negative for "beats Nifty 500 to Sep-27". UltraTech denying any pending announcement = nothing new on the **merger-scheme-by-Sep-27** call. ⚠ Name trap: the "India Cements **Capital** open offer revised to ₹12.03 / payment by 4-Dec" headlines are about a **different listed company** (India Cements Capital Ltd), not INDIACEM. |
| **Chennai Petroleum (CHENNPETRO)** | No filings. +0.7% on 03-Dec (₹1,279.90) but −6.9% since 26-Nov. News hits are noise (recruitment ad, a US school "CPCL", RTA office move, a chart-pattern note) | Price: primary | Calls were made 03-Dec, so 03-Dec close ₹1,279.90 is effectively the starting point for "beats Nifty 500 to Sep-27". Nothing touches the Q3 PAT ≥₹1,000 cr / FY27 PAT ≥₹5,000 cr / CBRPL calls. |
| **Utkarsh SFB (UTKARSHBNK), AU SFB (AUBANK)** | RBI final guidelines (03-Dec) for SFBs moving to universal banks: net worth ≥₹1,000 cr and assets ≥₹50,000 cr (ET, Business Standard; RBI press release 04-Dec 00:05) | Multiple outlets + RBI press feed | Utkarsh: far from the asset bar, but none of our Utkarsh calls is about a universal licence → no change. AU: check (not verified tonight) whether its existing application/approval is affected; our AU call (FY27 credit cost ≤90 bps) is unaffected. |
| **Sunflag (SUNFLAG)** | +4.8% on 03-Dec (₹394.25), +8.0% vs 26-Nov. No filing, no company news. UK opened an anti-dumping probe into **coated** steel from four countries | Price: primary | Sunflag makes special-steel bars, not coated flat steel → UK probe is not relevant. Move is unexplained; no call change. |
| **Tata Steel (TATASTEEL)** | SEBI has no objection to the revised APL Apollo deal (Tata Steel statement); a VP (Sandeep Bhattacharya) resigned 02-Dec (Reg 30 filing) | Headlines + primary filing | Our only call (Dutch decarbonisation agreement by Mar-27) is unaffected. |
| **BSE (BSE)** | SEBI approved derivatives on the MSCI BSE India index (company filing 02-Dec); stock +2.7% (₹4,078.60); Macquarie "Outperform" | Primary filing | Mildly positive for "Q3 FY27 revenue record ≥₹1,566 cr" (P 0.60), but new contracts won't move Q3 much. No change. |
| Kaynes (KAYNES) | +8.65% on Jefferies' positive view; in the F&O ban list (MWPL 102.5%) | Headlines | Price only. Our calls are operating calls → no effect. |
| Bharti Airtel (BHARTIARTL) | DoT penalty ₹1.01 lakh over KYC verification; a price-target cut | Headlines | Trivial. No effect on the prepaid tariff-hike call. |

Alerts on companies we don't cover, kept here for reference: new pledges at SKIL (65.5% of promoter holding), BRFL, JISLDVREQS;
auditor resignations at DAULAT, ECS, NAKSH, BOSS; ORIENTPPR rating downgrade (CK Birla group — memdb `person:group-ck-birla`
says the group is "mostly clean"); OrbiMed sold 12.9% of Suraksha Diagnostic. Crompton's CFO leaves 13-Dec (not covered).

## Price moves vs our open calls (NSE close 03-Dec; vs 26-Nov)
Biggest falls: AFCONS −4.2% (wk +1.0%), INDIACEM −3.5%, INTELLECT −3.0% (wk −6.0%), SBICARD −2.8%, RATEGAIN −2.4% (wk −6.9%),
LANDMARK wk −9.7%, GODREJPROP wk −7.4%, CHENNPETRO wk −6.9%. Biggest rises: KAYNES +8.7%, SUNFLAG +4.8%, JASH +3.9%,
SKIPPER +3.5%, SONACOMS +3.2% (wk +9.9%), GALAXYSURF wk +9.5%. None of our open calls is a short-term price call, so these
are context only.

## Market context (judgment)
Sensex −263 and Nifty below 25,650: the third straight fall, with banks dragging (18 of 22 bank stocks showed a short buildup) ahead of the
**RBI policy decision**. Still consistent with the "peak/plateau" and "inflation sticks" scenarios
(research_notes/Macro/scenarios_2026-11-28.md). Gold lenders are asking RBI for relief after an 18% fall in the gold price, which is a
watch item for gold-loan NBFCs, none of which are in our open calls.

## Follow-ups
1. **Uttam Sugar:** get the UP cabinet note/GO with the variety-wise 2026-27 SAP and add it to
   `research_notes/Deep dives/UTTAMSUGAR_price_calendar.md` (row 1). Re-run the EBITDA sensitivity at the actual general-variety
   number. Watch for Uttarakhand (~4 weeks).
2. **India Cements:** keep the merger-scheme watch; ignore India Cements Capital headlines (different company).
3. **AU SFB:** check whether the new ₹50,000 cr / ₹1,000 cr norms change anything about its universal-bank application.
4. **Pi:** SEBI fetch still HTTP 0. Carry-over from the last window: the outcome of Utkarsh's 23-Jul-2026 NCLT hearing.
