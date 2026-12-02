# Chennai Petroleum Corporation Ltd (NSE: CHENNPETRO; BSE 500110) — LIVE deep dive #11 (method test, protocol v1.5, stages 2→7; first Oil, Gas & Consumable Fuels draw; first refiner; second captive subsidiary; second dive run the L61 way)

**Date:** 2026-12-03 (price date 02-Dec-2026) · **Analyst:** Claude (cloud) · **Status:** live (not practice). Its paper calls are scored.
**Purpose:** test the deep-dive method on a company **drawn at random**. Test material (L9, L21): **no buy/sell verdict**.
Outputs: decision card v1.5 and dated probabilistic calls, scored later against naive base rates.
**Roadmap:** stage 2 (filters) → 3 (signals) → 4 (deep dive) → 5 (valuation) → 6 (decision) → 7 (scoreboard). New in this dive:
(a) the first **margin-cycle** business since AUTOAXLES, valued from a **normalised start** (GRM through the cycle, inventory gains stripped);
(b) a second captive subsidiary (IOC 51.89%) where the parent's take turns out to be a **pricing override**, not a transfer-price markup (§6);
(c) a capex step change held in a 25% JV (Cauvery Basin, §4). It unlocks: a refiner normalisation template, a sharper L64 rule, and
agy's P(3x) as a second scored parallel forecast. Research, not SEBI-registered advice.

Source tags:
- `[AR26 p.N]` Integrated Annual Report FY2025-26 (NSE, filed 01-Aug-2026, 13.0 MB, text layer OK, 433 PDF pages). **Page refs are PDF pages** (agy gives "printed p. X (PDF p. X+1)"; its PDF refs matched ours on every check).
- `[XBRL]` NSE integrated-filing XBRL, consolidated: Q3 FY26 (24-Jan-2026), Q4 FY26 (24-Apr-2026), Q1 FY27 (23-Jul-2026), Q2 FY27 (22-Oct-2026).
- `[Q1PR]`, `[Q2PR]`, `[Q2R]` Q1/Q2 FY27 press releases (23-Jul, 22-Oct-2026) and Q2 FY27 results PDF with notes and cash flow (22-Oct-2026).
- `[TR yy pN]` CPCL's own Q4 earnings-call transcripts (only 4 exist): Apr-2023 (filed 03-May-2023), Apr-2024, May-2025, 24-Apr-2026 (filed 28-Apr-2026). PDF pages.
- `[IOC TR]` Indian Oil's own call transcripts from iocl.com (Q4 FY25 May-2025, Q1/Q2 FY26, Q4 FY26 May-2026; the Q1/Q2 FY27 files 404'd; NSE copies are cover letters only).
- `[NSE]` announcements 01-Apr-2026 → 02-Dec-2026 (46 rows; 12 read in full), AGM scrutiniser report 27-Aug-2026, pledge API.
- `[YH]` Yahoo v8 closes (two-source price check; 1-yr range, volatility, ADV). Consensus (quoteSummary) **failed**: "Too Many Requests" twice.
- `[AGY]` Antigravity blind outputs (`research_notes/Antigravity/queue/second-opinion-chennpetro-2026-12/`, `promises-chennpetro-2026-12/`;
  model **gemini-4-neon-high, effort high** (runtime 0.50), 11.6 + 10.4 min). Never used without our own page check; "agy, unverified" where not checked.
- `[EST]` my estimate, method shown. `[unverified]` = memory/single source, not checked this session.

Money in ₹ crore. Two sources for P&L lines: XBRL vs results PDFs / press releases (Q2 FY27 standalone PBT 3,031.57 and PAT 2,271 both in [Q2R] and [Q2PR];
consolidated H1 PAT 3,278 in [Q2PR] = XBRL 3,278.38). Price: bhavcopy 02-Dec-2026 (DATE1) and Yahoo both **Rs 1,270.90**.

---

## 0. Selection (full log in `CHENNPETRO_selection/`)
Seed 20261208; sector rule picked **Oil, Gas & Consumable Fuels**; 16 eligible names at the 02-Dec-2026 close (DATE1). CHENNPETRO was **walk #3 of 16**
after 2 skips (SINDHUTRAD: SUE uncomputable; DOLPHIN: no transcripts). Mcap Rs 18,925 cr — near the top of the band. No scheme/merger in 2 years →
own history comparable (L53), BUT the cyclicals rule applies (Q2 FY27 SUE +1.44, quintile 5: the draw landed on a cycle peak).

## 0b. Rule zero: edge before depth
**Sector sensitivity (copied from `sector_sensitivity.md`, Oil, Gas & Consumable Fuels row):** drivers = crude; APM gas price; retail fuel pricing and
under-recoveries; windfall tax/SAED; ethanol blending; INR. Must-checks: (1) administered-price calendar (APM, SAED, retail price freezes); (2) inventory
gains inside marketing/refining margins; (3) government as majority owner: dividend/capex directives as an L5 related party. Macro fields
(`research_notes/Macro/snapshot_2026-11.md`): **Brent US$91.8/bbl (24-Nov-2026, FRED)**; **USD/INR 92.49 (25-Nov-2026, FBIL)**; **DXY 104.04 (25-Nov-2026,
computed)**. Mapped in §3b (GRM × INR model), §5 and §5b.

1. **What the market knows.** A 10.5 MMTPA Chennai refinery that runs at 112%, earned record profits in FY26 (PAT 3,062) and H1 FY27 (3,288) on a diesel-crack
   boom, pays 30% out, and has a stalled 9 MMTPA JV. The stock went Rs 783 (09-Jan-2026) → Rs 1,626 (10-Sep-2026) → Rs 1,271 (02-Dec-2026) [YH]: the market is
   already pricing a fade. memdb: Dolly Khanna added CPCL in the Mar-2026 quarter (`person:dolly-khanna`, single-source). **Consensus (L47): none** — Yahoo
   quoteSummary refused twice (crumb "Too Many Requests", 02-Dec-2026 ~21:45 UTC); retry rule met → "no consensus line"; Pi to fetch later (open item).
   Most-asked questions on the calls: GRM/inventory split, windfall tax/export duty, RTP and "profit forgone" to IOC (Apr-2026), CBRPL cost/approval, Russian crude.
2. **The variable that matters:** the through-cycle GRM that reaches CPCL's minorities **after** government levies and OMC pricing overrides — not FY26's $9.28
   or Q2 FY27's $20.41. Each $1/bbl ≈ Rs 760 cr PBT ≈ Rs 38/share EPS.
3. **Layers:** L2 (normalisation, core EPS), L4/L5b (administered calendar), L5 (parent pricing + votes), L3 (CBRPL ROIC). Honest limit: we have no edge
   on crack spreads; any edge is in reading what the cycle and the state leave for minorities.

---

## 1. S2 checklist (disqualifiers v3; filled before L1, every rule dated)
| Rule | Status | Evidence (source, date) |
|---|---|---|
| H1a fake cash | **pass** | Mar-2026 cash 905.04 vs borrowings 1,951.18 `[AR26 p.267, p.328]`; Sep-2026 cash 0.28 + other bank 344.08 vs borrowings 2,193.40 `[Q2R]` |
| H1b implausible economics | **pass** | GRM premium to Singapore 0.4–3.9 $/bbl FY22–26 `[AR26 p.198]`; FY25 GRM 4.22 / PAT 174 shows the downside |
| H1c unverifiable profits | **pass** | 94% of revenue with IOC (listed, AAA), which reports the same flows; C&AG NIL comments 15-Jul-2026 `[AGY, AR26 p.262–263]`; quarterly results audited `[NSE reply 04-May-2026]` |
| H2 auditor | **pass (EoM)** | R.G.N. Price & Co; unmodified standalone + consolidated (24-Apr-2026) with **EoM on Note 44.1 (CBRPL)**; Other Matter: ID shortfall; audit-trail sentence added by corrigendum 23-Jun-2026 `[AGY, AR26 p.253–257; spot-checked EoM]`; AROCHEM (defunct 50% JV) qualified going-concern by its own auditor. New statutory auditor 22-Oct-2026 (C&AG appointment, routine) `[NSE]` |
| H3 rating | **pass** | CRISIL AAA/Stable + A1+ reaffirmed 06-Nov-2026; ICRA A1+ (CP Rs 7,500 cr) 14-Sep-2026 `[NSE]` |
| H4 pump | **pass** | Main board; 6-month ADV median Rs 187 cr `[YH]`; volume-spurt clarification 08-Oct-2026: "market driven" `[NSE]` |
| H5 RPT leakage | **pass (pricing-override watch)** | Flows with IOC at RTP, small explicit fees (§6.1) |
| Exit triggers | **none** | Results on time (22-Oct-2026). NSE Reg-33 clarification 16-Nov-2026 on Q2 results — reply not on NSE yet (the Apr-2026 one was a format query: "balancing figures not given", answered 04-May-2026) |
| G pledge | **clear** | NSE pledge API (SHP 30-Sep-2026): promoters 100,198,100 sh (67.29%), pledged 0 |
| G accounting trouble | **watch** | drafting/consistency errors (§9; MD&A "CFO 3,913" is pre-tax; disposal profit vs cash-flow loss); Rs 100 cr prior-period materiality threshold `[AGY, AR26 p.282]` |
| G dilution | **watch** | no instruments; CBRPL equity call could need a rights issue (May-2025 call, agy p.10–11, not re-checked); NICO pre-emptive rights |
| G solvency | **clear** | solvency_screen FY26: 0 flags, ICR 35.1x; **TTM ICR 46.8x** (EBIT ex OI 7,646.8 / finance 163.5) |
| Q CFO/PAT | **watch** | FY26 2,944.96 / 3,061.85 = 0.96x `[AR26 p.270]`; **H1 FY27 CFO 24.86 vs PAT 3,288** (receivables 235 → 2,008; payables −2,298; tax 629) `[Q2R]` |
| Q other income / one-offs | **flag (L44)** | Other income only 1% of PBT, but ~Rs 1,694 cr [EST] of one-offs sit inside revenue/materials (inventory gains + a prior-period price true-up) = ~22% of TTM PBT (§3) |

**Survival / both-flags (L39) — period stated (L64).** Pledge 0%. ICR **FY26 35.1x and TTM 46.8x**: same answer on both periods; no flag fires.
Balance sheet: Sep-2026 borrowings 2,193 (current 1,856 = working-capital CP/loans at A1+), Mar-2026 net debt 973.71 `[AR26 p.271]`; SIPCOT 0.1% soft loan
Rs 764.37 cr face (carried 324.84 + grant 430.45) `[AR26 p.302, p.331]`. The real balance-sheet question is CBRPL (Rs 2,272 cr committed, §4).

**Stage-3 signals.** PEAD: Q2 FY27 SUE **+1.44 → quintile 5** (event 22-Oct-2026), not in the avoid window — the surprise is a $20 GRM with a $3.82 inventory gain.
Credibility: §8 (under-powered, n = 9).

---

## 2. Map (L1)
- **Unit:** the refinery barrel. One active site, Manali (10.5 MMTPA nameplate, NCI 10.8, three crude units + OHCU/FCCU/DCU) `[AGY, AR26 p.10, p.197]`; the old
  1 MMTPA Cauvery Basin refinery at Nagapattinam stopped 01-Apr-2019 (could not meet BS-VI) `[AR26 Note 44.2 p.334]`.
- **Volume:** 11.71 MMT FY26 (112%), 10.454 FY25; distillate 79.1% (75.7%) `[AR26 p.147]`; Q1 FY27 2.85 MMT (108%) `[Q1PR]`; Q2 FY27 2.590 MMT (98%, crude-unit
  turnaround) `[Q2PR]`; 89% imported crude (10,408 of 11,710 TMT) `[AGY, AR26 p.147]`.
- **Value chain:** crude (55–60% term Middle East, ~25–30% Russian spot `[TR 25 p.5]`, all imports canalised via IOC) → Manali → products sold ~92–94% to IOC
  at RTP, exports via IOC (9.67% of revenue) `[AR26 p.321, p.335, p.428]`; small own retail (300 "SOOPER" outlets authorised, first 22-Mar-2026) `[AGY, AR26 p.150]`.
- **Peers with the same unit:** MRPL (ONGC/HPCL subsidiary), HPCL, BPCL, IOC refining; not re-derived this session (open item).
- **Flags:** **cyclical** (GRM), **captive** (parent buys 94% at a price the parent/PPAC sets), **holdco-ish** non-operating: Indian Additives (50% JV with
  Chevron Oronite, FY26 PAT 139.14, CPCL share 69.57) and CBRPL (25%, pre-construction) `[AGY, AR26 p.393–395]`.

**Government / licence / administered inputs (L40) and state law (L41; 100% of capacity in Tamil Nadu):**
| Input | Counterparty | Status (date) | Obligation / compliance | In AR? |
|---|---|---|---|---|
| Refinery transfer price (RTP) | IOC/OMCs (PPAC crude basket) | Revised basis 01-Mar → 30-Apr-2026 "resulting in lower revenue realisations" `[AR26 Note 44.7 p.335]`; **partly reversed**: retrospective revision w.e.f. 16-Mar-2026, +Rs 385.21 cr booked in Q1 FY27 `[Q1PR; Q2R Note 4]` | long-term offtake agreement "at RTP" `[TR 26 p.8]` | yes (Note 44.7); true-up only in results |
| Windfall SAED on products | GoI (CBIC), fortnightly | Jul-2022 → (FY23 gross Rs 4,000+ cr; FY24 ~Rs 900 cr, $1.5/bbl) `[TR 23 p.5; TR 24 p.12]`; "SAED right now is nil" (Apr-2024) | — | calls only |
| Export duty diesel/ATF | GoI | introduced Mar-2026; diesel Rs 11.50 → **14/L**, ATF 11 → **12.50/L** from 16-Nov-2026 (news, several outlets; CBIC text not retrieved) | exports via IOC ~9.7% of revenue | no (after AR) |
| SIPCOT soft loan (TN Industrial Policy 2014) | Govt of Tamil Nadu (SIPCOT) | Rs 370.40 cr FY25 + 393.97 cr Mar-2026, 0.1%, 12 years `[AR26 p.146]` | Resid Upgradation Project investment (met) | yes |
| CBRPL project approval | MoPNG / DIPAM / Cabinet | DIPAM approved 25:75 structure 25-Sep-2024; "submitted to MoPNG, with project configuration currently under review" `[AR26 p.334]` | — | yes |
| CBR land 619 acres (lease/transfer to CBRPL) | GoTN approvals | "subject to necessary statutory approvals"; 255.74 acres company-wide without executed title deeds `[AR26 p.334; AGY, CARO p.258]` | — | yes |
| Environmental compensation | TNPCB / NGT | Rs 73.68 cr (Feb-2025), NGT stay on Rs 19.12 cr BG (Mar-2025) `[AR26 p.334]`; no 2026 order found (search) | BG furnished | yes |
| Navratna status | DPE | granted 19-Jun-2026 `[NSE]` | DPE norms | (AR dated 26-Jun says "no material changes" — agy) |
| Board appointments | GoI / MoPNG | 1 independent director vs 10 required `[AR26]` | LODR Reg 17 — breached | yes |
| Dividend | DIPAM guidelines (May-2016) | ≥30% of PAT or 4% of net worth `[AR26 p.146]` | FY26 payout 30.15% | yes |
No input expired or withdrawn → `core_asset_threat` not set. "Absent from the AR" rows: export-duty hikes, the Q1 FY27 true-up, AGM dissent (all after the AR).

## 3. Financials re-derived (L2) `[XBRL; press releases]`
| Quarter (consolidated) | Revenue | Other inc. | Finance | D&A | PBT | PAT | EPS | GRM $/bbl (inventory) |
|---|---|---|---|---|---|---|---|---|
| Q3 FY26 | 19,438.39 | 29.01 | 32.65 | 157.28 | 1,317.03 | 1,001.59 | 67.26 | n/d |
| Q4 FY26 | 20,455.29 | 20.85 | 16.42 | 150.07 | 1,890.42 | 1,421.85 | 95.48 | 13.75 (core 10.30 → +3.45) `[TR 26 p.8]` |
| Q1 FY27 | 29,358.75 | 17.70 | 52.14 | 154.92 | 1,365.56 | 1,031.35 | 69.26 | 8.78 (ex the Rs 385.21 cr true-up; inventory n/d) `[Q1PR]` |
| Q2 FY27 | 22,055.45 | 18.89 | 62.31 | 161.02 | 2,996.69 | 2,247.03 | 152.53 | **20.41 (incl. +3.82)** `[Q2R Note 5]` |
| **TTM** | **91,307.88** | 86.45 | 163.52 | 623.29 | **7,569.70** | **5,701.82** | **384.53** | |
FY26 (AR): standalone revenue 78,610.66, PBT 4,121.62, PAT 3,061.85, EPS 205.62; consolidated PAT 3,102.70 (EPS 208.36) `[AR26 p.268; XBRL]`. FY26 EBITDA 4,852
`[AR26 p.65]` (= PBT + finance + D&A, re-derived 4,851.66).

- **L44 core EPS [EST]:** one-offs inside operating lines: Q4 FY26 inventory gain ~Rs 667 cr ($3.45 × ~21.5 M bbl × ~Rs 90), Q2 FY27 ~Rs 642 cr ($3.82 × ~19.0 M bbl
  × ~Rs 88.5), Q1 FY27 prior-period true-up Rs 385.21 cr → ~Rs 1,694 cr pre-tax; Q3 FY26 and Q1 FY27 inventory effects **not disclosed**. Core TTM EPS ~293–298.
- **P/E side by side at Rs 1,270.90:** trailing **3.3x** · core **4.3x** · FY26 6.1x · **normalised (§3b) 10.6x** · 10-yr average EPS 71.9 → **17.7x** · consensus n/a.
- **Minorities / dilution (L53):** NCI nil; no instruments; basic = diluted.
- **Group ROIC (L42):** TTM NOPAT 5,735 (EBIT ex OI × 0.75) on Sep-2026 capital ~15,442 (equity 13,593.05 + net debt 1,849) = **37% (peak)**; FY26 25.7%;
  **through-cycle ~13%** (10-yr average EBIT ~1,854 = avg PBT 1,542 + avg finance 312 `[AR26 p.37]` × 0.75 / average capital ~10,700 `[AR26 p.38]`) ≈ CoE 12.5%.
  **ROIIC:** capital 8,895 (FY17) → 12,751 (FY26) `[AR26 p.38]`; NOPAT not comparable across cycle points → use the through-cycle 13% and the project checks in §4.
- **Leverage path:** borrowings 9,148 (FY21, agy) → 3,100.44 (FY25) → 1,951.18 (FY26) `[AR26 p.328]` → 2,193.40 (Sep-26) `[Q2R]`.

### 3b. Refining-cycle normalisation (v1.4 cyclicals rule)
| FY | CPCL GRM $/bbl | Singapore | Inventory gain/(loss) | Throughput MMT | PAT ₹ cr | Source |
|---|---|---|---|---|---|---|
| FY17–FY21 | n/d this session | | | | 1,030 / 913 / −213 / −2,078 / 238 | `[AR26 p.37]`; GRMs not in AR26 (open item) |
| FY22 | 8.85 | 5.00 | n/d | n/d | 1,342 | `[AR26 p.198, p.37]` |
| FY23 | 11.91 | 10.70 | **(1.00) = (680 cr)** | 11.316 (agy) | 3,534 | `[TR 23 p.8]` |
| FY24 | 8.64 | 6.58 | +0.43 = +300 cr | 11.64 | 2,711 | `[TR 24 p.5]` |
| FY25 | 4.22 | 3.79 | (0.06) = (40 cr) | 10.454 | 174 | `[TR 25 p.6; AR26 p.147]` |
| FY26 | 9.28 | 5.80 | **not disclosed** (Q4 +3.45) | 11.71 | 3,062 | `[AR26 p.146; TR 26 p.8]` |
| H1 FY27 | 14.34 (Q2 20.41 incl. +3.82) | n/d | Q2 +3.82 | 5.438 | 3,288 (standalone) | `[Q2PR; Q2R]` |
- **GRM model [EST]:** PBT ≈ GRM × bbl × INR − cost base. FY26: 9.28 × 85.8 M bbl × Rs 8.76 cr per $M ≈ Rs 6,975 cr − PBT 4,122 → implied cost base **2,853**
  (opex, D&A 610, finance 120, FX loss 340, net of OI); FY25 → 2,559. Forward: ~82 M bbl × Rs 9.25 cr (USD/INR 92.49) − ~Rs 3,000 cr.
- **Through-cycle GRM ~$7** = Singapore FY22–26 average $6.37 (a strong window) with a boom haircut + CPCL's average premium ~$2. Sensitivity: **$1/bbl ≈ Rs 760 cr
  PBT ≈ Rs 38/share**. EPS at $5 / $6 / **$7** / $8.58 (FY22–26 avg) / $9.28 = 44 / 82 / **120** / 180 / 207 (FY26 actual 208 — the model reproduces it).
- **Peak-cycle test:** TTM EPS 384.5 = 3.2x normalised; Q2 FY27 alone annualises to ~Rs 610 EPS. Last down-cycle: FY23 PAT 3,534 → FY25 174 (−95%) while
  the price went Rs ~1,023 (Mar-24) → Rs ~612 (Mar-25) [YH, label alignment unverified] (−40%); FY19–FY20 cumulative PAT −2,291 `[AR26 p.37]`.
- **Bottom-up next two years [EST]:** FY27: H1 3,278 + H2 at core GRM ~$11 less ~$1 inventory loss on falling crude ≈ 1,745 → **PAT ~5,000 (EPS ~337)**.
  FY28 at ~$8.5 → **PAT ~2,600 (EPS ~175)**. No consensus to compare (§0b).

## 4. Unit economics and the capex step change (L3)
- **Per barrel FY26 [EST]:** GRM $9.28 − cost base ~$3.8/bbl (incl. D&A, interest, FX loss) → PBT ~$5.5/bbl. Opex alone ~$1.7/bbl in FY23 `[AGY promise ledger, TR 23 p.4–5; not re-checked]`.
- **CBRPL (Cauvery Basin Refinery & Petrochemicals, 9 MMTPA, Nagapattinam):** incorporated 06-Jan-2023; cost Rs 31,500 cr (±10%) on the Apr-2023 call → **Rs 36,354 cr**,
  debt:equity 2:1, CPCL 25% / IOC 75% (seed investors gone), CPCL equity ~Rs 3,000 cr `[TR 24 p.14]`; DIPAM approval 25-Sep-2024; "submitted to MoPNG, with project
  configuration currently under review" `[AR26 p.334]`; "Reconfiguration of the Project is being undertaken to enhance petrochemical intensity" `[AR26 p.171]`.
  CPCL has **Rs 1,473.19 cr** in a disposal group (land 334.54 on ~663 acres, R&R 127.79, EPCM fees, **finance cost capitalised Rs 61.75 cr in FY26**) + warrants
  Rs 84.75 cr (non-cash, IOC put in cash) + **Rs 2,272.01 cr commitment** `[AR26 p.334]`. Timeline promised: 39 months after approval, "by end of 2027" `[TR 24 p.13]` — missed.
- **Payback two ways (L42) [EST]:** Route A (through-cycle $7 GRM, opex ~$3/bbl → $4 × ~66 M bbl ≈ Rs 2,400 cr EBITDA on Rs 36,354 cr): **~15 years**, post-tax ROIC
  ~2.5% after D&A. Route B (management's world: FY26-like $9.3 + 6% PP intensity → ~$6.3 × 66 M ≈ Rs 3,800 cr): **~9.6 years**, ROIC ~5%. Gap 1.6x (< 2x), but **both
  routes are below the 12.5% CoE** → at CPCL's 25%, ~Rs 3,000 cr of equity at sub-CoE returns ≈ 16% of today's mcap. Valued at zero net in the worksheet.
- **LOBS (Group II/III, 256 TMTPA, Rs 1,620 cr ±10%, 31 months from Mar-2026):** Route A [EST, premium Rs 12–15k/t over fuel/VGO, unverified]: Rs 310–380 cr EBITDA →
  4.3–5.2-yr payback; Route B ("12%, 13% IRR based projects" `[TR 24 p.8]`; "IRR-based project... good IRR" `[TR 26 p.14]`) → ~7–8 years. Gap < 2x.

## 5. Cost drivers (L4), ranked (FY26 standalone, % of revenue 78,610.66) `[AR26 p.268, p.311]`
| Line | ₹ cr | % | Physical driver | Sensitivity [EST] |
|---|---|---|---|---|
| Cost of materials | 56,878.54 | 72% | 11.71 MMT crude, 89% imported; Indian basket $70.70 avg FY26 ($113.49 in Mar-2026) `[AR26 p.195]` | $1/bbl crude differential (e.g. Russian discount $1.5–2) ≈ Rs 760 cr ≈ 15% of FY26 EBITDA |
| Excise duty | 14,970.73 | 19% | pass-through | — |
| Other expenses | 2,001.47 | 2.5% | incl. CST irrecoverable 492.41, FX loss 340.35, freight 165.59 `[AGY, p.311]` | 1% INR move on Rs 3,580 cr unhedged payables ≈ Rs 36 cr; no hedges `[AR26 p.332]` |
| D&A | 609.97 | 0.8% | — | — |
| Employees | 592.42 | 0.8% | +27.5% (profit-linked accruals) `[AGY, p.309]` | — |
The P&L's real driver is the **spread**, not any cost line: GRM moved $4.22 → $9.28 → $20.41 while the cost base moved ~10%. Brent US$91.8 (snapshot) feeds working
capital and inventory gains/losses, not the margin directly; USD/INR 92.49 scales GRM in rupees (+1 rupee ≈ +1.1% of GRM rupees).

### 5b. Administered-price calendar (L45)
| Item | Last value + date | Next decision | Sensitivity | In CPCL filings? |
|---|---|---|---|---|
| RTP basis | product-linked restored? Retro true-up w.e.f. 16-Mar-2026 (+385.21 cr) | none scheduled (OMC/PPAC discretion) | a month of revised basis ≈ several hundred crore [EST] | Note 44.7 + results Note 4 |
| Export duty diesel/ATF | Rs 14 / 12.50 per L, 16-Nov-2026 (news) | fortnightly reviews | on ~9.7% of revenue exported via IOC; Rs 14/L ≈ ~$25/bbl on diesel exports [EST] | **no** |
| Domestic SAED | nil (Apr-2024 call) | any fortnight | FY23 Rs 4,000+ cr gross; FY24 Rs 900 cr ($1.5/bbl) | calls only |
| Retail pump prices (own 300 ROs) | not quantified | — | small today | AR mentions plan |
| Dividend directive | ≥30% PAT (DIPAM) | annual | — | yes |

## 6. Governance, ownership, related parties (L5)
### 6.1 Parent-take table (captive subsidiary; L64 rule: read the parent's calls) `[AR26 Note 34 p.321]`
| Flow with IOC | FY25 | FY26 | Pricing basis |
|---|---|---|---|
| Sale of products/crude/services | 67,303.44 | **73,834.52** (93.92% of revenue) | **RTP** under a long-term agreement `[TR 26 p.8]`; IOC: "all the companies working on an RTP basis... even the marketing group of ours, they procure the goods on RTP basis from our own refinery" `[IOC TR May-2025 p.15]` → **no per-unit markup kept by IOC** (contrast INDIACEM's Rs 200/t) |
| Purchase of RLNG | 2,974.91 | 2,590.39 | not disclosed |
| Purchase of raw material / stock-in-trade | 628.47 / 206.96 | 446.16 / 58.39 | — |
| Canalising commission + vessel hire + terminalling + rent + EDP | 8.05+35.23+3.13+1.50+3.99 = 51.90 | 9.30+23.77+3.72+2.87+3.99 = **43.65** (0.06% of revenue, 0.9% of EBITDA) | explicit fees |
| Preference dividend / redemption | 33.25 | 15.94; Rs 500 cr redeemed 23-Sep-2025 | 6.65% |
| Equity dividend to IOC [EST] | — | 51.89% × 923.25 = **~479** | DIPAM |
| Netting | 5,880.12 | 6,067.43 offset; net payable to IOC 2,462.40 | `[AR26 Note 10B p.297]` |
- **Who keeps the spread:** CPCL does, at the industry trade-parity price — until the owner/regulator overrides it. The demonstrated channel is **Note 44.7**: the
  RTP basis was moved to the revised crude basket for Mar–Apr 2026 (lower realisations), then partly restored retrospectively from 16-Mar (+385.21 cr in Q1 FY27).
  The CFO on 24-Apr-2026: "I will not assign anything as profit forgone because I'm selling at market price... at max a fortnight or maybe less than that, which will
  not impact the results... very significantly" `[TR 26 p.18]`. With the 16-Mar true-up, "a fortnight" (1–15 March) is roughly consistent — see §9.
- **IOC's own calls** say almost nothing about CPCL: capacity "If you add CPCL, that will be another 10" `[IOC TR May-2026 p.12]`; "only Indian Oil as a standalone,
  not including CPCL" `[IOC TR Q2 FY26 p.10]`. No CPCL-specific promise on IOC's calls → none counted (L64).
- **Minority treatment base rate:** memdb has no record of IOC group mergers with listed subsidiaries (searched). IOC absorbed Bongaigaon Refinery & Petrochemicals in
  2009 [unverified, memory] — open item.

### 6.2 Vote results — dissent net of promoter votes (L42) `[AGM scrutiniser report, 26/27-Aug-2026]`
Promoter shares held = voted = 100,198,100 on every item (IOC + NICO; "not interested" on all). Votes polled 121,136,806 → non-promoter polled 20,938,706.
| Resolution | Headline against | Net of promoter | Institutions against |
|---|---|---|---|
| FY26 accounts | 0.17% | 206,696 / 20,844,507 = **1.0%** | 0.9987% |
| Final dividend Rs 54 | 0.12% | 0.7% | 0.70% |
| Inderjeet (re-appointment, retires by rotation) | 15.81% | 19,157,369 / 20,938,706 = **91.5%** | 92.37% |
| Rohit Kumar Agrawala (Director Finance) | 15.25% | 18,471,350 → **88.2%** | 89.06% |
| S.G. Venkatesh (Director Technical, appointment) | 14.19% | 17,184,731 → **82.1%** | 82.86% |
| V.C. Asokan (IOC nominee) | 13.22% | 16,012,689 → **76.5%** | — |
| Cost auditor pay | 0.12% | 0.7% | — |
Institutions (25.4 m shares, 81.6% of them voted) rejected every government/IOC director by 76–92% — the market's verdict on the 1-of-10 independent-director board.
New to this dive (not in agy's documents; L61 pattern).

### 6.3 Board, pay, fines
1 independent director vs 10 required, no woman ID; audit committee and NRC below 2/3 independent from 29-Mar-2026 `[AR26 p.204, p.254]`. **Fines FY26:** per
exchange 4.55 + 4.60 + 4.60 + 4.50 lakh (Reg 17(1)) + 0.06 (Reg 18(1)(b)) + 0.86 + 0.06 (Reg 19(1)(c)) = 19.23 lakh × 2 = **Rs 38.46 lakh + GST** `[AR26 p.204, re-summed]`;
"the appointment and the terms of appointment for Independent Directors vests with the Government of India... requested for waiver". KMP pay Rs 3.35 cr (FY25 4.12)
under DPE rules; directors hold ~no shares (one holds 200) `[AGY, AR26 p.323, p.125]`. No ESOPs.

### 6.4 Legal tails (sum vs net worth) `[AR26 Note 33B p.320, Note 44.4 p.334–335]`
| Item | ₹ cr | Status |
|---|---|---|
| Central excise/customs/service tax | 616.75 (incl. 253.16 interest) | CESTAT (FY13–FY17) |
| VAT/sales tax | 10.27 | — |
| Project court/arbitration | 33.60 | — |
| Other incl. TNPCB Ennore | 74.75 | TNPCB Rs 73.68 cr (Feb-2025), NGT interim stay on a Rs 19.12 cr BG (Mar-2025); separate NGT suo motu Rs 6.24 cr provided |
| **Total contingent** | **735.37** (+2.1%) | = 6.8% of net worth 10,800, 3.9% of mcap |
| Provisions already booked | 519.83 | sales tax/GST 487.34 |
| Unquantified | land compensation "not quantifiable" | 255.74 acres without executed deeds (agy) |
Ennore search: dtnext/Lokmat reports of the demand and the Mar-2025 NGT stay; **no 2026 order found**.

### 6.5 News (run 02-Dec-2026, `tools/news/news.py --tickers CHENNPETRO --since 30d`; CHENNPETRO added to watchlist.csv) and L50 verification
16 items, 0 auto-flagged material; key-asset searches run by hand (CBRPL approval, Ennore/NGT, export duty). NCLT: none in NSE filings. ICRA/CRISIL: §1; CARE: none found.
| Item | Primary source | Primary verb | Date | Status |
|---|---|---|---|---|
| "CPCL's half-year profit surges nearly fivefold to Rs 3,288 crore" | [Q2PR] | "reported a Profit After Tax of ₹3288 crore" (standalone H1) | 22-Oct-2026 (item 24-Nov) | confirmed (stale by a month) |
| "Chennai Petroleum RTA KFin shifts office from Dec 1" | NSE Reg-30 25-Nov-2026 | "shifting of its Corporate Office" (the RTA's) | 01-Dec-2026 | confirmed, immaterial |
| "Centre hikes windfall tax on diesel and ATF exports" (several outlets) | CBIC notification not retrieved | "raised" | 16-Nov-2026 | partly confirmed (≥2 reputable outlets) |
| "Chennai Petro, ONGC, Oil India fall up to 3% amid declining crude" | price data | — | 12-Nov-2026 | context only |
| "CPCL among top 5 smallcaps with highest MF selling in October" | not checked against MF disclosures | — | 20-Nov-2026 | unconfirmed |
| "Chennai Petroleum falls as margin concerns build" | commentary | — | 05-Nov-2026 | context only |
| "CBRPL: CPCL seeks government nod for Rs 36,400 cr refinery" | AR26 Note 44.1 ("submitted to MoPNG") | "submitted" | Jun-2025 report | confirmed (still pending at AR date) |
| 8 others (stock-price pages, recruitment ads, "forecast" pages) | — | — | Nov-2026 | noise |

## 7. Override table (L7)
| Number that misleads | Direction | Why | What changes my mind |
|---|---|---|---|
| P/E 3.3x TTM, EV/EBITDA 2.4x | looks cheap | Q2 FY27 GRM $20.41 incl. $3.82 inventory; normalised 10.6x, 10-yr avg 17.7x | core GRM ≥ $9 for four quarters after Mar-2027 |
| FY26 "record" PAT, ROE 32.7% | looks good | ~$3.45 Q4 inventory gain; full-year split not disclosed | — |
| Q1 FY27 revenue Rs 29,359 cr / PAT | looks good | contains Rs 385.21 cr prior-period true-up | — |
| H1 FY27 PAT 3,288 | looks good | CFO Rs 25 cr: receivables +1,773, payables −2,298 | FY27 CFO ≥ 70% of PAT |
| Net debt 974 (Mar-26) | looks safe | Rs 2,272 cr CBRPL commitment off balance sheet; Sep-26 borrowings 2,193 | — |
| Finance cost Rs 120 cr | looks low | Rs 61.75 cr capitalised into a project awaiting approval and being reconfigured (Ind AS 23 suspension test — agy point) | approval or write-down |
| "No material RPTs" (CG report) | looks clean | 94% of revenue with IOC (agy found) | — |
| **External facts absent from the AR (L40)** | — | RTP true-up; export-duty hikes; 76–92% institutional votes against government directors; Navratna not in "material changes" | — |
**Open soft flags: 7** (card §4.3); variant view written.

## 8. Promise credibility (from agy's ledger, sample-checked)
Agy extracted **57 promises** from the 4 calls (15/18/12/12); all are CPCL's own (no parent transcripts). Quotes checked against the PDFs: "11 MMT... for the next few
years, this is not difficult. But yes, 0.5 here and there" `[TR 23 p.10]`; "the revised project cost is INR36,354 crores... Debt is 2:1" `[TR 24 p.14]`; "the budget is
around INR600 to INR650 crores" `[TR 24 p.10]`; "normal maintenance CAPEX for the next two years would be around Rs. 250 to Rs. 300 crores" `[TR 25 p.8]`; "another INR500
crores is our normal capex" `[TR 26 p.7]`; plus "by end of 2027... Yes" `[TR 24 p.13]` → **6/6 verbatim**, page refs match.
**Resolved CPCL promises (n = 9):** met 3 — throughput 11 ± 0.5 MMT FY24–26 (11.64 / 10.454 / 11.71; FY25 within tolerance by 0.05), FY26 throughput > FY25 (11.71), FY25 fuel
& loss < 8.81% (8.51%); missed 6 — FY25 capex 600–650 (680.82), FY25 "no increase in debt" from 2,762 (3,100.44 at Mar-25; fell to 1,951 by Mar-26), FY26 capex ~300 ex LOBS
(866.17), FY25 distillate > 76.2% (75.7%), CBRPL "end of 2027" (approval still pending), CBRPL CPCL equity 2,570 → 3,000 (cost +15%) `[AR26 p.147, p.328]`.
**Score 3/9 = 0.33 — under-powered (n = 9 < 10, L49).** Pattern: operating KPIs met, capex/debt/project numbers and dates missed (L18/L26 holds). Open promises → calls:
LOBS commissioning (31 months from Mar-2026 → ~Oct-2028, outside a short window), FY27 "significant" retail commissioning (not numeric), EIL debottlenecking study in FY27.

## 9. What the blind reader found vs what we found (L61 scoring)
**Accuracy:** I checked **25 agy numbers** against the PDFs — PAT 3,061.85; 10-yr PAT series; GRM 9.28/4.22 and Singapore 5.80; distillate 79.1/75.7; capex 866.17/680.82;
borrowings 1,951.18/3,100.44; net debt 973.71; IOC sales 73,834.52 and 93.92%; RLNG 2,590.39; canalising 9.30; CBRPL 1,473.19 / 2,272.01 / 61.75 / 84.75; TNPCB 73.68 / 19.12;
FX loss 340.35; MD&A CFO 3,913 vs 2,944.96; disposal 20.97 vs 15.19; NICO dividends 173.87; fines 38.46 lakh (re-summed); inventory FY23–25 and Q4 FY26 core 10.30; windfall
4,000+/900 → **25/25 exact**, page refs right. Quotes 6/6 verbatim.
| Agy point | In our dive? | Verdict | Primary page |
|---|---|---|---|
| Earnings dictated by cracks; 10-yr PAT −2,078 → 3,534; FY26 on $21 diesel cracks | yes (§3b) | **agreed** | AR26 p.37, p.198 |
| Q4 FY26 inventory gain $3.45; full-year FY26 split not disclosed | yes (§3) | **agreed; agy found the non-disclosure** | TR 26 p.8 |
| Note 44.7 RTP override = asymmetric parent/state capture | yes (§6.1) | **agreed** — the key L64 point | AR26 p.335 |
| "Major contradiction / evasive": CFO "a fortnight" vs Note 44.7 "01-Mar to 30-Apr" | yes | **disputed in part**: the Q1 FY27 retrospective revision w.e.f. **16-Mar** (+385.21 cr) makes "at max a fortnight" roughly true for the net hit; agy could not see post-AR results | Q1PR; Q2R Note 4 |
| Finance cost still capitalised (61.75) on a stalled, reconfiguring JV (Ind AS 23) | yes (§7) | **agy found, we would have missed** | AR26 p.286, p.334 |
| CBRPL cost/timeline drift 31,500 → 36,354, "end-2027", now reconfiguration; unmentioned on Apr-2026 call | yes (§4) | agreed; "CCEA pending" is agy's word — AR says "submitted to MoPNG... configuration under review" | AR26 p.171, p.334; TR 24 p.13–14 |
| MD&A CFO 3,913 overstated vs audited 2,944.96 | yes | **agy found** | AR26 p.197, p.270 |
| Disposal profit 20.97 vs cash-flow loss 15.19 unreconciled | yes | **agy found** | p.308, p.270 |
| "No material RPTs" + AOC-2 annexure is a Note 34 copy | yes | **agy found** (AOC-2 point not re-checked) | AR26 p.132, p.171 |
| Zero commodity hedges, zero FX forwards, FX loss 340 | yes (§5) | **agy found** | p.144, p.311, p.332 |
| 1 ID vs 10; fines 38.46 lakh; skills matrix ticks everything | yes (§6.3) | agreed (matrix not checked) | p.204 |
| SIPCOT soft loan inside grants (430.45) | yes | agy found | p.302, p.331 |
| NICO dividends trapped (173.87) | noted | agy found | p.304 |
| Spreadsheet-based core accounting (C&AG) | noted | agy found (not re-checked) | p.262 |
| Valuation 6.2x FY26 PAT, 17.7x 10-yr avg | yes | agreed on 10-yr; **basis differs**: we use TTM 3.3x and normalised 10.6x | — |
| **New to us, absent from agy (filing/news-only, L61 pattern):** Q1/Q2 FY27 results (GRM 20.41, $3.82 inventory, H1 PAT 3,288, CFO 25, true-up 385), AGM dissent 76–92% net, export-duty hikes, IOC's RTP statement on its own call, price round-trip 783 → 1,626 → 1,271, GRM-model sensitivity, project ROIC on CBRPL | — | — | — |
**Count:** agy found **~9 material points** we would have missed or under-weighted (capitalised finance cost, CFO overstatement, disposal mismatch, RPT "not material", no hedging,
SIPCOT grant, NICO trap, FY26 inventory non-disclosure, CBRPL drift on calls); it missed ~8 post-AR/market facts; **1 disputed** (the "contradiction" verb, resolved by a
later filing); **0 factual errors**.
**P(triple in 5 years):** agy **7%** · our card (mechanical) **2.6%** · our judgement **5%** · class base rate **21.3%**. Same direction (far below base). Tripling needs mcap
~Rs 56,800 cr ≈ today's TTM PAT (~5,700) **sustained into FY31 and** valued at ~10x, or a P/B of ~2.8–3x on a single-site PSU refiner (agy's path B) — the cycle would have
to stay at Q2 FY27-like spreads for five years without a levy. Bottom-up check [EST]: FY31 EPS ~140 × 9 + 5-yr dividends ~Rs 262/share + retained excess ~Rs 120 ≈ Rs 1,640 →
**~1.3x** (base); the card's EV 0.97x does not credit the near-term excess cash in the 5-yr multiple (worksheet limitation, §11).

## 10. Valuation, card and forward calls (L8)
**Worksheet** (`tools/valuation/live/CHENNPETRO_worksheet.md`, v1.3; normalised start; run 2 adopted — run 1 scaled EPS from TTM 384.5 against a normalised margin, an input
inconsistency logged before any card was run): base IRR **10.4%** vs CoE 12.5%; scenario 5-yr multiples bear **0.63x** / base **1.11x** / bull **1.62x**; EV **0.96x**;
P(≥3x) 3%, P(≤0.5x) 21%, P(blow-up) 8%. Exit-bet table: at the DCF-consistent P/Es EV 1.10x; at the own median P/E (5.3 on reported EPS) 0.64x.
Temperature: trailing 3.3x COLD, core 4.3x COOL, normalised 10.6x HOT vs own median — the binding read is the normalised one (L44/L45).
**Consensus vs ours (L47):** not available (Yahoo 429 ×2) — our FY27 ~5,000 / FY28 ~2,600 PAT stand alone as calls B and C.
**Card** (`tools/decision/live/CHENNPETRO_card.md`, **card v1.5**): **size 0** — EV **0.97x anchored (raw 0.96x)** vs hurdle 1.76x. Gates: S2 7/7 pass; PEAD Q5 clear;
survival clear (FY26 35.1x / TTM 46.8x); 7 open soft flags; credibility 0.33 under-powered. P(≥3x) **2.6%** vs 21.3%; P(≤0.5x) 21.1% vs 11.3% (anchored 16.2% — the
"anchoring lowered documented tails" warning fired: the raw tail rests on cycle reversion from a peak entry, i.e. company-specific → the raw tail is the honest number);
P(blow-up) 8% vs 15.4% (anchored 11.7%). **11 of 11 live cards are size 0** — but this is the first that is cheap on trailing earnings; it fails because the
*normalised* base IRR (10.4%) is below CoE (L43: "not cheap enough by our inputs").

**Forward calls (live; tags paper-call, deepdive-generated, live, india, sector-refining; specs appended to `tools/scoreboard/specs.json`)**
| id (thesis:paper-call:CHENNPETRO:…) | Claim | P | Base | Base reasoning | Resolver |
|---|---|---|---|---|---|
| q3fy27-net-profit-1000cr-plus | Q3 FY27 consolidated PAT ≥ ₹1,000 cr | 0.55 | 0.83 | last 4 quarters 1,001.6 / 1,421.9 / 1,031.4 / 2,247.0 → 4/4 → Laplace 5/6 | india_fin structured |
| fy27-net-profit-5000cr-plus | FY27 consolidated PAT ≥ ₹5,000 cr (H2 ≥ 1,722) | 0.50 | 0.50 | coin flip around our bottom-up ~5,000 | india_fin structured |
| fy28-net-profit-3000cr-plus | FY28 consolidated PAT ≥ ₹3,000 cr | 0.30 | 0.50 | coin flip (FY26 3,103; TTM 5,702; our normalised ~1,790) | india_fin structured |
| cbrpl-final-approval-by-sep27 | Final government/board investment approval of CBRPL disclosed by 30-Sep-2027 | 0.20 | 0.25 | [EST] pending ~2.2 yrs since DIPAM; ~25%/yr hazard | doc_scan assisted |
| beats-nifty500-to-sep27 | CHENNPETRO total return beats Nifty 500 from 02-Dec-2026 to 30-Sep-2027 | 0.40 | 0.50 | coin flip | price_relative structured |
| card 5y-ge3x / le0p5x / blowup | from the card | 0.026 / 0.211 / 0.08 | 0.213 / 0.113 / 0.154 | class base rates | human |
Reasoning: Q3 FY27 PAT 1,000 needs a reported GRM ~$10.6 on ~2.9 MMT; diesel cracks were still high in Oct–Nov (the government raised the export levy twice), but crude fell
(inventory loss) — slightly better than a coin flip, well below the naive 5/6 that a peak-quarter run gives. FY28 ≥ 3,000 needs ~$11 GRM all year without levies.
Parallel forecaster: `thesis:forecast:ANTIGRAVITY:CHENNPETRO:p3x-5y-2026-12` (agy 7%, ours 5% judgement / 2.6% card, base 21.3%).

## 11. What this run taught the method (lesson candidates)
1. **Captive subsidiaries: the parent's take can be a pricing override, not a markup (refines L64).** IOC keeps no per-unit spread (RTP is what its own refineries get;
   fees 0.06% of revenue), but the owner/regulator moved the price basis for two months (Note 44.7) and partly gave it back later (Q1 FY27 true-up). Rule candidate: for
   PSU/OMC-captive refiners, read the RTP/pricing note in the AR AND the next two results notes for retrospective revisions; score "upside clipped, downside kept" as a tail input.
2. **Worksheet trap: a normalised start must change base.eps too.** Giving `nopat_margin` alone left the EPS path scaled from TTM EPS (run 1: base 3.30x instead of 1.11x).
   Add a validation: warn when `nopat_margin` × revenue differs from base EBIT × (1 − t) by > 25% and base.eps is not the normalised EPS.
3. **The 5-yr multiple ignores near-term excess cash** (only EPS × exit + distributions): for a peak cyclical, the windfall reaches holders only through the payout input.
   Third dive in a row (VIYASH, INDIACEM, CHENNPETRO) where a per-year EPS/cash path is needed → build `eps_path`/`excess_cash` input before the next cyclical.
4. **Agy's "contradictions" need a post-AR filing check before we call management evasive.** Its RTP contradiction was half-resolved by a later results note it could not see.
   Add to the L61 prompt: "flag, don't judge, contradictions that a later filing could resolve".
5. **PSU governance shows up in vote results, not in the board.** Institutions voted 76–92% (net of promoter) against every government/IOC director — a cheap, scoreable
   signal of independent-director shortfalls. Candidate detector: net-of-promoter dissent > 50% on any director.
6. **Consensus tool has a single point of failure** (Yahoo crumb 429). Add a Pi fallback (Indian IP) or a second source before the next dive.
7. **11/11 cards size 0**, the first that is "cheap" on trailing (3.3x): consistent with L38/L45 — random draws from a cheap-looking subject still fail on normalised inputs.

## 12. Open items
- Consensus forward P/E + analyst count (Pi retry); peer multiples (MRPL, HPCL, BPCL) on normalised EPS.
- CPCL GRMs FY17–FY21 and FY22 inventory split (older ARs) to replace the Singapore-anchored $7.
- NSE clarification sought 16-Nov-2026 on Q2 FY27 results: CPCL's reply when filed.
- Export-duty notifications (CBIC) and whether CPCL's exports bear them (IOC exports in INR).
- CBRPL reconfigured cost and CPCL equity cap; Ind AS 23 suspension view of the auditor.
- IOC's past treatment of listed subsidiaries' minorities (Bongaigaon 2009 swap) — memdb has nothing.
- H1 FY27 receivable build (Rs 1,773 cr): is IOC paying slower?

## Sources
- AR FY26: https://nsearchives.nseindia.in/annual_reports/AR_30134_CHENNPETRO_2025_2026_A_13664814_01082026204820.pdf
- XBRL consolidated: Q2 FY27 https://nsearchives.nseindia.in/corporate/xbrl/INTEGRATED_FILING_INDAS_1744025_22102026051651_WEB.xml ; Q1 FY27 …1699998_23072026040508…; Q4 FY26 …1658664_24042026065210…; Q3 FY26 …1609984_24012026082703…
- Results/press: CHENNPETRO_22102026133810_Q2_Results.pdf ; CHENNPETRO_22102026174355_Reg30_-_Press_Release.pdf ; CHENNPETRO_23072026211911_Reg30_-_Q1_Results.pdf ; CHENNPETRO_04052026162355_NSEREPLY.pdf ; CHENNPETRO_19062026204214_Reg30.pdf (Navratna) ; CHENNPETRO_08102026145232_Reg30.pdf (volume spurt) ; CHENNPETRO_27082026195137_Reg_44.pdf (AGM votes) (all under https://nsearchives.nseindia.in/corporate/)
- Transcripts: CHENNPETRO_03052023171149_Concall_Transcript.pdf ; CHENNPETRO_03052024201705_Transcript.pdf ; CHENNPETRO_07052025181048_Reg30_-_Transcript.pdf ; CHENNPETRO_28042026221807_Reg30.pdf
- IOC calls: https://www.iocl.com/uploads/concalltranscriptQ42025.pdf ; …/ConcallTranscriptQ1FY25-26.pdf ; …/Concall_Transcript_FY25_26_Q2.pdf ; …/IOcltranscriptQ4FY26_AntiquMa192026.pdf
- Bhavcopy: https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_02122026.csv · Yahoo v8 CHENNPETRO.NS, ^CRSLDX (02-Dec-2026)
- News checks: https://www.dtnext.in/news/tamilnadu/ennore-oil-spill-temporary-relief-to-cpcl-as-ngt-issues-stay-against-notice-seeking-rs-73-crore-compensation-826852 ; https://www.taxscan.in/excise-customs/centre-hikes-windfall-tax-on-diesel-exports-atf-petrol-export-duty-remains-nil ; https://www.outlookbusiness.com/corporate/cpcl-seeks-govt-nod-for-cauvery-basin-refinery-project-in-tn
- Antigravity: `research_notes/Antigravity/queue/second-opinion-chennpetro-2026-12/`, `research_notes/Antigravity/queue/promises-chennpetro-2026-12/`
