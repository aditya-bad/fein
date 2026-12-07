# Pearl Global Industries Ltd (NSE: PGIL; BSE 532808) — LIVE deep dive #14 (method test, protocol v1.5, stages 2→7; first Textiles draw; third cloud-only dive)

**Date:** 2026-12-05/06 (price date 04-Dec-2026) · **Analyst:** Claude (cloud) · **Status:** live (not practice). Its paper calls are scored.
**Purpose:** test the deep-dive method on a company **drawn at random**. This is test material (L9, L21), so there is **no buy/sell verdict**.
Outputs: decision card v1.5 and dated probabilistic calls, scored later against naive base rates.
**Roadmap:** stage 2 (filters) → 3 (signals) → 4 (deep dive) → 5 (valuation) → 6 (decision) → 7 (scoreboard). New in this dive:
(a) the first **contract manufacturer for global brands** (apparel exporter), whose profits sit almost entirely in **offshore subsidiaries** (Hong Kong holding Bangladesh/Vietnam/Indonesia units);
(b) the first live name that has **already re-rated hard** (price 677 → 1,509 in 2026; FY-end P/E median 13.8x → 38.5x TTM) — a test of how the card treats a real growth record bought at a full price;
(c) the third dive done **without agy reading first** (deviation below).
It unlocks: a Textiles evidence line, a component-auditor reading habit (memdb `insight:read-component-auditor-names`) and a 14th live card.
Research, not SEBI-registered advice.

> **DEVIATION (recorded before any work, L61):** The Pi was down. agy did not read first, so the L61 order is broken for dd14, and **no agy job was queued**
> (nothing to score later unless the user asks for one). The promise ledger was built by hand from public documents (§8).
> **NSE:** reached from the cloud only through the repo's own `tools/nse_fetch.py` and `tools/detectors/fein_common.py`, unchanged, with no workaround of any kind. Through them we got the bhavcopy, the announcements, the transcript and AR lists, the SHP XBRL, and the PDFs (via `nse_fetch._get`). The NSE pledge API returned an empty list, so encumbrance was read from the SHP XBRL flags (precedent: earlier dives).
> BSE was not needed. Yahoo (price history, consensus) and screener (10-yr series) were used as noted. `tools/news/news.py` was **not run** this time (open item §12).

Source tags:
- `[AR26 p.N]` Annual Report FY2025-26 (NSE AR file `AR_29444_PGIL_2025_2026_A_21588223_25062026141211.pdf`, filed 25-Jun-2026, 313 text pages). `[AR25]` FY2024-25 AR (`AR_26653`, filed 30-Jun-2025).
- `[Q2R]` Q2 FY27 results (05-Nov-2026, with balance sheet and cash flow), `[Q2PR]` its press release, `[Q2IP]` investor presentation; `[Q4PR]`/`[Q4IP]` FY26 press release / presentation (14-May-2026).
- `[TR mmm-yy p.N]` earnings-call transcripts (20 files, Aug-2022 → Nov-2026, NSE, incl. the 24-Sep-2026 analyst/investor meet). p.N = PDF page incl. the cover letter.
- `[NSE ann]` Reg-30 filings 2022-2026 (197 announcements listed; ~35 read): board outcomes, postal ballots, voting results, ESOP allotments, ICRA, NSE clarification.
- `[VOTES]` `tools/governance/votes.py` on the NSE voting-result filings (dissent net of promoter votes).
- `[SCR]` screener.in consolidated (04/05-Dec-2026). `[YH]` Yahoo v8 chart (PGIL.NS 12y daily; ^CRSLDX) and quoteSummary (06-Dec-2026).
- `[BHAV]` NSE sec_bhavdata_full_04122026.csv (DATE1 04-Dec-2026). `[EST]` = my estimate, method shown. `[unverified]` = single source.

Money in ₹ crore. Per-share figures are **post 1:1 bonus** (Sep-2026) unless marked "pre-bonus". **Two sources for P&L lines:**
- FY26 revenue 5,024.60 / PAT 270.03 / attributable EPS 30.17 (60.34 pre-bonus) `[AR26]` = [SCR] 5,025 / 270 / 30.
- Q2 FY27 PAT 125.76 (attributable 125.78) and H1 attributable 226.29 `[Q2R]` = [SCR] 126 and 99 + 126.
- Price 1,509.40 `[BHAV]` = `[YH]` 1,509.40 = [SCR] 1,509. Shares 9.2513 cr → mcap 13,964 = [SCR] 13,964.
Single-source figures are marked; ratios are re-derived.

## 0. Selection (full log in `PGIL_selection/`)
- Prereg `PGIL_selection/prereg_selection.md` (copy of dd13's with seed **20261223**, Consumer Durables added to the covered sectors, SYMPHONY excluded), sha256 `623f38c8…bcd`, committed **88f1671 before the frame was built**.
- Frame: 05-Dec bhavcopy 404 (Saturday) → **04-Dec-2026** (3,563 rows). 1,547 universe symbols, 1 unpriced (LAL), 811 in the ₹1,000-20,000 cr band; 35 excluded names present (none in Textiles).
- Draw: 12 sectors → **Textiles** (35 eligible). Shuffled order starts PGIL, LUXIND, SPAL, KKCL, FAZE3Q …
- **Walk #1 PGIL = subject, 0 skips.** (a) documents: 197 announcements, no scheme; 16 ARs incl. FY26; 20 transcripts. (b) governance: the "Change in Auditors" filing is the secretarial auditor (RSM); ICRA upgraded A→A+ / A1→A1+ (28-Jan-2026). (c) pledge: API empty; SHP 30-Sep-2026 encumbrance flags false; promoter 59.91%. (d) PEAD: Q2 FY27 SUE +3.32 → quintile 5 (not the avoid window). (e) solvency: not red, 0 flags, ICR 3.52x.
- Frame note: universe share counts are pre-bonus, so the rule-2 mcap (6,971 cr) is about half the true 13,964 cr. Both are inside the band; the draw is unaffected.
- Commits 88f1671 (prereg), 551f9ef + fe5bbb8 (walk log and evidence).

## 0b. Rule zero: edge before depth
What could we know that the market does not? Honestly, little. PGIL has 8 analysts (Yahoo), an Investor Day (Sep-2026) and quarterly calls; the growth story (China+1, Bangladesh, FTAs, tariff relief) is well told and already in the price — the stock is up 2.2x in 2026 and the P/E went from 22x (Mar-2026) to 38.5x. The places where reading beats the consensus are narrow and are all **quality-of-earnings** questions: (1) cash conversion and factoring (H1 FY27 CFO ≈ 0); (2) who audits the 90% of profit earned offshore; (3) the tax rate (~12%) and its Pillar-2 future; (4) the Guatemala promise record. None of these is a claimable mispricing; they are things to score.

## 1. S2 checklist (disqualifiers v3; every rule dated 04-Dec-2026)
| Rule | Status | Evidence |
|---|---|---|
| H1a fake cash | pass | Cash 550 + current investments 103.5 vs borrowings 958 (Sep-2026) `[Q2R]`; interest 104 TTM vs other income 33 [SCR]. Cash and debt are both working-capital tools of an exporter (packing credit, factoring), not idle cash beside debt. |
| H1b implausible economics | pass | EBITDA 5-6% (FY15-FY21) → 9-10% (FY23-FY26), ROCE 19-22% [SCR]; realisation ~₹700-750/piece `[TR Aug-26 p.9]`; FY26 78.1 mn pieces shipped `[Q4PR]` → ~₹640/piece on group revenue (incl. non-garment items) — consistent. |
| H1c unverifiable profits | pass (soft flag) | S.R. Dinodia & Co. LLP (group auditor) relies on other auditors for 8 subsidiaries: assets 2,523.97, revenue 5,026.54 before eliminations, PAT 244.6 `[AR26 consolidated audit report]` ≈ all of revenue and ~90% of PAT. The material ones are audited by **Deloitte Touche Tohmatsu** (Pearl Global HK, since 22-Jul-2024) and **Rahman Rahman Huq, a KPMG member firm** (Norp Knit Bangladesh, since 12-Dec-2023) `[AR26 CG report item n]`. Q2 FY27 limited review relies on others for 4 foreign subsidiaries. |
| H2 auditor exit / modified opinion | pass | FY26 opinions unmodified; KAM revenue recognition; CARO clean; audit-trail Rule 11(g) exceptions noted `[AR26]`. |
| H3 rating non-cooperation | pass | ICRA A+ / A1+ (upgraded 28-Jan-2026) `[NSE ann]`; Feb-2025 call mentions the earlier upgrade to A `[TR Feb-25 p.8]`. |
| H4 pump | pass | Main board, median ADV ~₹15.8 cr (6 months) `[YH]`, 8 analysts. |
| H5 related-party leakage | pass (soft flag) | Shifalli Seth (promoter, NED) employed by Pearl Global USA up to ₹1.50 cr/yr (postal ballot Mar-2025); KMP short-term pay consolidated 15.45 vs standalone 4.99 → ~10.5 cr paid by subsidiaries (FY25 10.73 vs 5.11), per person not disclosed `[AR26; AR25]`; the consolidated RPT note omits amounts with a "<1% of revenue" statement. Small vs PAT 278. |
| G1 pledge | clear | 0% (SHP XBRL flags false; NSE pledge API empty). |
| G2 accounting trouble (5y) | watch | No restatement. NSE sought clarification in Mar-2025 (Q3 FY25 results not in Schedule III format; reply 05-Mar-2025) and levied a ₹42,000 penalty in FY25 `[NSE ann; AR26 CG p.183]`. |
| G3 dilution | clear | QIP ₹149.50 cr (FY25; statement of deviation 11-Feb-2025) ≈ 3%; ESOP allotments 1.09 lakh + 22,150 shares (Oct/Nov-2026). |
| G4 solvency | clear | solvency_screen FY26 not red, 0 flags, ICR 3.52x. |
| Q CFO/PAT | watch | FY22-FY26: −1.3x, 2.4x, 2.1x, 0.76x, 1.47x [SCR]; **H1 FY27 CFO 4.87 vs attributable PAT 226** `[Q2R]`. |
| Q negative FCF | watch | FY17, FY20, FY22 negative; FY15-FY26 FCF 703 vs PAT ~1,125 (62%) [SCR]. |
| Q other income | clear | 37.13 vs PBT 310.53 (12%) `[AR26]`. |

## 2. Map (L1)
- **What it does:** cut-and-sew garment maker and sourcing partner for ~mid-market US/UK/EU apparel brands (knits, wovens, outerwear, activewear). FY26 installed capacity ~101 mn pieces (100.8 in the deck), shipped 78.1 mn (FY25 74.3) `[Q4IP; Q4PR]`.
- **Where:** India 25.9 mn pcs (incl. Bihar, new), Bangladesh 59.7 mn (Norp Knit and others), Vietnam 7.1, Indonesia 4.8 (PT Pinnacle, now 99.92% owned after buying 9.99% for $1.406m), Guatemala 3.3 (80% owned, loss-making) `[Q4IP]`. Bangladesh +6-7 mn added in Q2 FY27 `[Q2PR]`.
- **Who pays:** 90% of revenue from 11 customers (8 in FY25) `[AR26]`; US about half of revenue. Each customer keeps PGIL to a single-digit share of its own sourcing `[TR Aug-24 p.11]`.
- **Where the profit is (FY26, AR26 Note 49/AOC-1):** Pearl Global (HK) consolidated 245 cr = **90.8%** of group profit; within it Norp Knit 52, Vietnam 75.7; parent (India) 69; Guatemala −38.5 (net assets −101.7); Gogreen (Bihar) −17.9. The HK/UAE hub structure explains the ~12% tax rate. AGM 2026 approved an FZCO (UAE)–Norp Knit RPT as billing shifts from HK to UAE (0% dissent).
- **Tailwinds/headwinds:** US reciprocal tariff on India cut from 50% to 18% `[AR26 chairman]`; India–UK FTA in force 15-Jul-2026; EU FTA expected 2027; Guatemala back to 0%. Bangladesh: unrest Nov-2026, wage revision due Dec-2026 `[TR Nov-26]`.
- **Targets:** ₹9,000-10,000 cr revenue and EBITDA 12-14% by FY30 (Investor Day 24-Sep-2026); capex ₹900-950 cr capitalised by FY29 (Q2 call p.8) vs ₹675-725 cr to FY30 in the Investor Day deck (p.22 question) — two numbers six weeks apart.

## 3. Financials re-derived (L2) `[SCR; AR26; Q2R]`
| FY | Sales | OP | OPM | PAT | EPS (post-bonus) | CFO | FCF | ROCE |
|---|---|---|---|---|---|---|---|---|
| FY15 | 1,024 | 50 | 4.9% | 24 | 3 | 32 | 2 | 6% |
| FY19 | 1,758 | 100 | 5.7% | 67 | 8 | 75 | 4 | 14% |
| FY20 | 1,685 | 82 | 4.9% | 22 | 2 | 64 | −32 | 10% |
| FY21 | 1,491 | 67 | 4.5% | 17 | 2 | 95 | 64 | 5% |
| FY22 | 2,714 | 159 | 5.9% | 70 | 8 | −92 | −142 | 12% |
| FY23 | 3,158 | 275 | 8.7% | 153 | 17 | 365 | 325 | 19% |
| FY24 | 3,436 | 325 | 9.5% | 169 | 20 | 352 | 229 | 21% |
| FY25 | 4,506 | 417 | 9.3% | 231 | 27 | 176 | 81 | 22% |
| FY26 | 5,025 | 484 | 9.6% | 270 | 30 | 398 | 208 | 20% |
| TTM Sep-26 | 5,814 | 576 | 9.9% | 358 | 39.3 | — | — | — |

- **FY26 from the AR:** revenue 5,024.60, other income 37.13, PBT before exceptional 310.53, exceptional −1.23; tax current 52.36 + deferred −11.54 = 40.82 → **effective ~13%**; PAT 270.03, attributable 277.65 (NCI −7.63, Guatemala). EBITDA 463.9 (9.2%) reported; company "adjusted" 10.3% ex reciprocal tariff and Bihar/Guatemala start-up losses. CFO 398. Dividend ₹14.5 pre-bonus (~25% of PAT). Workforce 30,200.
- **H1 FY27** `[Q2R; Q2PR]`: revenue 3,329.79 (+31.1%), Q2 1,801.53 (+37.2%). Adjusted EBITDA H1 348 (10.5%), Q2 184 (10.2%). Q2 other expenses 404.8 vs 235.5 includes ~98 cr pass-through "value-added logistics" revenue with ~96.5 cr cost, plus a **one-time net tariff gain ~10 cr** — together ~11.5 cr of H1 EBITDA `[TR Nov-26 p.6, p.13]`. Exceptional −4.56. Attributable PAT H1 226.29, Q2 125.78; EPS H1 24.50. Tax ~11.5%.
- **Three EPS views (L44):** TTM reported 39.3 → **38.5x**; TTM core (ex other income 33 and the ~10 cr tariff gain, after ~15% tax) ~35.3 → **42.8x**; normalised FY27E 42.4 → **35.6x** (worksheet start, §10); consensus FY27 42.71 / FY28 53.99 (8 analysts, Yahoo 06-Dec-2026) → 35.3x / 28.0x.
- **Balance sheet** `[Q2R]`: borrowings 687 (Mar-26) → 958 (Sep-26); cash 704 → 550; current investments 103.5; net worth 1,438 → 1,634. Net debt ≈ −58 (Mar, net cash; AR26 net debt/equity −0.04) and ≈ 305 (Sep) → seasonal average ~100 used (L45). Screener's "borrowings" 1,218 at Sep-26 includes lease and other liabilities [single-source; not used].
- **Cash conversion (the key line):** H1 FY27 consolidated CFO **4.87 vs 273** a year earlier: receivables 407 → 795, inventory 882 → 1,056, payables +246; capex 173 `[Q2R]`. Management: receivable days rose from ~30 to ~50 on "deferment of factoring" and late shipments, to normalise in Q3-Q4 `[TR Nov-26 p.3, p.8]`. Back in Nov-2023: "most of our receivables are definitely factored" `[TR Nov-23 p.11]`. AR26 does not disclose the derecognised (factored) amount — only "other receivables ₹14.32 lakh recoverable from banks for factoring". **So FY23-FY26 CFO and the 30-day receivable figure partly reflect a financing choice.** The ~₹388 cr rise in receivables in H1 is roughly what factoring had been carrying.
- **Margin history:** the step-up from ~5% to ~9-10% came in FY23 with scale (Bangladesh acquisitions, US sourcing shift). Reported EBITDA has not yet crossed 10% for a full year.

## 4. Unit economics, capex and returns (L3) — ROIIC two ways (L42)
1. **Group ROCE / incremental:** ROCE 19-22% pre-tax FY23-FY26 [SCR]; company formula 27.7% `[AR26]`. Incremental FY23→FY26 [EST]: NOPAT roughly +180-190 cr on capital employed up ~₹1,000 cr (equity incl. the ₹149.50 cr QIP plus borrowings) → **~19% post-tax**. Used ROIIC 20% (base), 12% (bear), 30% (bull).
2. **Per-piece payback:** not computable — capex per piece of capacity is not disclosed for the cut-and-sew units. The Bangladesh backward integration (knitting/processing, ₹350-375 cr, ₹200 cr approved, operational early 2028) is a different, more capital-heavy business than cut-and-sew; its return is unknown and probably lower [EST].
- **Acquisitions:** small and cheap (Bangladesh units 2022-2024 "partnership" model with a 15-20% ROCE hurdle `[TR Aug-22 p.7; Feb-23 p.9]`; Indonesia minority buy-out $1.406m). Guatemala (2023-) is the exception: losses every year, net assets −101.7.
- **Capex plan:** CWIP 225 + capacity 325-350 + backward integration 350-375 = ₹900-950 cr FY27-FY29 `[TR Nov-26 p.8]` vs FY26 CFO 398 → FCF stays thin for three years unless factoring is used again.

## 5. Cost drivers (L4), ranked (FY26 consolidated, % of revenue 5,024.60) `[AR26 consolidated P&L]`; D&A 87.27 (1.7%)
1. Materials 2,143.76 + purchased goods 521.96 − inventory change 31.67 = **2,634 (52.4%)**.
2. Employee benefits **956.33 (19.0%)** (30,200 people; Bangladesh wage revision due Dec-2026).
3. Other expenses **970.33 (19.3%)** (job work, freight, power, logistics; in FY27 also the pass-through logistics).
4. Finance cost 103.22 (2.1%; 104 TTM) — includes discounting/factoring cost; if factoring is cut, interest falls but receivables rise.
5. Tax ~12-13% — a cost driver here because the profit is offshore; Pillar-2 (15% minimum, groups above €750m revenue, ~₹7,500 cr) could add ~2-3 pp [EST, not modelled beyond 15%].
Sensitivity: 1 pp of EBITDA margin = ₹63 cr = ₹5.8/share after tax on FY27E revenue.

## 6. Governance, ownership, related parties (L5)
### 6.1 Contested approvals and whether they were used (L72 reading habit; L74: **not a score**) `[VOTES; NSE ann; AR26]`
| Date | Resolution | % against net of promoter votes | What it enables | Used within 12 months? |
|---|---|---|---|---|
| 26-Sep-2022 (AGM #4) | Appoint S.R. Dinodia & Co. LLP as statutory auditor (5 years) | **27.04%** | The group audit for FY23-FY27 by a firm that relies on component auditors for ~all revenue | Yes — auditor for FY23-FY26; relies on Deloitte HK / KPMG-member Bangladesh |
| 21-Mar-2025 (postal ballot #7) | Shifalli Seth (promoter NED, Pulkit Seth's wife) to hold an office of profit as Head-Design at Pearl Global USA, up to ₹1.50 cr/yr | **30.62%** (institutions 37.05%) | A promoter-family salary paid offshore, outside the standalone pay disclosure | Probably yes, **not separately disclosed**: AR26 lists her as NED; consolidated KMP short-term pay 15.45 vs standalone 4.99 (FY25 10.73 vs 5.11) — subsidiary-paid ~5.6 → ~10.5 cr [derived]; who received it is not shown |
| 21-Mar-2025 (postal ballot #5) | Deepak Seth to continue as NED beyond age 75 | 21.63% (institutions 26.17%) | Founder stays chairman | Yes |
| 24-Jul-2025 (AGM #2) | Re-appoint Shifalli Seth (retires by rotation) | **33.98%** | Board seat; she chairs the NRC-side committee listed on p.80 | Yes |
| 2023 AGM | Deepak Kumar (82.2%), Shailesh Kumar WTD (69.2%) | high % on a tiny institutional base | — | Shailesh Kumar resigned Jun-2026 |
Reading: the contested items here are **family pay and board seats**, not capital moves (contrast SYMPHONY's s.186 limit, L72). Each approval was used. The pay item is the one an outsider cannot follow, because the subsidiary-paid amount is not split by person. AGM 2026 items (incl. the FZCO–Norp Knit RPT) and the Aug/Sep-2026 bonus ballot: low dissent. L74 says heavy dissent did not predict returns in our frozen test — so this is a reading habit, not a flag in the card's gate.

### 6.2 Board, management, pay `[AR26]`
- Promoters: Deepak Seth (chairman, NED), Pulkit Seth (vice-chairman, NED, 30.11%), Shifalli Seth (NED). PDS Ltd (a Seth-family listed sourcing company) is a related enterprise. Personal guarantees from Deepak and Pulkit Seth back the borrowings.
- Promoter holding 66.18% (Mar-24) → 62.81% → 61.16% (Mar-26) → 59.91% (Sep-26) `[SCR; SHP]`: QIP dilution plus sales (Deepak Seth sold 6.25 lakh pre-bonus shares in FY26).
- MD Pallab Banerjee FY26 pay **₹999.97 lakh, 478.92x the median employee, +55.4%** (PLI 548.31, perquisites 223.43) — paid in part through ESOP perquisites.
- Independent directors left Dec-2024, Mar-2025, Jun-2026; WTD Shailesh Kumar resigned Jun-2026 `[NSE ann]`.
### 6.3 Related parties, legal, other
- Consolidated RPT note omits amounts under a "<1% of revenue" statement; standalone RPTs with subsidiaries are large by nature (sourcing hub). No loans to firms where directors are interested (NIL) `[AR26 CG item m]`.
- Statutory audit fee ₹48.50 lakh (group, incl. limited review) `[AR26 CG item k]` — small for a ₹5,000 cr group, consistent with most audit work being done by component auditors.
- No material litigation found in the AR text; NSE penalty ₹42,000 (FY25).

## 7. Override table (L7)
| Item | Decision | Why |
|---|---|---|
| Survival core-asset threat | not set | No licence/lease is a core asset (L40); tariffs and FTAs are demand factors. |
| Both-flags balance sheet (L39) | not triggered | Pledge 0%; ICR FY26 3.52x; TTM EBIT (576 + 33 − 97 = 512) / 104 = 4.9x. |
| L44 core EPS | done | 39.3 / 35.3 / 42.4 (§3). |
| L68 basis | both normalised | FY27E start; no warning. |
| Card P(≤0.5x) anchoring warning | read, kept anchored | The model tail (28%) is a **valuation** tail (exit at 14x in the bear case from 38.5x), not company-specific evidence like a lease or debt wall; the card's mechanical anchoring (19.4%) is accepted. Either way the size is 0. |
| L61 order | broken (deviation) | Pi down; no agy job. |
| Credibility | descriptive only (L71) | 0.50 strict. |

## 8. Promise credibility: **0.50 strict (6/12 resolved; 0.63 with partly as half); descriptive only (L71)**
Ledger: `PGIL_promises/promises.csv` (24 rows, 13 transcripts + 1 presentation, page-tagged), reading in `PGIL_promises/credibility.md`.
- Revenue/capacity: **5/5 kept** ("15-20% CAGR over three to four years" `[TR May-23 p.3]` → 16.7% FY23→FY26).
- Margins: met **late and only on the adjusted basis** ("double digit EBITDA … FY25 or mid of FY25" `[TR Nov-22 p.11]`; FY26 reported 9.2-9.6%).
- **Guatemala breakeven: 0/3, five dates** (Nov-23, Feb-25, May-25, Feb-26, May-26); the Nov-2026 call gives none.

## 9. agy comparison (L61 scoring): first pass 07-Dec-2026 (NON-BLIND)
The dive ran without agy (Pi down); `second-opinion-pgil-2026-12` (Gemini 4 Neon High per MODEL.txt — the output self-reports "effort 0.50
(Medium)"; trust MODEL.txt) ran after this file was public, so it is scored as a **non-blind** second opinion.
Output: `research_notes/Antigravity/queue/second-opinion-pgil-2026-12/second_opinion.md`.

**P(3x in 5 yrs): agy 11% vs ours 3%, base 21%.** agy's own table needs FY32 PAT ₹1,400–2,100 cr (25–36% CAGR from FY27E) and it says
management's own plan gives +35–78%, "nowhere near 3x" — yet it lands at 11%. Same pattern as JKPAPER (agy anchors near half the base rate
even when its arithmetic says much lower). We keep 3%.

| agy point | vs this file |
|---|---|
| Profit is offshore: HK 90.8% of PAT; Guatemala −38.5 (net worth −101.7) | agreed (§3) |
| ~₹900–950 cr capex FY27–FY29 incl. backward integration | agreed (§4) |
| US ~50%, 24 customers = 90%, no long-term contracts; ETR 12.7%, Pillar Two | agreed (§4–5) |
| Factoring deferral: receivable days 30 → 50, H1 borrowings +₹210 cr | agreed (§4, "the key line") |
| Component auditors cover ~90% of PAT | agreed; our reading (CG report names the material-subsidiary auditors) is more complete |
| Subsidiary-paid KMP pay ~₹10.5 cr; promoter-family office of profit | agreed (H5) |
| Bangladesh riots Nov-2026, 3-year wage cycle; 40% hike = −300–350 bp | agreed in substance (wage risk §5); margin sensitivity figure new — analyst's number, mgmt "acknowledged" |
| **NEW: FY26 consolidated CFO ₹398 cr includes an ₹85.77 cr non-cash FCTR add-back** | new to us — **VERIFIED 07-Dec** (Pi `pi_verify.md`: FCTR 8,577.43 lakh inside operating profit before WC changes, AR p.274). Ex-FCTR CFO ≈ ₹312.6 cr → FY26 CFO/PAT 1.47x → ~1.16x |
| **NEW: standalone India: operating PBT before other income ~₹1.3 cr; 98% of standalone PBT is other income (₹42.7 cr dividends from subs)** | new framing; consistent with §3 — **VERIFIED** (other income 77.64 of PBT 78.95; subsidiary dividends 42.73 = ~54% of standalone PBT) |
| **NEW: database-level audit trail disabled (holding + 1 Indian sub); 1 sub keeps manual books; MD on the Audit Committee; MD incentive criteria blank** | new to us — **VERIFIED** (audit trail: holding + 1 Indian sub, subs unnamed; MD Pallab Banerjee on the Audit Committee since 06-Feb-2026 — our verify prompt wrongly named Pulkit Seth as MD; agy did not) |
| Gogreen (Bihar) PBT −₹24.0 cr, net worth −₹13.0 cr, ₹34.9 cr parent loans | we had −17.9 PAT; the loan (7.25%) and negative net worth are new — **VERIFIED** (AOC-1) |

**Effect on the card:** none (frozen v1.5 until after the season). The FCTR add-back verified, so FY26 cash conversion is weaker than our Q
row shows (post-season: compute CFO ex-FCTR in the Q row; soft flags +2: FCTR, audit trail/MD on AC); the open call `fy27-cfo-200cr-plus` is unaffected by definition (reported CFO).


## 10. Valuation, card and forward calls (L8)
**Worksheet v1.4.1** (`tools/valuation/live/PGIL.json` → `PGIL_worksheet.md`). Scenarios written before running. Start: normalised FY27E revenue 6,300, EBITDA 10.0%, D&A 105, tax 15% → NOPAT margin 7.1%, EPS 42.4.
| | bear 35% | base 47% | bull 14% | blow-up 4% |
|---|---|---|---|---|
| Growth yr1 → yr10 | 5% → 5% | 13% → 7% | 18% → 9% | — |
| NOPAT margin yr10 | 5.5% | 7.5% | 9.0% | — |
| ROIIC | 12% | 20% | 30% | — |
| Exit P/E | 14 | 22 | 30 | 0.3x |
| EPS path yr1, yr2 | 38, 38 | 50, 58 | 56, 68 | — |
| DCF value/share | 328 | 618 | 996 | — |
| 5-yr multiple | 0.43x | 1.18x | 2.17x | 0.30x |
- Reverse DCF: the price implies ~31% revenue CAGR for 10 years at today's margin, or a 20.7% NOPAT margin on the base growth path. **Base-case IRR 8.5%** < CoE 12.5%.
- Probability-weighted DCF 563 (−63%). P(≥2x) 13%, **P(≥3x) 3%** (recorded before the calls were written), P(≤0.5x) 28%, P(blow-up) 4%. **EV of the 5-yr multiple 1.02x**, median 0.90x, vs hurdle 1.76x.
- Exit-multiple bet: at the DCF-consistent exits EV 0.64x; at the own median P/E (13.8x) 0.65x. Base and bull need the market to keep paying >1.25x the DCF-consistent P/E — **this is a multiple bet** (L72 rule 3).

**Card v1.5** (`tools/decision/live/PGIL_card.md`; run exactly `python3 ../decision_card.py PGIL_card.json -o PGIL_card.md --calls PGIL_paper_calls.json`, no `--with-worksheet`, code unchanged): **size 0 — blocked by the EV gate: EV 1.14x anchored (raw 1.02x) vs hurdle 1.76x.** Anchored tails: P(blow-up) 9.7%, P(≤0.5x) 19.4%. Survival clear (pledge 0, ICR 3.52x). Kelly f* 0. This is the 14th live zero (L73: read size 0 as "our inputs say not cheap").

**Forward calls (live; memdb seed `memdb/seeds/2026-12-06_live_deepdive_14.json`; specs in `tools/scoreboard/specs.json`):**
| id (thesis:paper-call:PGIL:…) | Claim | P | Naive base | Resolves |
|---|---|---|---|---|
| q3fy27-net-profit-100cr-plus | Q3 FY27 consolidated net profit ≥ ₹100 cr | 0.50 | 0.50 | Feb-2027 |
| fy27-net-profit-395cr-plus | FY27 consolidated net profit ≥ ₹395 cr (consensus 42.71 × 9.25) | 0.55 | 0.50 | Jun-2027 |
| fy28-net-profit-500cr-plus | FY28 consolidated net profit ≥ ₹500 cr (consensus 53.99 × 9.25) | 0.35 | 0.50 | Jun-2028 |
| beats-nifty500-to-sep27 | Price beats Nifty 500 from 04-Dec-2026 (1,509.40 / 24,066.25) to 30-Sep-2027 | 0.40 | 0.50 | Oct-2027 |
| fy27-cfo-200cr-plus | FY27 consolidated CFO ≥ ₹200 cr | 0.55 | 0.60 | Jul-2027 |
| guatemala-breakeven-fy27 | Pearl GT Holdco FY27 PAT ≥ 0 (AR FY27) | 0.20 | 0.40 | Aug-2027 |
| card-2026-12-04-5y-ge3x | 5-yr total-return multiple ≥ 3x | 0.034 | 0.213 | Dec-2031 |
| card-2026-12-04-5y-le0p5x | ≤ 0.5x | 0.276 (anchored 0.194) | 0.113 | Dec-2031 |
| card-2026-12-04-5y-blowup | blow-up | 0.04 (anchored 0.097) | 0.154 | Dec-2031 |

**Kill criteria and pre-mortem:** in the card (FY27 CFO < 50% of PAT; any auditor/component-auditor resignation; top-3 customer loss; new money to Guatemala > ₹50 cr without breakeven).

## 11. What this run taught the method (lesson candidates)
- **Component auditors:** the consolidated audit report's reliance paragraph ("other auditors … ~all revenue") looks alarming alone; the CG report's "material subsidiaries … statutory auditors" item names who actually audits the profit (here Deloitte and a KPMG member). Recorded as memdb `insight:read-component-auditor-names` (single company) — **not** promoted to a lesson: it is a reading habit inside H1c, and the factoring/CFO point is already covered (`case_study:hidden-trap-ge-smooth-earnings`, `insight:flag-negative-fcf-context`). **No L75.**
- **A full price on a real record:** the card handled it as designed — the EV gate binds because the base case needs a 22x exit; the exit-bet table (0.64x at DCF exits) says plainly that the case is a multiple bet.
- **Dissent reading (L74):** the contested PGIL items were pay/board seats; all used; one (offshore family pay) is not traceable in the filings.

## 12. Open items
- Run `tools/news/news.py --tickers PGIL` when convenient (not run this dive); add PGIL to `watchlist.csv` if the user wants it tracked.
- Q3 FY27 results (~Feb-2027): receivable days, CFO, Guatemala, tariff gains.
- FY27 AR (~Jun-2027): factored amount (if disclosed), entity split, KMP pay paid by subsidiaries, component auditors, Pillar-2 commentary.
- Bangladesh wage revision (Dec-2026) and political situation.

## Sources
- NSE PGIL AR FY2025-26 (AR_29444, 25-Jun-2026) and FY2024-25 (AR_26653, 30-Jun-2025): https://nsearchives.nseindia.in/annual_reports/
- NSE filings (via `tools/nse_fetch.py`): Q2 FY27 outcome/press release/investor presentation (05-Nov-2026); FY26 outcome/press release/presentation (14-May-2026); Q1 FY27 outcome/press release (05-Aug-2026); postal ballot notices and results (18-Feb-2025, 21-Mar-2025, 06-Aug-2026, 07-Sep-2026); AGM voting results (21-Jul-2026); QIP statement of deviation (11-Feb-2025); monitoring agency report (20-May-2025); NSE clarification reply (05-Mar-2025); Shailesh Kumar resignation (06-Jun-2026); ESOP disclosure (21-Oct-2026); 20 call transcripts Aug-2022 → Nov-2026 (https://nsearchives.nseindia.in/corporate/PGIL_*).
- https://www.screener.in/company/PGIL/consolidated/ (04/05-Dec-2026).
- Yahoo v8 chart PGIL.NS (12y daily) and ^CRSLDX; Yahoo quoteSummary earningsTrend (06-Dec-2026) — unofficial.
- NSE bhavcopy sec_bhavdata_full_04122026.csv.
- Selection: `research_notes/Deep dives/PGIL_selection/`.
