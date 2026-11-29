# The India Cements Ltd (NSE: INDIACEM; BSE 530005) — LIVE deep dive #10 (method test, protocol v1.5, stages 2→7; first Construction Materials draw; first captive subsidiary of a listed parent; first dive run the L61 way)

**Date:** 2026-11-29 · **Analyst:** Claude (cloud) · **Status:** live (not practice). Its paper calls are scored.
**Purpose:** test the deep-dive method on a company **drawn at random**. Test material (L9, L21): **no buy/sell verdict**.
Outputs: decision card v1.5 and dated probabilistic calls, scored later against naive base rates.
**Roadmap:** stage 2 (filters) → 3 (signals) → 4 (deep dive) → 5 (valuation) → 6 (decision) → 7 (scoreboard). New in this dive:
(a) **L61 order**: Antigravity read the AR and transcripts blind *before* this write-up; its points are used only after we checked them
against the primary PDFs ourselves (§9); (b) the first **captive tolling subsidiary**: the listed company sells ~100% of its output to/through
its 75% parent. It unlocks: a parent-take method for captive subsidiaries (§6), a TTM-vs-FY rule question for the survival flag (§1), and
agy's P(3x) as a scored parallel forecaster. Research, not SEBI-registered advice.

Source tags:
- `[AR26]` annual report FY2025-26 (NSE, filed 17-Jul-2026, 2.3 MB, text layer OK, 254 PDF pages). Page refs are **PDF pages** (agy's PDF refs matched ours on every check).
- `[XBRL]` NSE integrated-filing XBRL, consolidated: Q3 FY26 (23-Jan-2026), Q4 FY26 (25-Apr-2026), Q1 FY27 (18-Jul-2026), Q2 FY27 (17-Oct-2026). The Q2 FY27 results PDF is image-only; XBRL used.
- `[DECK]` ICL Q2 FY27 investor presentation (17-Oct-2026).
- `[TR mm-yy pN]` UltraTech Cement earnings-call transcripts **filed by ICL** (ICL holds no call of its own): Jul-2025, Oct-2025, Jan-2026, Apr/May-2026, Jul-2026, Oct-2026.
- `[NSE]` announcements 27-Nov-2024 → 28-Nov-2026 (40 since Jul-2026 re-read in full), postal-ballot/AGM scrutiniser reports, SHP XBRL.
- `[SCR]` screener.in consolidated, fetched 29-Nov-2026 · `[YH]` Yahoo v8 closes and quoteSummary consensus, 29-Nov-2026.
- `[AGY]` Antigravity blind outputs (`research_notes/Antigravity/queue/second-opinion-indiacem-2026-11/`, `promises-indiacem-2026-11/`;
  model **gemini-4-neon-high, effort high** (runtime reasoning 0.50), 11.2 + 8.7 min). Never used without our own page check.
- `[EST]` my estimate, method shown. `[unverified]` = memory/single source, not checked this session.

Money in ₹ crore. "Two sources" for P&L lines = XBRL and screener agree (checked for all four TTM quarters: sales 1,114 / 1,229 / 1,019 / 1,142;
operating profit 79 / 153 / 156 / 144; EPS −0.09 / 1.92 / 0.87 / 1.25). Prices: bhavcopy and Yahoo both Rs 312.85 on 27-Nov-2026.

---

## 0. Selection (full log in `INDIACEM_selection/`)
Seed 20261207; sector rule picked **Construction Materials**; 13 eligible names in the ₹1,000–20,000 cr band at the 27-Nov-2026 close (DATE1).
INDIACEM was **walk #13 of 13** after 12 skips (8 PEAD avoid window, 1 mid-term auditor resignation NUVOCO, 3 without earnings-call
transcripts). Governance ruling (cloud lead, before any analysis): the 2015 PMLA attachment is **not** a hard disqualifier (11 years old,
pre-UltraTech, no fraud finding on the accounts, EoM only) → soft flag covered in §6.4. Comparability: control changed 25-Dec-2024 and since
FY26 all sales route via UltraTech, so own pre-FY26 history = **context only** (L53 spirit; no >50% scheme). Scoreability: dated calls
must resolve before any plausible merger into UltraTech (§10).

Frame note: the frame was exhausted at the last name. If the governance ruling had gone the other way there was no subject (no exhaustion
rule in the prereg) — a prereg gap worth fixing (lesson candidate 6).

## 0b. Rule zero: edge before depth
**Sector sensitivity (copied from `sector_sensitivity.md`, Construction Materials row):** drivers = housing/infra demand, regional supply
additions, fuel prices, monsoon seasonality, consolidation, elections; diesel freight; limestone lease expiry. Must-checks: (1) price hikes
announced vs realised; (2) fuel-cost lag through inventory; (3) regional capacity additions and EV/t paid in M&A. Macro fields
(`research_notes/Macro/snapshot_2026-11.md`): **Brent US$91.8/bbl (24-Nov-2026, FRED)**; **USD/INR 92.49 (25-Nov-2026, FBIL)**. Each is
mapped in §5 (L4).

1. **What the market knows.** A 14.75 MTPA South India cement maker being turned around by UltraTech: brand migration done, interest cost
   −63%, EBITDA/t rising, Rs ~2,000 cr capex to Rs 1,000/t "all-inclusive" by Q4 FY28, and an eventual merger. **Consensus (L47;
   `research_notes/Consensus/snapshot_2026-11-29_INDIACEM.json`, Yahoo, first try, no retry needed):** FY27 EPS 8.4 (1 analyst), FY28 EPS
   **14.7 (2 analysts)** → forward P/E **21.3x**; trailing 78.4x on EPS 3.99 (reported basis; Yahoo does not say adjusted). The most-asked
   ICL questions on UltraTech's calls: merger timing (Jan, Apr, Jul-2026), the Rs 1,000/t target and whether it includes UltraTech's share
   (Apr-2026), the TN limestone levy (Oct-2026), revenue optics after ex-factory billing (Jul-2026).
2. **The variable that matters:** how much of the end-state margin and of the merger value reaches the 25% minority — i.e. the transfer
   price (UltraTech keeps ~Rs 200/t) and the swap ratio — and *when* the capex benefit lands (FY28 vs later).
3. **Layers:** L5 (parent-take table), L2 (core EPS, ROIC), L4 (fuel, freight, limestone levy), L6 (filings after the AR).
   Honest limit: we have no information edge on UltraTech's merger timing or on court outcomes. Coverage is thin (2 analysts) but the
   controlling parent's own calls are heavily covered — little room for a depth edge on the operating story.

---

## 1. S2 checklist (disqualifiers v3; filled before L1, every rule dated)
| Rule | Status | Evidence (source, date) |
|---|---|---|
| H1a fake cash | **pass** | Cash is small and used: Sep-2026 cash 8.21 + other bank 47.27 vs borrowings 1,623.62 `[XBRL]`; Mar-2026 net debt 1,268.23 `[AR26 p.161]`. Cost of debt ~6.6% (capitalisation rate cut 9.00% → 6.59%, `[AR26 Note 32 p.147]`). |
| H1b implausible economics | **pass** | EBITDA Rs 380–603/t vs UltraTech Rs 974/t (Q2 FY27, `theme:sector-cement`). Below peers, as expected. |
| H1c unverifiable profits | **pass** | Counterparty = UltraTech (listed, AAA), which reports the same flows; KAM #4 on RPTs vs an independent ALP report `[AR26 p.102]`. |
| H2 auditor | **pass (EoM)** | Joint auditors Brahmayya & Co + S. Viswanathan LLP; unmodified standalone and consolidated opinions (25-Apr-2026) with EoM on PMLA (Note 37.4) and CCI (Note 37.2d). Consolidated: audit-trail exception at subsidiary ICML; CARO (xxi) adverse items at ICML (material uncertainty) — `[AGY]`, page-checked p.179. No resignation. |
| H3 rating | **pass** | CARE AAA/Stable, A1+ (bank lines and CP) reaffirmed `[AR26 p.27]`. |
| H4 pump | **pass** | Main board; 6-month ADV median Rs 5.8 cr, mean Rs 36 cr `[YH]`; public float 25%. |
| H5 RPT leakage | **pass (parent-take watch)** | Legacy promoter flows (CSK, Sri Saradha Logistics, Coromandel) nil in FY26 `[AR26 p.154–155]`. New flows are with UltraTech (§6). |
| Exit triggers | **none** | Results on time (17-Oct-2026); no restatement beyond the subsidiary amalgamation. |
| G pledge | **clear** | SHP XBRL 30-Sep-2026: UltraTech 232,416,830 shares (75.00%), no pledge/NDU/encumbrance. NSE pledge API empty from the cloud (all companies). |
| G accounting trouble | **watch** | SEBI advice letter (31-Mar-2022) on Sri Saradha Logistics RPTs (pre-UltraTech, CARO xiii); FY25 PPE revaluation +Rs 5,397 cr into OCI; many AR drafting errors (§9). |
| G dilution | **clear** | No ESOPs, warrants or convertibles; 30.99 cr shares. |
| G solvency | **watch** | solvency_screen 29-Nov-2026 (FY26): **S2 ICR 0.97x** and S3 fired; India grade blank; US definition red. **TTM ICR 2.44x** (EBIT ex OI 238.0 / finance 97.69); H1 FY27 3.1x. |
| Q CFO/PAT | watch | FY26 CFO −26.73 consolidated `[AR26 p.189]` (−32.95 standalone, p.117); H1 FY27 CFO +307.56 `[XBRL]`. |
| Q other income | **flag** | FY26 standalone other income 96.28 ≈ 100% of pre-exceptional PBT 95.78 `[AR26 p.114]`; TTM 56.67 = 29% (> 25% L44 threshold). |

**Survival / both-flags (L39).** Pledge 0%. Interest cover is the catch: **FY26 0.97x (< 1)** but **TTM 2.44x**. The card takes TTM (as VIYASH
did), so neither flag fires; on FY26 the one-flag starter cap would apply — irrelevant at size 0. Balance-sheet answer written anyway:
gross debt Rs 1,624 cr at Sep-2026 (current 564), funded through bank lines and CP on a parent-linked AAA at ~6.6%; H1 FY27 CFO +308;
~Rs 300 cr of the ~Rs 2,000 cr programme still uncommitted and ~Rs 1,700 cr unspent [EST: CWIP 952 + FY26 capex ~220 vs 2,014];
**no UltraTech corporate guarantee and no ICD outstanding in FY26** — the AOC-2 approval allows both, but Note 37.8B/C shows none
`[AR26 p.94, p.154–155]`. Parent support is implicit (rating, management, brand), not contractual. Covenants not disclosed.
**Lesson candidate 2:** the flag's period (FY vs TTM) is not written in the card rule.

**Stage-3 signals.** PEAD: Q2 FY27 SUE **+0.01 → quintile 3** (event 17-Oct-2026), not in the avoid window. Credibility: §8.

---

## 2. Map (L1)
- **Unit:** plant (capacity × utilisation) and the **parent relationship** (MNC/group-subsidiary row of the protocol). 9 plants: Sankar Nagar,
  Dalavoi, Sankari, Chennai (TN); Chilamkur, Yerraguntla (AP); Vishnupuram, Malkapur (Telangana); Banswara (Rajasthan) `[DECK p.6]`.
  Capacity: 14.45 MTPA FY25 → 17.55 FY28 per the deck (+3.10: Dalavoi +0.40, Banswara +0.90, Chennai +1.80); the AR says 14.75 → 17.55
  (+2.80, Rs 440 cr) `[AR26 p.18]` — the company's own two numbers differ by 0.30 MTPA.
- **Volumes:** FY26 cement + clinker sales **10.45 MT (+16.4%)** `[AR26 p.26]`; Q2 FY27 2.83 MT (+16.2% y/y) `[DECK p.4]`; utilisation ~70%.
- **Value chain since FY26:** limestone (captive leases, TN/AP) → clinker → cement → **sold to/through UltraTech under the UltraTech brand**;
  UltraTech carries marketing and distribution and keeps ~Rs 10/bag (Rs 200/t) `[TR Jul-25 p8, p14, p16; TR Apr-26 p6]`. From Q1 FY27 ICL
  bills ex-factory, so revenue/t falls while freight disappears `[TR Jul-26 p7]`.
- **Peers with the same unit:** JK Lakshmi, Birla Corp, Star Cement, Nuvoco, Ramco (frame names), and UltraTech's own South plants.
- **Flags:** cyclical (cement, regional pricing); subsidiary of a consolidator that is also adding its own South capacity (e.g. 3.6 MT
  Petnikota, AP `[AGY, TR Oct-26 p6 — not re-checked]`). Non-operating: ICML (98.59%, held for sale, material uncertainty), Indonesian coal
  assets largely exited (Rs 77 cr consolidated impairment/derecognition `[AGY]`), land parcels for sale (≥ Rs 500 cr hoped, `[TR Jan-26 p10]`).

**Government / licence inputs (L40) and state law (L41; >80% of capacity in TN/AP/Telangana):**
| Input | Counterparty | Status (date) | In AR? |
|---|---|---|---|
| Limestone mining leases (MMDR) | TN/AP state govts | Lease extensions flagged as a material risk (BRSR A.26) `[AR26 p.58, AGY]` | yes (risk line only) |
| TN limestone levy Rs 160/t | Govt of Tamil Nadu | Absorbed FY26–H1 FY27, "no relief", "not incurring any additional cost" from the effective date `[TR Oct-26 p8–9]` — the CFO's words are ambiguous on whether it continues | calls only |
| Environmental clearance on 8 limestone leases | District Collector, Tirunelveli | **Demand notices Rs 18.95 cr** for alleged extraction without prior EC (received 21-Jul-2026) `[NSE Reg-30 22-Jul-2026]` | **no** (after AR) |
| Electricity duty and related | TN/AP | Disputed Rs 289.42 cr (+14%) `[AR26 Note 37.2]` | yes |
| Group-captive renewable power | Amplus TN One (26%), Zenataris (3.62%) | SSHA + PPAs (2-Sep, 15-Oct-2026) for captive-consumption rules `[NSE]` | no (after AR) |

No input is expired or withdrawn → `core_asset_threat` not set; the EC demand is an L40 "external fact absent from the AR" row (§7).

## 3. Financials re-derived (L2) `[XBRL; SCR checks]`
| Quarter (consolidated) | Revenue | EBITDA ex OI | OPM | Other inc. | Finance | D&A | PBT pre-exc. | Exceptional | PAT | EPS |
|---|---|---|---|---|---|---|---|---|---|---|
| Q3 FY26 | 1,114.26 | 79.06 | 7.1% | 23.70 | 24.10 | 74.73 | 3.93 | −8.47 | −2.67 | −0.09 |
| Q4 FY26 | 1,228.65 | 153.10 | 12.5% | 25.85 | 23.38 | 75.86 | 79.71 | −10.94 | 59.50 | 1.92 |
| Q1 FY27 | 1,019.42 | 155.72 | 15.3% | 3.45 | 26.15 | 71.94 | 61.08 | −25.28 | 26.85 | 0.87 |
| Q2 FY27 | 1,142.03 | 144.31 | 12.6% | 3.67 | 24.06 | 71.64 | 52.28 | 0 | 38.82 | 1.25 |
| **TTM** | **4,504.36** | **532.19** | 11.8% | 56.67 | 97.69 | 294.17 | 197.00 | −44.69 | **122.50** | **3.95** |

- **FY26 (AR):** consolidated revenue 4,484.69; PBT pre-exceptional 85.72; exceptional −149.19; **PAT −67.25, EPS −2.17** `[AR26 p.186]`.
  Standalone: other income 96.28, pre-exceptional PBT 95.78, PAT 65.31 (EPS 2.11) at a 3% tax charge `[AR26 p.114]`. FY26 EBITDA ex OI
  ~396.5 consolidated = **Rs 379/t** on 10.45 MT (agy: 381/t standalone; same).
- **L44 core EPS:** TTM core EPS 3.66 (worksheet: PAT ± exceptional and other income at 25%) or **3.39** (my formula: (EBIT ex OI −
  interest) × 0.75 / 30.99). FY26 standalone core operating PBT ≈ −Rs 12 cr `[AGY, re-derived: 95.78 − 96.28 − 11.73 written-back liabilities]`.
- **P/E side by side at Rs 312.85:** trailing **79x** (screener prints 61x — basis unclear; Yahoo 78.4x) · core **85–92x** · normalised
  (post-capex mid-cycle EPS ~11.9 [EST], §3b) **26x** · consensus FY28 **21.3x** · 10-yr average EPS 0.78 → not meaningful (own history = old business).
- **Minorities / dilution (L53):** NCI nil; no dilution instruments. Basic = diluted.
- **Group ROIC (L42):** TTM NOPAT 178.5 (EBIT ex OI × 0.75) on Sep-2026 capital 11,757 (equity 10,189.24 + net debt 1,568) = **1.5%**;
  ex the Rs 5,313.87 cr revaluation surplus `[AR26 p.141]` **2.8%**; FY26 0.6%. CoE 12.5%. **ROIIC:** no comparable full-cycle window (L38/L53).
  Capex ROIIC check: the efficiency capex (Rs 1,574 cr) for "INR200 per ton" savings in Q4 FY28 `[TR Apr-26 p13, AGY ledger]` × ~14 MT =
  ~Rs 280 cr EBITDA → ~10% post-tax after the extra D&A [EST] — still below CoE.
- **Book value is mostly revaluation:** equity 10,027 standalone = revaluation surplus 5,314 + Ind AS transition reserve 2,024 + ...;
  statutory net worth (Sec 2(57)) **Rs 2,689.16 cr** `[AR26 p.57 BRSR]` → P/statutory book 3.6x vs P/reported book 0.95x.
- **Leverage path:** net debt 1,064 (Mar-25) → 1,268 (Mar-26, `[AR26 p.161]`) → **1,568 (Sep-26, XBRL; screener borrowings 1,624)** + Rs 252.93 cr
  interest-bearing supplier's credit inside payables `[AR26 Note 22.1 p.144]`.

### 3b. Cement-cycle normalisation (v1.4 cyclicals rule)
- **Where the cycle is:** industry EBITDA/t ~Rs 1,000 FY26 → CRISIL's Rs 925–950 for FY27 (`theme:sector-cement`, single-source);
  UltraTech Q2 FY27 Rs 974/t; industry utilisation ~71%; ~100 MTPA of new grinding capacity due FY27–FY28 `[AR26 p.26]`. Peer OPMs now
  13–16% vs their 10-yr ranges (JK Lakshmi 10–20%, Birla 9–20%, Nuvoco 11–24%) `[SCR]` → **mid-cycle, not peak**. Cheapness is not the
  question here: the stock is expensive on every trailing basis.
- **Normalised EPS [EST] = 11.9**: 17.55 MTPA × 80% = 14.0 MT × **Rs 700/t** in ICL's books (today 500–603; target 800) = EBITDA 983;
  D&A ~400; interest ~90; tax 25% → PAT ~370. This is a FY29–30 number; at today's price it is **26x**.
- **Last down-cycle (own, context only):** FY22 → FY25 operating profit 486 → −141 → 86 → −350; EPS 2.53 → −7.34 → −4.64 `[SCR]` — but that was the
  old promoter's under-invested, over-leveraged business, not a cycle measurement for the UltraTech-run entity.
- **Bottom-up next two years [EST]:** FY27: H1 EBITDA 300 + H2 ~6.3 MT × Rs 520/t ≈ 328 → EBITDA ~628; D&A ~290; interest ~100; OI ~10 →
  PBT ~248 → **PAT ~186, EPS ~6.0** (consensus 8.4, 1 analyst). FY28: ~12.8 MT × ~Rs 620/t average (kiln shutdowns; full benefit only from Q4 FY28
  `[TR Oct-26 p15]`) ≈ 794; D&A ~330; interest ~110 → PAT ~273, **EPS ~8.8** (consensus **14.7**, 2 analysts) → a **>40% gap = dated
  disagreement** (call D in §10).

## 4. Unit economics (L3)
| ICL EBITDA/t in ICL's books | Q1 FY26 | Q2 FY26 | Q3 FY26 | Q4 FY26 | Q1 FY27 | Q2 FY27 |
|---|---|---|---|---|---|---|
| Per Jul-2026 call `[TR Jul-26 p7]` | — | 386 | 400 | 509 | **603** | — |
| Per Apr-2026 call `[TR Apr-26 p5]` | — | **333** | **305** | 497 | — | — |
| Per original calls `[TR Jul-25 p5; Oct-25 p5]` | 400 (458 incl. UltraTech's Rs 58) | 386 | — | — | — | — |
| Deck / Oct-2026 call | | | | | | **510** operating `[DECK p.4]` / "INR500" `[TR Oct-26 p15]` |

The same quarters were stated differently on different calls (Q2 FY26 386 vs 333; Q3 400 vs 305) — **agy found this; verified**. Probably
different bases (with/without the UltraTech markup or other operating income), never reconciled on a call.
**Q2 FY27 cost stack** `[DECK p.10]`: raw material Rs 890/t (26%), fuel 1,143 (34%, +14% y/y; Rs 2.15/kcal vs 1.74), power 527 (16%), other
824 (24%). Net realisation (net of logistics) Rs 3,761/t (−1.3% q/q) `[DECK p.8]`.
**Capex payback two ways (L42):** the 2.80 MTPA grinding addition (Rs 440 cr; "IRR > 20%" `[TR Oct-25 p6]`): route A at today's 70% utilisation ×
Rs 500/t = ~Rs 98 cr EBITDA/yr → **4.5 yrs**; route B at management's 90% × Rs 800/t = ~Rs 200 cr → **2.2 yrs**. Gap ~2x — at the protocol's
threshold, not beyond it. Clinker comes from UltraTech's regional network (no new kilns).

## 5. Cost drivers (L4), ranked (FY26 consolidated, % of revenue 4,484.69) `[AR26 p.186]`
| Line | ₹ cr | % | Physical driver | Sensitivity [EST] |
|---|---|---|---|---|
| Power & fuel | 1,626.66 | 36% | pet coke/US coal at Rs 2.15/kcal; ~76 kWh/t at Rs 5.98/kWh `[DECK p.11–12]` | +10% fuel price ≈ +Rs 114/t ≈ −Rs 130 cr EBITDA at 11.5 MT (≈ −20% of TTM EBITDA). Brent 91.8 and USD/INR 92.49 feed pet coke and imported coal (macro snapshot) |
| Raw materials | 1,003.75 | 22% | limestone (own leases + Rs 160/t TN levy), slag, gypsum, fly ash, clinker bought from UltraTech | Rs 160/t levy on ~60% of TN limestone [EST] ≈ Rs 50–70 cr/yr |
| Other expenses | 638.75 | 14% | stores/repairs (reclassified between lines, sum flat — agy), provisions Rs 18.72 cr | — |
| Freight | 584.90 | 13% | collapsing to ~Rs 20–40 cr/quarter after ex-factory billing (Q2 FY27 39.98 `[XBRL]`) | moves to UltraTech; not an ICL driver from FY27 |
| Employees | 242.85 | 5% | permanent 1,719 → 1,420; contract 1,145 → 2,219 `[AGY, BRSR]` | — |

**Administered-price calendar (L45):** no administered cement price. Items set by government: TN limestone levy (Rs 160/t; filings: calls only),
MMDR royalty (not quantified in the AR), state electricity duty (disputed Rs 289 cr), GST on cement [unverified this session: reported cut
from 28% to 18% in the Sep-2025 GST rationalisation — check CBIC notification]. Next decision dates: none scheduled that we know of → open item.
**Must-checks:** (1) price hikes announced vs realised — Sep/Oct-2026 hikes of 7–10%/bag (UltraTech, single-source) vs ICL Q2 realisation
−1.3% q/q; Q3 FY27 is the test (call B). (2) Fuel lag — "past inventory... third quarter may not have a big impact... marginal impact in
the fourth quarter" `[TR Oct-26 p8]`. (3) Regional capacity: ~100 MTPA industry grinding additions FY27–28 `[AR26 p.26]`; UltraTech paid
for ICL at ~[unverified] EV/t — not re-derived this session.

## 6. Governance, ownership, related parties (L5)
### 6.1 Parent-take table (captive subsidiary; protocol L5 MNC table) `[AR26 Note 37.8B p.154–155; transcripts]`
| Flow with UltraTech | FY25 | FY26 | Pricing basis |
|---|---|---|---|
| Sale of goods (cement, clinker) | 144.41 | **2,472.70** (55% of revenue; ~100% from FY27) | UltraTech's realisation **less ~Rs 10/bag = Rs 200/t** kept by UltraTech "for the marketing expense which UltraTech incurs" `[TR Jul-25 p8]`; "a markup per bag on ICL volumes" `[TR Apr-26 p6]`; ALP report by an undisclosed consultant `[AR26 KAM p.102]` |
| Purchase of goods (clinker, coal, slag, gypsum, fly ash) | 144.79 | 273.22 | not disclosed |
| Services received (incl. sharing of personnel) | 0.77 | 16.00 | not disclosed |
| Services rendered (RMC job work) | 17.79 | 7.34 | — |
| Royalty / brand fee line | — | **none** (the brand take sits inside the transfer price) | — |
| ICDs, interest, guarantees from UltraTech | — | **0** (approved in AOC-2, unused) | — |
| Dividend to parent | 0 | 0 | — |
| Year-end receivable / payable | 78.96 / 143.36 | 182.18 / 43.74 | 73% of ICL receivables |

- **Size of the take [EST]:** at ~11.5 MT FY27 volume, Rs 200/t ≈ **Rs 230 cr/yr ≈ 30% of the system margin on ICL tonnes today**
  (230 ÷ (532 TTM EBITDA + 230)); at the FY28 target it is 20% (200 of 1,000). The CFO: the Rs 1,000/t target is "all inclusive... INR800 in India
  Cements books and INR200 of that coming in UltraTech books" `[TR Apr-26 p19]`. Whether Rs 200/t is above UltraTech's real cost of selling
  ICL tonnes is **not knowable from public documents** (ALP report not published) — the honest answer to "who captures the synergy": the
  parent captures a fixed per-tonne share plus all brand equity and dealer relationships (third-party dealers 5,083 → 3,335 `[AGY, BRSR p.64]`);
  minorities get the cost-out and volume upside in ICL's books.
- **Discounts:** discounts and incentives fell Rs 619.05 → 483.06 cr (13.17% → 9.72% of contract price) `[AR26 Note 37.10B p.159]` as dealer
  sales moved to UltraTech.
- **Approval:** FY26 material-RPT limit Rs 6,347 cr approved 26-Jun-2025 by postal ballot (99.98% for) `[AGY, AR26 p.39]`.

### 6.2 Vote results — dissent net of promoter votes (L42)
| Resolution | Headline against | Net of promoter (against ÷ (polled − 232,416,830)) | Note |
|---|---|---|---|
| Registered office TN → Maharashtra (special, 26-Nov-2026) | 0.002% | **5,414 / 44,705,210 = 0.01%** | institutions 44.63 m all for; promoter "not interested" |
| Tribhuwan Adhikari director (ordinary, 11-Oct-2026) | 2.84% | **7,812,537 / 42,512,997 = 18.4%** | institutions 18.42% against |
| Vivek Agrawal re-appointment (AGM 10-Aug-2026) | 2.72% | **7,559,986 / 45,978,260 = 16.4%** | institutions 16.49% against |
| FY26 accounts (AGM) | 0.0008% | ~0% | — |
Promoter shares voted = held (232,416,830) on every item. Institutional public holders (largely LIC [unverified]) dissent on UltraTech
nominees but not on the office move.

### 6.3 Board and pay
No executive director; four UltraTech nominees take no fees; all three audit-committee members also sit on UltraTech/ABG boards `[AGY,
AR26 p.32–35; spot-checked p.35]`. **CEO/CFO pay is missing from the Ind AS 24 KMP note** (only former MD/WTD shown, nil in FY26 `[AR26 p.156]`)
while BRSR shows KMP median **Rs 2,60,05,293** `[AR26 p.74]` — agy found; verified. Directors hold no shares; no ESOPs.

### 6.4 Legacy legal tails (sum vs net worth) and the PMLA status
| Item | ₹ cr | Status | Source |
|---|---|---|---|
| PMLA provisional attachment (ED, 25-Feb-2015) | 120.34 | appeal against the adjudicating authority's order, **"currently sub judice"**; assets: Hyderabad property 2.12, Anantapur 245.86 acres 1.23, Trinetra preference shares 10.00 + 86.67, Coromandel Sugars debentures 20.32 | `[AR26 Note 37.4 p.150–151]` |
| CCI penalty (31-Aug-2016) | 187.48 | NCLAT dismissed 25-Jul-2018; SC admitted 5-Oct-2018, interim stay; 10% (18.75) deposited; no provision | `[AR26 Note 37.2d p.150]` |
| Disputed demands (excise, GST, VAT, customs, IT, electricity duty, stamp, others) | 954.62 | +103.56 y/y (GST +81.76) | `[AR26 Note 37.2; AGY table, totals checked]` |
| Show-cause notices | 41.42 | contested | same |
| EC-violation demand (Tirunelveli) | 18.95 | received 21-Jul-2026 | `[NSE 22-Jul-2026]` |
| **Total exposure** | **~1,322** | vs statutory net worth 2,689 (49%) / reported equity 10,189 (13%) / mcap 9,695 (14%) | |
| Offsetting: Zuari arbitral award | +26.40 + interest | SC dismissed Zuari's SLP 18-Nov-2026 | `[NSE 19-Nov-2026]` |

**PMLA and the merger:** the CFO tied the merger to the inherited cases: "there's an ED case... We are seeking legal opinion... and then only
we'll take a decision further" `[TR Jan-26 p10]`; "complicated legal issues, which we have inherited... we don't want to take any risks with
UltraTech... Once we are convinced that there is no risk to us. We could look at the next phase of integration" `[TR Apr-26 p14]`; and the
sequence: capex and land disposal "Q4 '28 or maybe a quarter earlier, we expect to complete our journey" `[TR Jul-26 p8]`. Primary verbs (L50):
"seeking legal opinion", "could look at the next phase" — agy's "PMLA explicitly blocks a merger" overstates it (partly confirmed).

### 6.5 Merger / registered-office risk and the swap-ratio base rate
- Board approved moving the registered office from Chennai to Mumbai on 17-Oct-2026 "to ensure closer coordination with the holding company...
  strategic alignment" `[NSE notice p.10]`; special resolution passed 26-Nov-2026; still needs the Regional Director / central government.
  A same-state registered office (both in Maharashtra) puts a future scheme before one NCLT bench (Mumbai) [EST] — a plausible pre-merger step,
  not a scheme.
- **Base rate for minority treatment:** memdb has **no record** of UltraTech/ABG parent–listed-subsidiary swap outcomes (searched "UltraTech
  merger swap ratio minority"; only `person:group-aditya-birla`: "acquisitions largely accretive", "clean ABCL-ABFL merger (2024)"). Not
  base-rated → open item. Protection [EST, SEBI scheme rules not re-read this session]: a scheme with the promoter as counterparty needs
  approval by a majority of public shareholders, and the public block here is ~45 m institutional votes that just dissented 16–18% on
  nominees.
- **Scoreability:** CFO's own sequence implies no merger step before ~Q3–Q4 FY28; an NCLT scheme then takes ~9–12 months [EST]. So the listed
  entity very likely survives to at least mid-2028. Short calls resolve by 30-Sep-2027; the FY28 call by 31-May-2028 with a void rule.

### 6.6 News (run 29-Nov-2026, `tools/news/news.py --tickers INDIACEM --since 30d`; INDIACEM added to watchlist.csv) and L50 verification
21 items, 10 material. NCLT/ICRA/CRISIL/CARE checked by hand: only CARE rates ICL (AAA, AR26 p.27); no NCLT matter other than the completed
subsidiary amalgamation.
| Item | Primary source | Primary verb | Date | Status |
|---|---|---|---|---|
| "Shareholders approve registered office shift to Maharashtra" | NSE postal-ballot result 27-Nov-2026 | "approved the Special Resolution... with requisite majority" | 26-Nov-2026 | confirmed |
| "Supreme Court dismisses Zuari's plea; ICL to recover ₹26.40 cr + interest" (6 headlines) | NSE Reg-30 19-Nov-2026 | "dismissed the Special Leave Petition" | 18-Nov-2026 | confirmed (recovery not yet received) |
| "Standalone Sep-2026 net sales ₹1,142.03 cr, +2.23% y/y" | XBRL Q2 FY27 | — | 17-Oct-2026 | confirmed (1,142.03 vs 1,117 [SCR]) |
| "India Cements reports ₹156.43 crore Q2 FY27 revenue" | XBRL: revenue 1,142.03 | — | 5-Nov-2026 | **false** (garbled figure) |
| "Supreme Court upholds Rs 100 cement retention price rule" | none found in ICL filings | — | 19-Nov-2026 | unconfirmed / not ICL-specific |
| "Cement market narrows to 2-horse race (UltraTech, Ambuja)" | industry commentary | — | 4-Nov-2026 | context only |
| 3 SC/HC items (sales-tax surcharge reference; Bombay HC arbitral award) | not ICL filings | — | Nov-2026 | not about ICL |
| "India cements place as Asia's No. 3 power" (2 items) | — | — | 23-Nov-2026 | false match (verb "cements") |

## 7. Override table (L7)
| Number that misleads | Direction | Why | What changes my mind |
|---|---|---|---|
| FY26 standalone PAT +65 cr / "turnaround" | looks good | other income (incl. Rs 41.78 cr PPE-sale gain) = 100% of pre-exceptional PBT; 0.75% tax; consolidated −67 cr omitted from the Directors' Report headline | FY27 core PBT ≥ Rs 150 cr |
| EBITDA/t "unbroken" rise | looks good | quarters restated between calls (333/305 vs 386/400); Rs 200/t sits at UltraTech | ICL-book ≥ Rs 650/t in Q4 FY27 |
| P/B 0.95x | looks cheap | 53% of equity is a FY25 revaluation; statutory net worth 2,689 → 3.6x | — |
| FY26 ICR 0.97x | looks dangerous | TTM 2.44x after the AAA refinancing; parent-linked access to CP | net debt > Rs 2,200 cr |
| Net debt "~0.5x by FY28" | looks good | started as "under Rs 50 cr / almost net cash"; debt rose 1,064 → 1,568 in 18 months | Mar-2027 net debt ≤ Rs 1,500 cr |
| Revenue −1% y/y Q1 FY27 | looks bad | ex-factory billing; like-for-like +21% per CFO `[TR Jul-26 p7]` | — |
| **External facts absent from the AR (L40)** | — | EC-violation demand Rs 18.95 cr; registered-office move; Zuari win; renewable SPV stakes (all after the AR date) | — |
**Open soft flags: 6** (card §4.3); variant view written → the card is not blocked by flags.

## 8. Promise credibility (from agy's ledger, sample-checked)
Agy extracted 114 promises from the six transcripts — **all UltraTech calls**; only **29 are ICL-specific**. I checked 5 quotes against the
PDFs (Jul-25 p5 "in excess of INR1,000 by FY'28"; Jul-25 p5 "under INR50 crores"; Oct-25 p5 "not later than June '26"; Oct-26 p10 "below 1x net
debt to EBITDA"; Jul-26 p8 "Q4 '28 or maybe a quarter earlier") → **5/5 verbatim**. Resolved ICL-specific promises: brand migration 100%
(promised "before end of FY27", then "not later than June '26") → done Mar-2026, **met early**; >40% UltraTech brand by Dec-2025 → **met**;
capex programme announced in Q2 FY26 → **met**. n = 3 → **under-powered (n = 3), not scored** (L49). Watch items: the debt promise moved
(net cash → 0.5x) while debt rose; EBITDA/t history restated. UltraTech-level promises (200 MT a year early; wires launched early) are the
parent's record and are not used for ICL.

## 9. What the blind reader found vs what we found (L61 scoring)
**Accuracy:** 11 of 11 agy numbers I checked matched the PDFs to the rupee lakh (shares 309,897,201; net debt 1,268.23; PMLA 120.34;
RPT sales 2,472.70; consolidated PAT −67.25; OCF −32.95; statutory net worth 2,689.16; discounts 483.06/619.05; finance cost 99.33;
PPE-sale gain 41.78; unclaimed liabilities 11.73), and 5/5 promise quotes. Its PDF page refs matched ours every time.
| Agy point | In our dive? | Verdict | Primary page |
|---|---|---|---|
| Captive tolling, Rs 200/t at UltraTech; Rs 1,000 target = 800 + 200 | yes (§6.1) | **agreed** | TR Jul-25 p8; TR Apr-26 p19 |
| FY26 profit = other income; core operating PBT ≈ −12 cr; 0.75% tax | yes (§3) | **agreed** | AR26 p.114, p.146 |
| Rs 11.73 cr unclaimed liabilities written back *inside revenue* | yes | **agy found, we would have missed** | AR26 p.145 |
| EBITDA/t restated between calls (333/305 vs 386/400) | yes (§4) | **agy found** | TR Apr-26 p5; TR Jul-26 p7 |
| Debt promise "< Rs 50 cr" → "0.5x"; net debt up | yes | agreed; **we extend to Sep-2026 (1,568)** | TR Jul-25 p5; Oct-25 p6 |
| Supplier's credit Rs 252.93 cr inside payables | yes | **agy found** | AR26 p.144 |
| Book = 73% revaluation + transition reserve; statutory NW 2,689 | yes | **agy found** | AR26 p.57, p.141 |
| CEO/CFO pay missing from Ind AS 24 note; pay +130%/+119% | yes (§6.3) | **agy found, verified** | AR26 p.74, p.156 |
| Audit committee interlocked with UltraTech/ABG; no ED | yes | agy found (checked: chair Alka Bharucha is an UltraTech independent director) | AR26 p.32, p.35 |
| Contingent liabilities 1,183.52 (+9.6%) | yes | agreed (totals checked) | AR26 Note 37.2 |
| "PMLA explicitly blocks a merger" | yes | **disputed (verb)**: "seeking legal opinion... then only we'll take a decision" | TR Jan-26 p10; Apr-26 p14 |
| Valuation 27.6x FY26 core EBITDA, 148x P/E | partly | **disputed basis**: on TTM EV/EBITDA 21x, P/E 79x; agy used FY26 and Mar-26 net debt | — |
| AR drafting errors (ROCE signs, Note 38.17 pastes standalone, AOC-1 vs Note 38.12, unit errors) | noted | agy found; ROCE one checked (FY25 printed +9.02% / +0.85%, FY26 1.41% / 0.30% "improved") | AR26 p.171, 250 |
| ICML audit-trail exception; CARO adverse items; 2 unaudited foreign subs | yes (S2) | agy found | AR26 p.176–179 |
| Emissions/safety spikes (BRSR), contract-labour surge | noted | agy found; not material to the card | AR26 p.66–79 |
| **New to us, absent from agy (filing/news-only, L61 pattern):** Q1/Q2 FY27 results (TTM ICR 2.44x; net debt 1,568), registered-office move + votes, EC demand Rs 18.95 cr, Zuari SC win, renewable SPVs, director dissent 16–18% net, consensus (2 analysts, FY28 14.7), peer multiples, cycle position | — | — | — |
**Count:** agy found ~10 material points we would have missed or under-weighted; it missed ~9 post-AR/filing/market facts; 2 disputed
(both over-statements, not invented numbers); 0 factual errors found.
**P(triple in 5 years):** agy **8%** (range 6–10%) · our card (mechanical) **0.02%** · our judgement **3%** · class base rate **21.3%**.
Agy and we agree on the direction (far below base). Why ours is lower: tripling needs mcap ~Rs 29,100 cr; at 22x that is EPS ~42 — about
**3.5x our post-capex mid-cycle EPS** — which needs ~22+ MTPA *and* Rs 1,000+/t in ICL's books, both outside the parent's stated plan; a
fair-value merger caps the upside at UltraTech's return. The card's ~0% is partly a worksheet artefact (margin path is linear to year 10, so
the FY28 step-up is not expressible — the VIYASH limitation again); a bottom-up check (bear 0.29x / base 0.84x / bull 1.43x on FY31 EPS
6 / 12 / 16 at exits 15 / 22 / 28) gives EV ~0.76x — still far below the 1.76x hurdle. All three numbers are recorded and scored.

## 10. Valuation, card and forward calls (L8)
**Worksheet** (`tools/valuation/live/INDIACEM_worksheet.md`, v1.3; run 1 adopted, inputs written before outputs): base IRR **6.3%** vs CoE
12.5%; DCF value below net debt in bear and base (ROIC < CoE → EV above 1x is an exit-multiple bet, L21/L44); scenario 5-yr multiples bear
0.27x / base 0.59x / bull 1.03x; EV 0.56x. Probabilities summed to 0.98 (rescaled by the worksheet; a typo, left as written).
**Consensus vs ours (L47):** FY27 EPS 8.4 (1 analyst) vs ours ~6.0; FY28 14.7 (2) vs ours ~8.8 → >20% gaps → calls C and D.
**Card** (`tools/decision/live/INDIACEM_card.md`, **card v1.5**): **size 0** — EV **0.65x anchored (raw 0.56x)** vs hurdle 1.76x. Gates: S2 7/7
pass; PEAD Q3 clear; survival clear (TTM ICR 2.44x; FY26 0.97x noted); 6 open soft flags with a variant view. P(≥3x) 0.0% vs 21.3%;
P(≤0.5x) 50.3% vs 11.3% (anchored 30.8%, the card's "anchoring lowered documented tails" warning fired: the raw tail rests on a 79x entry
and ROIC < CoE, i.e. company-specific evidence → the raw tail is the honest number); P(blow-up) 6.1% vs 15.4% (anchored 10.7%).
**10 of 10 live cards are size 0.** Read per L43: "not cheap enough by our inputs".

**Forward calls (live; tags paper-call, deepdive-generated, live, india, sector-cement; specs appended to `tools/scoreboard/specs.json`)**
| id (thesis:paper-call:INDIACEM:…) | Claim | P | Base | Base reasoning | Resolver |
|---|---|---|---|---|---|
| q3fy27-revenue-1200cr-plus | Q3 FY27 consolidated revenue ≥ ₹1,200 cr | 0.50 | 0.33 | last 4 quarters 1,114 / 1,229 / 1,019 / 1,142 → 1 of 4 ≥ 1,200 → Laplace 2/6 | india_fin structured |
| q3fy27-opm-13pct-plus | Q3 FY27 OPM (resolver basis) ≥ 13.0% | 0.55 | 0.50 | last 4: 7.1 / 12.5 / 15.3 / 12.6% → 2 of 4 → Laplace 3/6 | india_fin structured |
| fy27-net-profit-260cr-plus | FY27 consolidated PAT ≥ ₹260 cr (= consensus FY27 EPS 8.4) | 0.20 | 0.50 | coin flip around consensus | india_fin structured |
| fy28-net-profit-456cr-plus | FY28 consolidated PAT ≥ ₹456 cr (= consensus FY28 EPS 14.7); void if the entity ceases to be listed before 31-May-2028 | 0.15 | 0.50 | coin flip around consensus | india_fin structured |
| merger-scheme-by-sep27 | A scheme of amalgamation of ICL into UltraTech is announced (board approval, Reg-30) by 30-Sep-2027 | 0.10 | 0.15 | [EST] no measured base rate; CFO's sequence puts the step after Q3–Q4 FY28 | doc_scan assisted |
| beats-nifty500-to-sep27 | Total return beats Nifty 500 from 27-Nov-2026 to 30-Sep-2027 | 0.40 | 0.50 | coin flip | price_relative structured |
| card 5y-ge3x / le0p5x / blowup | from the card (5-yr multiple continues through any swap into UltraTech shares) | 0.0002 / 0.503 / 0.061 | 0.213 / 0.113 / 0.154 | class base rates | human |
Reasoning: Q3 revenue needs ~3.0 MT at ~Rs 4,050/t (Sep/Oct price hikes; ex-factory basis) — a coin flip; Q3 OPM gets the price hikes before
the fuel lag ("marginal impact in the fourth quarter") but bears early kiln shutdowns; FY27 PAT 260 needs H2 ~194 vs H1 65.7 (our H2 ~120);
FY28 456 needs the full Rs 800/t a year early. Parallel forecaster: `thesis:forecast:ANTIGRAVITY:INDIACEM:p3x-5y-2026-11` (agy 8%, ours 3%
judgement / 0.02% card, base 21.3%).

## 11. What this run taught the method (lesson candidates)
1. **Captive subsidiaries hide the parent's take inside the transfer price.** The RPT note shows "sale of goods to UltraTech Rs 2,473 cr" but
   not the Rs 200/t kept by the parent; only the parent's calls give the per-unit number. Rule candidate: for any subsidiary selling > 25% to
   its parent, get the per-unit retention (or cost-plus formula) from the parent's calls/RPT annex and report the minority's share of the
   system margin (here ~70% today, 80% at target).
2. **The survival flag needs a written period.** ICR 0.97x on FY26 vs 2.44x on TTM flips the L39 single-flag rule. The test (L39) used
   annual data; the cards used TTM. Pre-register which (and whether H1 annualised counts) before the next season.
3. **The worksheet cannot express a capex step-change** (second time after VIYASH's cost roll-off): margin is linear to year 10 and EPS grows
   from the depressed base, so mechanical P(≥3x) ≈ 0. A `margin_path` (per-year override) or bottom-up EPS bridge is now needed in two of the
   last two dives.
4. **Parent transcripts ≠ subsidiary transcripts.** The L61 document rule ("≥ 2 transcripts") passed on UltraTech's calls; 85 of 114
   extracted promises are about the parent. Count only entity-specific promises (n = 29, resolved 3) and say so.
5. **L61 worked as designed:** agy found ~10 AR-internal points (revenue-line write-backs, pay omission, restated KPIs, supplier's credit,
   revaluation-heavy book), 0 invented numbers, 2 over-stated verbs; it missed every post-AR filing (results, votes, legal notices). Reading
   first did not anchor our numbers — our valuation basis (TTM, Sep-2026 debt) differs from agy's (FY26).
6. **Prereg gap:** the selection frame was exhausted at walk #13; a ruling the other way would have left no subject. Add an exhaustion rule
   (next sector in sorted order, same seed) to the prereg template.
7. **10/10 live cards size 0**; here base IRR 6.3% < CoE, consistent with L43 (and this one is expensive on every basis, not a borderline).

## 12. Open items
- Swap-ratio base rate: UltraTech/ABG past mergers with listed subsidiaries (and the SEBI public-majority rule text) — not in memdb.
- TN Rs 160/t limestone levy: statute, effective date, whether it still applies after Q2 FY27 (CFO wording ambiguous).
- GST rate on cement since Sep-2025 (CBIC notification).
- EV/t UltraTech paid for ICL (open offer / share-purchase prices, 2024–25) — not re-derived.
- ALP report / pricing formula for the Rs 200/t; renewal date of the tolling agreement.
- ICL-specific volumes for Q1/Q3/Q4 FY26 (to rebuild EBITDA/t ourselves and settle the restated series).
- Land-sale proceeds received vs the ≥ Rs 500 cr target; PMLA appeal hearing dates; CCI SC hearing.

## Sources
- AR FY26: https://nsearchives.nseindia.in/annual_reports/AR_29876_INDIACEM_2025_2026_A_2407224_17072026210449.pdf
- XBRL consolidated: Q2 FY27 https://nsearchives.nseindia.in/corporate/xbrl/INTEGRATED_FILING_INDAS_1740981_17102026071130_WEB.xml ; Q1 FY27 …1696069_18072026031917…; Q4 FY26 …1659045_25042026092824…; Q3 FY26 …1609224_23012026050126…
- Q2 FY27 deck: https://nsearchives.nseindia.in/corporate/INDIACEM_17102026174545_SEsltrdt17102026InvestorPresentationsd.pdf
- Transcripts (UltraTech calls filed by ICL): INDIACEM_24072025184555_SELrEarningsCallTranscriptQ125sd.pdf ; INDIACEM_27102025163825_SELetterAnalystCallTranscriptOctober2025sd.pdf ; INDIACEM_30012026122713_SEletterEarningsCallTranscriptsigned.pdf ; INDIACEM_02052026125434_SELETTEREARNINGSCALLTRANSCRIPT.pdf ; INDIACEM_23072026191119_SELetterEarningsCallTranscriptJuly2026signed.pdf ; INDIACEM_27102026164518_SEsLetterEarningsCallTranscript19thOctober2026sd.pdf (all under https://nsearchives.nseindia.in/corporate/)
- Registered office: INDIACEM_17102026173815_SEsltrdt17102026ShiftingofRegisteredOfficesd.pdf ; notice INDIACEM_27102026170014_ICEMSEsltr2026PostalBallotNoticesd.pdf ; result INDIACEM_27112026143954_PBVotingResults27112026.pdf
- Votes: INDIACEM_12102026175237_SEsltr12102026Postalballotresults.pdf ; INDIACEM_11082026182008_SEsltrtodt110826OutcomevotingresultsAGM2026withScrutinizerReport.pdf
- Legal: INDIACEM_22072026190220_LettertoStockExchanges22072026sd.pdf (EC demand) ; INDIACEM_19112026185843_LettertoStockExchangesPendinglitigation19112026sd.pdf (Zuari)
- Renewable SPVs: INDIACEM_02092026174259_SEsltr02092026Reg30Acquisitionsd.pdf ; INDIACEM_15102026173542_SEsltr15102026Reg30Acquisitionsd.pdf
- Consensus: `research_notes/Consensus/snapshot_2026-11-29_INDIACEM.json` · screener: https://www.screener.in/company/INDIACEM/consolidated/ (and JKLAKSHMI, BIRLACORPN, STARCEMENT, NUVOCO, RAMCOCEM)
- Bhavcopy: https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_27112026.csv
- Antigravity: `research_notes/Antigravity/queue/second-opinion-indiacem-2026-11/`, `research_notes/Antigravity/queue/promises-indiacem-2026-11/`
