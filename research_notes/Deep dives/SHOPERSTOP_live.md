# Shoppers Stop Ltd (NSE: SHOPERSTOP; BSE 532638) — LIVE deep dive #16 (method test, protocol v1.5, stages 2→7; first department-store draw; Claude read, no agy)

**Date:** 2026-12-10 (price date 10-Dec-2026) · **Analyst:** Claude (cloud) · **Status:** live (not practice). Its paper calls are scored.
**Purpose:** test the deep-dive method on a company **drawn at random**. This is test material (L9, L21), so there is **no buy/sell verdict**.
**Roadmap:** stage 2 (filters) → 3 (signals) → 4 (deep dive) → 5 (valuation) → 6 (decision) → 7 (scoreboard). New in this dive:
(a) the first **rent-heavy retailer** in a live dive since the VMM practice run, so the whole valuation runs on **pre-Ind AS 116** numbers (rent as a cost);
(b) the first live name where the reported Ind AS figures and the economic figures point in **opposite directions** (Ind AS EBITDA 14.8% vs 3.2% after rent);
(c) the first dive done entirely while the Pi was off (user shut it down 09-Dec for cooling) and agy was stopped (user, 08-Dec): Claude fetched and read everything from the cloud.
It unlocks: a retail evidence line for the scoreboard, a "pre-Ind AS bridge" reading habit, and a 16th live card.
Research, not SEBI-registered advice.

> **Pace (L66):** this is the week-of-14-Dec dive, done early (10-Dec) at the user's request ("do analysis of 1 or 2 stocks" while the Pi is off). Only one dive was done, to keep the 1-dive-per-week pace.
> **Deviations, recorded:** rule 8 (Pi fetches) — documents fetched from the cloud with `tools/nse_fetch.py` (selection day) and plain `curl` of nsearchives attachment PDFs (no block met; the repo's `http_get` only parses JSON). No blind agy second opinion (agy stopped). `tools/news/news.py`: Google News / ratings feeds returned HTTP 503 from the cloud (rerun on the Pi: open item). `consensus.py`: ERROR ×2 (as for BBOX/PGIL).

Source tags:
- `[AR26]` Annual Report FY2025-26 (NSE `AR_29443`, filed 25-Jun-2026; read as `pdftotext -layout` in `SHOPERSTOP_docs/`). `[AR25]` FY2024-25 (`AR_26588`).
- `[TR mmm-yy]` earnings-call transcripts (8 files, Jan-2025 → Oct-2026) in `SHOPERSTOP_docs/`.
- `[NSE ann]` Reg-30 filings 08-Dec-2024 → 09-Dec-2026 (236 rows; `SHOPERSTOP_selection/nse_checks/`); PDFs read: CRISIL 12/13-May-2025 and 05-Jun-2026; board outcome 05-May-2026 (results + auditor report); GSSBB preference-share filings (Apr-2025 → Oct-2026); Pahadi OCD sale (Sep/Nov-2025).
- `[SCR]` screener.in consolidated (10-Dec-2026). `[YH]` Yahoo v8 chart SHOPERSTOP.NS (10y daily). `[NSEIDX]` NSE ind_close_all_10122026.csv.
- `[EST]` = my estimate, method shown. Single-source figures are marked.

Money in ₹ crore. **Two sources for the main lines:**
- FY26 revenue 5,043.32 / PAT -36.09 / EPS -3.28 `[AR26 consolidated P&L]` = [SCR] 5,043 / -36 / -3.28.
- Q2 FY27 revenue 1,366.27, PAT 3.11 [SCR] = "PAT swing from Rs 20 cr loss to Rs 3 cr profit" `[TR Oct-26]`.
- Price 410.75 `[YH]` = [SCR] 411 (10-Dec-2026). Shares 11.0117 cr `[AR26 SOCE]` → mcap 4,523 = [SCR] 4,527.
- Nifty 500 10-Dec close 24,111.90, P/E 22.52 `[NSEIDX]` (single source).

## 0. Selection (full log in `SHOPERSTOP_selection/`)
- Prereg `SHOPERSTOP_selection/prereg_selection.md`, seed **20270106**, IT and BBOX excluded, sha256 `7e148a6d…79bc`, committed **32d32f4 before the frame was built**.
- Frame: `sec_bhavdata_full_08122026.csv`, DATE1 08-Dec-2026; **812** names in the ₹1,000-20,000 cr band. Sector draw → **Consumer Services** (38 eligible).
- Walk: GOCOLORS skip (d: SUE −1.61, q1), SAMHI skip (d: SUE −0.50, q2), **SHOPERSTOP = subject** (a pass: 17 ARs, 26 transcripts; b pass with to-confirm items, all now resolved — §1; c pass; d SUE +1.18 q4; e not red, soft flag ICR 0.82x).
- Comparability (L53): no merger/scheme. **Ind AS 116 from FY20** breaks the own-history series; pre-FY20 and post-FY20 P&Ls are compared only on the pre-Ind AS bridge (§3).

## 0b. Rule zero: edge before depth
1. *What the market knows:* the "Shoppers Stop 2.0" premiumisation story (premium mix 73%, ATV +9%, First Citizen 14.1m members), beauty distribution growing ~50-60%/yr, debt-free by Mar-2027, store openings raised 9 → 12. The questions on the Oct-2026 call were store expansion, INTUNE fixes, beauty growth and use of cash.
2. *The variable that matters and nobody asked about on the last call:* the **margin after rent**. Every analyst question was about growth; the reported EBITDA (Ind AS, ~15%) leaves rent out. After rent, the group earned **3.2% EBITDA and ~zero PBT** in FY26 (§3). Each 1 pp of like-for-like growth moves pre-Ind AS EBITDA by roughly **₹15-17 cr (~10%)** [EST: ~40% gross margin less variable rent and incentives on ₹47 cr of sales], so operating leverage is real — but it has to show up as cash after rent.
3. *Layer most likely to reveal it:* L2 (pre-Ind AS bridge) and L4 (occupancy cost per sq ft).
Sector sensitivity (`sector_sensitivity.md`, Consumer Services): (1) SSSG vs store additions — LFL 4.7% FY26 with net store count roughly flat (department stores "down by 2" net in FY26 per TR Jan-26); (2) pre-Ind AS EBITDA — done, it is the whole story here; (3) rent ₹/sq ft and staff — §5. Macro fields `india_cpi_yoy`, `rbi_repo_rate`: not read today (snapshot not refreshed; context only, L51).

## 1. S2 checklist (disqualifiers v3; every rule dated 10-Dec-2026)
Full table with evidence: `tools/decision/live/SHOPERSTOP_card.md` §4.1. Summary:
| Rule | Status | Key evidence |
|---|---|---|
| H1a-H1c | pass | Cash 12.68 vs borrowings 235.77; SRBC (EY) audits 4 Indian subsidiaries; KAMs: inventory shrinkage, PPE/ROU impairment |
| H2 auditor | pass | Unmodified. EoM = legacy service tax on renting (Jun-2007 → Mar-2010) ₹20.11 cr consolidated / ₹16.60 cr standalone, in the Supreme Court. **"Change in Auditors" 05-May-2026 = re-appointment of PwC as internal auditor** (board outcome PDF). SRBC is in its second, final 5-year term FY23-FY27 → mandatory rotation at the 2027 AGM (scheduled, watch) |
| H3 rating | pass | **CRISIL A+/Stable, A1+** on ₹450 cr, reaffirmed 05-Jun-2026 (and 12-May-2025, when the rated amount went 350 → 450). GSSBB CRISIL A/Stable, A1 on ₹180 cr |
| H4 pump | pass | Volume-spurt queries Jun/Sep-2026 explained by the tiny float (promoters 66.0% + DIIs 25.8%; ADV ~₹1.6 cr) |
| H5 RPT | pass (watch) | Promoter K Raheja Corp is also a mall developer — rent to group malls not yet read (open item) |
| G1 pledge | clear | 0 rows (NSE API) + promoters' Reg 31(4) no-encumbrance declaration 17-Jun-2026 |
| G4 solvency | fired (soft) | ICR 0.82x Ind AS; ~1.0x pre-Ind AS. Answer in §7 |
| Q other income | fired (soft) | FY26 other income 52.14 = 34.15 lease-remeasurement gain + 15.04 notional deposit interest + ~3 real |
**News table (L50):** news.py returned 0 items (feeds blocked, 503). From NSE filings:
| Item | Primary source | Primary verb | Date | Status |
|---|---|---|---|---|
| CFO Karunakaran M resigned; Pankaj Chaturvedi CFO from 01-Apr-2026 | NSE ann | "resignation … w.e.f. February 17, 2026" | 10-Feb-2026 | confirmed (reason not stated in subject; letter not read) |
| Chairman change: Nirvik Singh chairman from 18-Jul-2025 (Nagesh Basavanhalli ceased 17-Jul-2025) | NSE ann | "appointment … as Chairman" | 29-Apr-2025 | confirmed |
| Promoter-group reclassification to public (Reg 31A) | NSE ann | "receipt of request … application made" | Jan / May / Jul / Oct-2026 | confirmed; entities not named in subjects (open) |
| GSSBB capital: ₹50 cr (FY26) + ₹40 cr approved (FY27), ₹135 cr NOCPS in total by 26-Oct-2026 | NSE ann PDFs | "completed the investment" | Apr-2025 → Oct-2026 | confirmed |
| Pahadi Goodness OCDs (₹4 cr) sold for ₹3 cr | NSE ann PDFs | "transfer of entire holding" | Sep / Nov-2025 | confirmed (₹1 cr loss, immaterial) |
| STOP × Peter England (Aditya Birla Lifestyle); RBL co-branded cards | NSE ann | "press release" | Aug-2026 | confirmed |

## 2. Map (L1)
- **Segments:** department stores (Shoppers Stop 113 stores incl. 12 HomeStop and 13 airport; standalone revenue ₹4,708 cr), **INTUNE** value fashion (84 stores, FY26 revenue ₹282 cr, +46%, loss-making), beauty retail (66 stores; MAC, Estée Lauder, Bobbi Brown, Clinique, Jo Malone franchises; 11 boutiques: Armani, NARS, Shiseido, Prada, Creed), **Global SS Beauty Brands (GSSBB)** distribution (FY26 ~₹380 cr, +73%; Q2 FY27 ₹168 cr, +59%), online (SS.com, +52% Q2 FY27). Area 4.5m sq ft in 73 cities `[AR26]`.
- **Value chain:** brands supply on outright purchase or concession / sale-or-return; Shoppers Stop earns a margin, rents mall space (variable rent with a minimum on most leases), and funds inventory through supplier credit (payables 2,456 vs inventory 2,100 at Mar-2026).
- **Peers with the same unit:** Trent (Westside/Zudio), Lifestyle (Landmark, unlisted), Reliance Centro/Trends (inside RIL), Vishal Mega Mart (value; VMM practice run), V-Mart (value). INTUNE competes with Zudio, Max, V-Mart.
- **Cyclicality:** urban discretionary; Covid FY21 revenue −50%, PAT −267. Festive calendar shifts move quarters (Pujo Sep ↔ Oct).
- **Government/administered inputs (L40):** none core. GST rate changes on apparel; state minimum wages (staff ~9% of revenue); labour-code past-service cost ₹17.5-19 cr booked as exceptional in FY26.

## 3. Financials re-derived (L2) `[AR26; SCR]`
**Pre-Ind AS 116 bridge (the economic P&L), consolidated:**
| ₹ cr | FY25 | FY26 | Source |
|---|---|---|---|
| Revenue from operations | 4,627.64 | 5,043.32 | AR26 |
| Ind AS EBITDA ex other income | 708 | 744.05 | AR26 (−33.97 + 289.46 + 540.70 − 52.14); SCR 708 / 744 |
| Lease cash (principal + interest) | 529.41 | 583.31 | AR26 cash flow |
| **Pre-Ind AS EBITDA** | **178.6 (3.9%)** | **160.7 (3.2%)** | derived |
| Owned-asset D&A (total − ROU dep.) | 145.05 | 142.37 | AR26 note 26 (ROU dep. 349.27 / 398.33) |
| Non-lease finance cost | 16.43 | 22.08 | AR26 (finance 261.20/289.46 − lease interest 244.77/267.38) |
| Cash other income (OI − lease remeasurement − deposit notional) | 7.78 | 2.95 | AR26 (54.12 − 33.73 − 12.61; 52.14 − 34.15 − 15.04) |
| **Pre-Ind AS PBT before exceptional** | **~24.9** | **~−0.8** | derived |
| Reported Ind AS PBT before exceptional | 7.01 | −33.97 | AR26 |
| Exceptional (labour codes) | — | 18.99 | AR26 note 30 |

- **10-year view [SCR, reported]:** sales FY17 3,757 → FY26 5,043 (**1%/yr over 10 years**, 24%/yr over 5 from the Covid base); EPS −4.23, 26.29 (FY18 stake-sale gain), 6.99, −15.29, −24.43, −4.29, 10.58, 7.03, 0.99, −3.28 → **normalised 10-yr EPS ≈ 0** (L38). Pre-Ind AS OPM before FY20: FY17 3.4%, FY18 4.1%, FY19 6.9% (the best year in the decade).
- **Three EPS views (L44):** reported TTM −1.03; pre-Ind AS TTM ~1.5-2 (~230x); normalised FY27E 4.36 (94x) [EST, worksheet notes].
- **Cash (pre-Ind AS):** CFO − capex − lease cash − interest: FY25 **−175.9** (inventory build ₹355 cr), FY26 **+97.65** (working capital release ₹155 cr). Management's "₹873 cr cash from operations, highest in 8 years" is the Ind AS figure before rent.
- **Equity** ₹291 cr (P/B ~15.5x): the Ind AS 116 transition and past losses ate most of it; retained earnings were −743.72 at Mar-2024.
- **Concentration:** none (retail). **Other income:** 94% accounting artefacts (Q flag).

## 4. Unit economics (L3)
| Per sq ft per year (department-store standalone ₹4,708 cr on ~4.5m sq ft, FY26) | ₹ | % of revenue |
|---|---|---|
| Revenue | ~10,460 | 100% |
| Gross margin (consolidated 1 − (purchases + Δinventory)/revenue) | ~4,160 | 39.8% |
| Occupancy (lease cash 583 + variable/short-term rent ~77) | ~1,470 | ~13.1% |
| Staff (457.74) | ~1,020 | 9.1% |
| Other opex ex rent (~730) | ~1,620 | ~14.5% |
[EST; consolidated cost lines spread over the department-store area, so beauty distribution flatters gross margin slightly.]
- **Capex payback two ways (L42):** Route A: FY26 capex ₹114 cr for 25 openings + 3 renovations; at current pre-Ind AS margins (3.2%) a ~₹40-50 cr/yr department store earns ~₹1.5 cr/yr EBITDA → payback >10 years. Route B (management): new stores "premium, doing well", no payback figure given. **Gap is undefined because management gives no store-level payback** — finding: ask on the next call (open item).
- **ROIC:** Ind AS ROCE 7-15% [SCR] is not meaningful; pre-Ind AS EBIT ~18 on capital of ~₹500 cr (equity 291 + debt 223) → ~3% pre-tax. Below CoE. The DCF-value-below-net-debt line does not fire only because bank debt is small; the lease book is the real debt.

## 5. Cost drivers (L4), ranked (FY26 consolidated, % of revenue 5,043.32)
| Line | ₹ cr | % | Physical driver | Sensitivity |
|---|---|---|---|---|
| Merchandise (purchases + Δinventory) | 3,034.72 | 60.2% | Mix (concession vs outright), private brands 15% of apparel, discounting | 100 bps gross margin = ₹50 cr = ~31% of pre-Ind AS EBITDA |
| Occupancy (lease cash + variable/short-term) | ~660 | ~13.1% | 4.5m sq ft × ~₹1,470; fixed rent 131 / variable-with-minimum 486 / variable-only 24 (AR26 note 26 commitments split) | 5% rent escalation on fixed+minimum ≈ ₹30 cr ≈ 19% of EBITDA |
| Staff | 457.74 | 9.1% | Store staff + Personal Shoppers (27% of revenue, growing to 30%); labour codes | 10% wage rise ≈ ₹46 cr ≈ 28% of EBITDA |
| Other expenses ex rent | ~730 | ~14.5% | Power, housekeeping/security, marketing, card fees | — |
**Read:** at a 3% margin, every cost line is bigger than the profit. The margin case needs LFL growth above wage and rent inflation for several years.

## 6. Governance, ownership, related parties (L5) — partly done
- **Ownership (Sep-2026) [SCR]:** promoters 66.01% (K Raheja Corp group: Ravi and Neel Raheja and entities), DIIs 25.82% (up from 22.2% in Mar-2024), FIIs 1.90% (down from 7.4%), public 6.27%. Promoter-group entities applying to move to "public" (Reg 31A, 2026): names to read.
- **Board/KMP:** chairman Nirvik Singh (from Jul-2025), MD & CEO Kavindra Mishra, new CFO Pankaj Chaturvedi (Apr-2026; predecessor left Feb-2026 after ~2 years), CS changed Jan-2025. Independent director Arun Sirdeshmukh re-appointed for a 2nd term (Oct-2026 → 2031).
- **Not done (open):** RPT table (rent and services to K Raheja group malls; this is the main H5 question), AGM vote dissent net of promoter votes (`tools/governance/votes.py`), KMP pay. Time-boxed out of this cloud session.

## 7. Survival: the balance-sheet answer (L39; one red flag = ICR)
- **Bank debt:** ₹235.77 cr incl. overdraft 47.91 at Mar-2026 (company "total debt ex leases ₹154 cr"); term loans ₹125.83 cr with ₹78 cr due in FY27; CRISIL A+/Stable lines ₹450 cr. Management "100% sure" of debt-free by Mar-2027 (TR Jul-26).
- **Funding source:** suppliers (payables 2,456) and landlords (leases 3,081). A demand shock hits through minimum rents (₹617 cr fixed + variable-with-minimum), not through bank covenants.
- **Promoter margin call:** none possible (0% pledge, Reg 31(4) declaration).
- **12-month stress (no refinancing, −30% price):** survivable on bank debt; the risk is a multi-quarter LFL decline with rents fixed (FY21 template). → card survival cap fires mechanically (ICR < 1.5x): starter ≤ 1%, no additions; the card's EV gate gives size 0 anyway.

## 8. Promise credibility: **0.33 strict (3/9 resolved); under-powered, descriptive only (L49, L71)**
Ledger: `SHOPERSTOP_promises/ledger.md`. **Balance-sheet promises 3/3 kept; growth/margin/INTUNE promises 0/6 kept.** Biggest misses: INTUNE breakeven moved FY26 → FY28; INTUNE stores 40-60 guided vs 14 opened; ~10 renovations vs 3; core margin "mid-single digit" vs ~3-4%. Eight promises are open and dated (debt-free Mar-2027 is the cleanest test).

## 9. agy comparison
None: agy stopped by the user on 08-Dec-2026. No blind second opinion for this dive (recorded deviation from L61).

## 10. Valuation, card and forward calls (L8)
Scenarios and my own P(≥3x) ≈ **5%** and P(≥2x) ≈ **15%** were written before the worksheet ran (worksheet comments, `tools/valuation/live/SHOPERSTOP.json`).
| Scenario | Prob | Growth y1 → y10 | NOPAT margin y10 (pre-Ind AS) | ROIIC | Exit P/E | 5-yr multiple |
|---|---|---|---|---|---|---|
| bear | 40% | 7% → 5% | 1.5% (EBITDA ~4.5%) | 8% | 25 | 0.48x |
| base | 45% | 11% → 7% | 3.0% (EBITDA ~6.5%) | 15% | 30 | 1.54x |
| bull | 12% | 14% → 9% | 4.5% (EBITDA ~8.5%) | 25% | 35 | 2.96x |
| blow-up | 3% | — | — | — | — | 0.20x |
- **Worksheet (`SHOPERSTOP_worksheet.md`):** EV/pre-Ind AS EBITDA 21.2x; P/E 94x normalised. Reverse DCF: price needs a 10.5% NOPAT margin on the base growth path (vs 1.0% today; management's best case ~4.5%). Base-case IRR **7.8%** vs CoE 12.5%. Probability-weighted DCF ₹99.5 (−76%). EV of 5-yr multiple **1.25x** raw, 1.47x anchored vs hurdle 1.76x. P(≥2x) 22%, P(≥3x) 8%, P(≤0.5x) 24%. Exit-multiple gap: every exit P/E is ~2.5-3x the DCF-consistent P/E (7.8/10.8/13.8) — even the 1.25x leans on the market keeping a retail multiple.
- **Consensus (L47):** not available (consensus.py ERROR ×2). Our gap vs street cannot be stated.
- **Card (`tools/decision/live/SHOPERSTOP_card.md`): size 0** — blocked by expected value vs hurdle (anchored 1.47x < 1.76x). Survival cap also fires (ICR). Size 0 = "not cheap enough by our inputs" (L43), not "the market is wrong".
- **Paper calls (stage 7):** `thesis:paper-call:SHOPERSTOP:card-2026-12-10-5y-ge3x` (P 8%), `…-5y-le0p5x` (24% raw / 17.8% anchored), `…-5y-blowup` (3% raw / 9.2% anchored). Plus dated, checkable promise calls from the ledger (O1-O4) for the scoreboard.

## 11. What this run taught the method (lesson candidates)
1. **Pre-Ind AS bridge as a mandatory table for any company with lease liabilities > 1x EBITDA.** The Ind AS story (EBITDA 14.8%, CFO ₹838 cr, "highest in 8 years") and the economic story (EBITDA 3.2%, PBT ~0, pre-rent FCF −176 / +98) point in opposite directions. The solvency screen's ICR 0.82x was the only automated signal that caught it. Candidate: add the bridge rows (lease cash, ROU depreciation, lease interest, remeasurement gains) to the worksheet notes template for retailers, QSR, hotels, cinemas and hospitals.
2. **Ind AS "other income" in lessees is mostly accounting** (lease-term remeasurement gains + notional deposit interest = 94% of FY26 other income). A quarterly PBT that turns positive on other income (Q2 FY27: OI 22.88, PBT 4.13) needs the composition before it is called a turnaround.
3. **Split credibility by promise type.** Balance-sheet promises (debt, net debt) 3/3 vs growth/margin promises 0/6: a single 0.33 hides a clean pattern. Candidate for the promise tracker: tag each promise `balance_sheet | growth | margin | new_business`.
4. **Cloud-only dive is feasible.** NSE API (nse_fetch), nsearchives PDFs (curl), screener and Yahoo all answered from the cloud on 10-Dec; Google News did not (503).

## 12. Open items
1. RPT table: rent/services to K Raheja group malls (H5) and AGM dissent net of promoter votes (`votes.py`).
2. Names of the promoter-group entities in the Reg 31A reclassification applications.
3. Q2 FY27 other-income composition (22.88) and Sep-2026 debt split (results PDF not read).
4. CFO resignation letter (Feb-2026): stated reason.
5. Rerun `news.py --tickers SHOPERSTOP` on the Pi (Google News blocked from the cloud) and a manual ICRA/CARE check.
6. Purpose of the ₹105 cr authorised preference capital (Board's report).
7. Store-level payback (ask/find in the investor presentation).
8. FY25 GSSBB revenue exact figure (ledger row 1 is derived from FY26 +73%).

## Sources
- NSE SHOPERSTOP AR FY2025-26 (AR_29443, 25-Jun-2026) and FY2024-25 (AR_26588, 23-Jun-2025).
- NSE earnings-call transcripts (8, Jan-2025 → Oct-2026); NSE announcements API (236 rows) and attachment PDFs listed above.
- https://www.screener.in/company/SHOPERSTOP/consolidated/ (10-Dec-2026); Yahoo v8 chart SHOPERSTOP.NS; NSE ind_close_all_10122026.csv.
