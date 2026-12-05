# Symphony Ltd (NSE: SYMPHONY; BSE 517385) — LIVE deep dive #13 (method test, protocol v1.5, stages 2→7; first Consumer Durables draw; second cloud-only dive)

**Date:** 2026-12-04/05 (price date 04-Dec-2026) · **Analyst:** Claude (cloud) · **Status:** live (not practice). Its paper calls are scored.
**Purpose:** test the deep-dive method on a company **drawn at random**. This is test material (L9, L21), so there is **no buy/sell verdict**.
Outputs: decision card v1.5 and dated probabilistic calls, scored later against naive base rates.
**Roadmap:** stage 2 (filters) → 3 (signals) → 4 (deep dive) → 5 (valuation) → 6 (decision) → 7 (scoreboard). New in this dive:
(a) the first **weather-driven, asset-light branded franchise**, with a fallen-angel price history (the 2009–18 multibagger in memdb `case_study:symphony-2009-2018`).
(b) The first dive where the **loss-making foreign acquisition** is the whole story of the reported numbers. Core, normalised and segment views had to be split three ways (L44, L68).
(c) The second dive done **without agy reading first** (deviation below).
It unlocks: a Consumer Durables evidence line in `sector_sensitivity.md`, a "capital allocation after a dissent vote" check (L42 extension) and a 13th live card.
Research, not SEBI-registered advice.

> **DEVIATION (recorded before any work, L61):** The Pi was down on 04/05-Dec. agy did not read first, so the L61 order is broken for dd13, and **no agy job was queued**
> (nothing to score later unless the user asks for one). The promise ledger was built by hand from public documents (§8).
> **NSE:** reached from the cloud only through the repo's own `tools/nse_fetch.py` and `tools/detectors/fein_common.py`, unchanged (plain "Mozilla/5.0" UA), with no workaround of any kind. Through them we got the bhavcopy, the announcements, the transcript and AR lists, the pledge data, and the transcript/AR PDFs (via `nse_fetch._get`).
> BSE (api.bseindia.com) was not needed for the selection checks. Company website and news were used as noted.

Source tags:
- `[AR26 p.N]` Annual Report FY2025-26 (NSE AR file `AR_29742_SYMPHONY_2025_2026_A_4453216_11072026142456.pdf`, filed 11-Jul-2026, 183 PDF pages of two-page spreads).
  Page refs are PDF pages. `[AR25]` is the FY2024-25 AR (filed 09-Jul-2025).
- `[Q2R]` Q2 FY27 results (29-Oct-2026, with segment + balance sheet), `[Q2MR]` its media release; `[Q4MR]` FY26 media release (15-May-2026); `[CP]` corporate presentation (05-Nov-2026).
- `[TR mmm-yy p.N]` earnings-call transcripts (20 files, May-2022 → Nov-2026, NSE). p.N = PDF page, including the cover letter.
- `[NSE ann]` Reg-30 filings 2024-2026 (268 announcements listed; ~40 read): board outcomes, Australia/BUSA updates, gift of shares, voting results.
- `[SCR]` screener.in consolidated and standalone pages (04-Dec-2026; 10-yr P&L, quarters, cash flow, ratios, shareholding). `[YH]` Yahoo v8 chart (SYMPHONY.NS, ^CRSLDX).
- `[BHAV]` NSE sec_bhavdata_full_04122026.csv (DATE1 04-Dec-2026). `[EST]` = my estimate, method shown. `[unverified]` = single source, not checked this session.

Money in ₹ crore. **Two sources for P&L lines:**
- FY26 revenue 1,130.44 / PAT −141.05 / EPS −20.54 `[AR26 p.100]` = [SCR] 1,130 / −141 / −20.54.
- Q2 FY27 PAT 24 and H1 64 `[Q2R]` = [SCR] 24 and 40 + 24.
- FY25 revenue: 1,575.70 restated `[AR26]` vs [SCR] 1,576.

**Price:** latest available close **04-Dec-2026 Rs 523.95**. Sources: [BHAV] CLOSE_PRICE = [YH] regularMarketPrice at 15:29:57 IST. [SCR] shows "Current Price 524".
Frame close is the same day. Nifty 500 (^CRSLDX) was 24,066.25 on 04-Dec-2026 [YH], the same value dd12 recorded.
Shares 6,86,71,400 [AR26; SCR] → mcap **Rs 3,598 cr**.

---

## 0. Selection (full log in `SYMPHONY_selection/`)
- Seed 20261216. The rule-1 set had 13 sectors, and the draw picked **Consumer Durables** (56 eligible names after exclusions).
- Frame: [BHAV] DATE1 04-Dec-2026, 3,563 rows, 811 names in band.
- Walk #1 WEL (Wonder Electricals) was **skipped**: only 1 earnings-call transcript on NSE.
- **SYMPHONY was walk #2.** Checks a–e passed:
  - a: 268 announcements, no dissolving scheme, 20 transcripts, AR FY26 filed 11-Jul-2026. The NCLT item is the company's own Sharepro-era register-rectification petition, dismissed 04-Dec-2025.
  - b: the statutory auditor change is a rotation.
  - c: promoter 73.43%, pledge 0%.
  - d: Q2 FY27 SUE +0.16 → **quintile 3** (event 29-Oct-2026).
  - e: solvency **not red**. S3 and S4 fired; ICR 5.89x.
- Prereg sha256 d54a7380…c2c2, commit daad3aa (before the draw). Walk log in commit b4e5bfd.

**Comparability (L53):** Note 51 is the reason comparability needs care.
- FY26 interim results showed CHPL (Australia) and IMPCO (Mexico) as *discontinued*, with prior periods restated. The divestment was rolled back on 28-Jan-2026 and the annual accounts re-consolidate them, so FY26 vs FY25 in the AR is like-for-like.
- **Quarterly numbers published during FY26 are not**: Q1–Q3 FY26 press releases used the discontinued-operations split.
- Screener's quarterly history follows the later restatement. Where a FY26 quarter is quoted below, the basis is [SCR].
- No mergers, no share issue. Two buybacks `[AR25; AR26 Note 14.5]`: **FY24 Rs 199.80 cr at Rs 2,000** (10 lakh shares, ~1.4%) and **FY25 Rs 71.40 cr at Rs 2,500** (2,85,600 shares, 0.41%, completed by 18-Sep-2024). Buyback tax was 46.14 + 16.53. Per-share series are comparable once the ~1.8% share-count change is allowed for.

## 0b. Rule zero: edge before depth
**Sector sensitivity:** a Consumer Durables row exists. It had no evidence from our own dives, so this dive adds `[E: SYMPHONY]`: summer heat and its timing, Chinese/imported components,
channel inventory, and A&P intensity.
Macro (`research_notes/Macro/snapshot_2026-11.md`, memdb event 04-Dec):
- USD/INR 92.49 (25-Nov-2026).
- CPI 6.09% (Oct-2026).
- **Repo 6.00% after +50 bp on 04-Dec-2026.**
- Nifty 50 P/E 21.03 (25-Nov-2026).
- 10-yr G-sec 7.16%.
Rates matter little here: the company has net cash, and its borrowings of 23 cr at Sep-2026 are Australian working-capital lines. The weak INR raises the cost of imported components and of BISP products made in China.

1. **What the market knows.** Symphony is the air-cooler leader. It ran ~540x in 2009–18 [memdb case_study], then de-rated as EPS stayed flat at Rs 13–31 for a decade, and its 2016 Australian
   acquisition (Climate Technologies) bled.
   - Price path: Rs 2,147.55 on 11-Jan-2018 (10-yr high) → Rs 1,114.9 (Jul-2025) → Rs 957.75 (10-Feb-2026, 1-yr high) → Rs 485.5 (26-Oct-2026, 1-yr low) → Rs 523.95 [YH].
   - FY26: a mild summer and an Australian clean-up gave a reported loss of −141.
   - Consensus (L47; [YH] 04-Dec-2026): FY27 EPS **20.2** (4 analysts, 17.6–22.7) and FY28 **27.1** (6 analysts) → forward P/E 25.9x / 19.3x. The basis (adjusted or reported) is unknown.
   - Institutions left: FII 6.78% (Dec-2024) → 2.20% (Sep-2026) [SCR].
2. **The variable that matters:** the **India summer business's through-weather EBIT**. It is ~half of revenue but most of the profit:
   - Q2 FY27: BISP ("Beyond India Summer Products") was 51% of TTM consolidated revenue at a "high single digit" EBITDA margin `[Q2MR]`. So the India residential cooler business is ~Rs 600 cr of revenue at ~18% EBITDA [EST].
   - The test is whether the BISP half (Australia, Mexico, China, US, corporate coolers, and now ACs/fans/purifiers) adds value or only revenue.
   - Each 1 pp of consolidated EBITDA margin on ~Rs 1,300 cr ≈ Rs 13 cr ≈ **Rs 1.4/share EPS** after tax.
3. **Layers:** L2 (three EPS views), L3 (ROIIC of the acquisitions vs the core), L5 (dissent vote → capital to Australia), and L8.
   Honest limit: we have no edge on weather. Any edge is in pricing the core franchise apart from the BISP drag, and in reading management's track record on overseas promises (§8).

---

## 1. S2 checklist (disqualifiers v3; every rule dated)
| Rule | Status | Evidence (source, date) |
|---|---|---|
| H1a fake cash | **pass** | Treasury: Mar-2026 investments 154 non-current + 113 current, cash 49, vs borrowings 144 `[AR26 p.100]`. Sep-2026: investments 159 + 293, cash 30, vs borrowings 23 `[Q2R]`; the company states treasury Rs 468 cr. Segment "corporate funds" income 33.36 on 268.30 (12%) `[AR26 segment note]` |
| H1b implausible economics | **pass** | OPM 11–28% over FY17–26 moves with summer and Australia `[SCR]`. Standalone OPM 15–32% |
| H1c unverifiable profits | **pass** | Audited (B S R & Co. LLP, FRN 101248W/W-100022). KAMs: goodwill impairment (consolidated) and revenue (standalone). **Audit-trail (edit-log) exception** in both reports `[AR26]`. No credit rating found [unverified]: no rated debt |
| H2 auditor | **pass** | Statutory auditor rotation Deloitte → BSR (selection check b). Opinion unmodified; no EoM found in the text [unverified: read in text extraction only] |
| H3 rating | **n/a** | No rated borrowings |
| H4 pump | **pass** | Main board; 6-month median ADV Rs 3.38 cr; 1-yr volatility 33.2% `[YH]` |
| H5 RPT leakage | **pass** | Elephant Design consultancy 0.15 cr; KMP short-term pay 4.85 cr; the CMD waived 9 months' salary `[AR26]` |
| Exit triggers | **none** | Results on time (Q2 FY27 29-Oct-2026) |
| G pledge | **clear** | Promoter 73.43%, 0% pledged (NSE pledge API, 04-Dec-2026). The founder gifts ~3.43 lakh shares (0.5%) to employees' families over 4 years `[NSE ann 07-Sep-2026]` |
| G accounting trouble | **watch** | Discontinued-ops restatement then roll-back (Note 51). Audit-trail exception. DTA write-down 44.32. Two-year impairment chain on the same CGU (Note 39: FY25 test assumed **20–45%** annual growth for Australia; FY26 assumed 6–9%) |
| G dilution | **clear** | No issue. Buybacks FY24 (Rs 2,000) and FY25 (Rs 2,500): ~Rs 334 cr incl. tax returned at **3.8–4.8x today's price** (capital-allocation note, §6) |
| G solvency | **watch (S3, S4 fired; not red)** | solvency_screen FY26: S3 (short-term debt vs cash + ½ CFO, CFO −81) and S4 (CFO < 0) fired. ICR 5.89x. S5 (India) needs ≥2 of S1/S2/S4 → not red. The US S5 definition would fire. FY26 CFO −81, FCF −96 `[SCR]`: inventory days 193 after a mild summer |
| Q CFO/PAT | **watch** | 10-yr CFO/EBITDA ≥ 78% except FY22 (58%) and FY26 (−26%) `[SCR]`. FY26 is a weather/inventory year, reversed by Sep-2026 (inventory 312 → 218) `[Q2R]` |
| Q other income | **watch** | TTM other income ≈ 38 = **24%** of PBT before exceptionals (~158) [EST from SCR quarters]. FY26: 60.77 on PBT pre-exceptional 148.27 (41%) `[AR26 p.100]`. Treasury is real money but must be valued apart (L44) |

**Survival / both-flags (L39), period stated (L64).**
- Pledge 0. ICR FY26 5.89x (solvency_screen, FY). TTM ICR ≈ 10x (EBIT ex other income 133 / finance 13) [EST]. No flip.
- Net cash: **~178 at Mar-2026 vs ~459 at Sep-2026** (seasonal inventory cycle, L45) → average **~320** is used in the worksheet.
- Survival is not the question here. The question is whether the cash keeps going to Australia.

**Stage-3 signals.** PEAD: SUE +0.16 → **quintile 3** (29-Oct-2026), not in the avoid window. Credibility: hand ledger, §8.

---

## 2. Map (L1)
- **What it sells.** Air coolers: residential (India, Symphony brand) and industrial/commercial (central-air coolers), mostly **outsourced manufacturing** (asset-light; standalone
  fixed assets are small). Overseas subsidiaries:
  - **Climate Holdings / Climate Technologies (CTPL, Australia):** Bonaire, Celair, Coolair; evaporative coolers, ducted heating and cooling. Acquired 2016.
  - **IMPCO (Mexico):** coolers, ~2009.
  - **GSK (Guangdong Symphony Keruilai, China):** coolers and R&D; exports.
  - **Bonaire USA (BUSA):** bought from CTPL in Jun-2026.
  - New in Q3 FY27: **room ACs, BLDC ceiling fans, air purifiers** in India, with an asset-light, "zero capex" model `[Q2MR; TR Oct-26 p.6]`.
- **Geography** `[AR26 segment note; Q2R]`:

| | FY24 | FY25 | FY26 | H1 FY27 |
|---|---|---|---|---|
| India revenue | 731.71 | 1,065.23 | 683.81 | 392 |
| India PBIT (incl. treasury income) | 190.02 | 300.29 | 153.62 | 66 |
| ≈ India operating PBIT ex treasury [EST] | ~150 | ~260 | ~120 | ~50 |
| Rest of world revenue | 424.36 | 510.47 | 446.63 | 261 |
| Rest of world PBIT | 1.35 | 35.12 | 11.07 | 20 |

  - So **~90–95% of operating profit comes from India**, which is ~60% of revenue.
  - Australia's non-current assets fell 222.74 → 46.05 in FY26 after the impairments.
- **Business segments** `[AR26]`: air cooling capital employed 271.07 (FY25 315.82), PBIT before exceptionals 131.33 (FY25 295.18) → **48% pre-tax on segment capital (FY25 93%)**.
  Corporate funds 268.30 earning 33.36 (12%).
- **Subsidiary results FY26** `[AR26 Note 44]`:
  - CTPL −77.36, CHPL −44.62 (Australia total ≈ −122 incl. impairment effects at subsidiary level).
  - GSK China +47.88: includes the Rs 43.5 cr IPR sale to IMPCO, an *intra-group* gain `[NSE ann 12-Apr-2025]`.
  - IMPCO +6.39, BUSA +7.83.
- **Seasonality.** Residential coolers sell in the Indian summer (Mar–Jun), with channel fill in Oct–Feb.
  - Q4 and Q1 carry the year: Mar-quarter sales 332 / 488 / 338 and Jun-quarter sales 393 / 251 / 378 over FY24–FY26/27 [SCR].
  - Australia's season is the southern summer (Oct–Feb), which is why BISP is "beyond India summer".
- **Government inputs (L40 table).**

| Input | Who sets it | Status 04-Dec-2026 | Effect |
|---|---|---|---|
| BIS / QCO on room ACs, fans, components | BIS / DPIIT | applies to the new categories (sourced, not made) [S] | supplier approval; import substitution |
| Import duties on compressors / components, China sourcing | Finance Ministry | context [S] | BISP and AC sourcing cost; weak INR (92.49) |
| GST rate on coolers / ACs (GST 2.0) | GST Council | not verified this session | price point vs fans and ACs |
| Energy-labelling (BEE) for coolers, fans, ACs | BEE | star-label rules apply to ACs and fans [S] | product redesign cycles |
| Labour codes | Union | 1.40 one-off charge FY26 `[AR26 Note 43]` | small |
| Weather (IMD summer forecast) | — (exogenous) | summer 2027 forecast not yet out | the single biggest swing factor |

## 3. Financials re-derived (L2) `[AR26 p.100; SCR; Q2R]`
| FY | Sales | OPM | EPS (rep.) | ROCE | Year-end P/E |
|---|---|---|---|---|---|
| FY17 | 764 | 26% | 23.77 | 58% | 64.3 |
| FY18 | 798 | 28% | 27.52 | 46% | 65.1 |
| FY19 | 844 | 16% | 13.19 | 22% | 105.9 |
| FY20 | 1,103 | 19% | 25.94 | 29% | 30.0 |
| FY21 | 900 | 16% | 15.34 | 16% | 82.5 |
| FY22 | 1,039 | 16% | 17.20 | 17% | 63.8 |
| FY23 | 1,188 | 12% | 16.64 | 15% | 60.9 |
| FY24 | 1,156 | 15% | 21.48 | 19% | 39.5 |
| FY25 | 1,576 | 20% | 30.94 | 37% | 36.2 |
| FY26 | 1,130 | 11% | −20.54 | 21% | n/m |
| TTM (Sep-26) | 1,224 | 13% | −19.67 | — | n/m |

Notes on the table:
- Year-end P/E = [YH] FY-end close / [SCR] reported EPS.
- Revenue CAGR FY17→FY26 is **4.4%**; EPS growth over FY17→FY25, the best year, is 3.3% a year.
- FCF FY17–FY26 [SCR]: 88, 108, 131, 140, 73, 48, 114, 156, 237, −96. Cumulative ~999, against cumulative reported PAT of ~1,180 [EST].

**FY26 bridge** `[AR26 p.100; Note 43]`:
- Revenue 1,130.44 + other income 60.77.
- Costs: purchases of stock-in-trade 485.77, materials 109.23, inventory change ~−3.3 [derived], employees 136.11, A&P 88.19, other 190.84, finance 16.42, D&A 19.71.
- → PBT before exceptionals 148.27 (FY25 325.58).
- Exceptionals 207.51:
  - goodwill impairment, Climate Holdings: 173.09
  - PPE/intangibles impairment: 35.47
  - Salisbury plant closure: severance 3.75, asset loss 2.30
  - labour code: 1.40
  - Pathways recovery: −8.50
- Tax 81.81, including a 44.32 DTA write-down → **PAT −141.05**.
- Gross margin ≈ **47.7%** [derived].

**Three EPS views (L44, L68), TTM Oct-2025 → Sep-2026 [EST from SCR quarters + Q2R]:**
| View | EPS | P/E at 523.95 | How |
|---|---|---|---|
| Trailing reported | −19.67 | n/m | [SCR] |
| Adjusted (ex exceptionals, ex DTA write-down) | ~17.2 | **~30x** | PBT pre-exceptionals ~158, tax ~25% |
| Core (ex other income, after interest) | ~13.1 | **~40x** | EBIT ex OI 133 − finance 13 → 120 × 0.75 / 6.867 |
| Normalised, incl. treasury (L38/L68) | **23.5** | **22.3x** | revenue 1,350 × OPM 15.5% (10-yr median ~16%) = EBITDA 209; − D&A 22 + OI 35 − finance 10 = PBT 212; tax 24% → 161 |
| Normalised, ex treasury | 19.6 | 26.7x (ex net cash ~320 = Rs 46.6/share → **~24x** on the operating price of ~477) | same, OI removed |
| 10-yr average adjusted EPS (FY17–FY26) | ~20.8 | ~25x | [SCR] reported, FY25/FY26 exceptionals added back |
| Consensus FY27 / FY28 | 20.2 / 27.1 | 25.9x / 19.3x | [YH] |

- **One-off ahead (L44):** Bodakdev land sold for Rs 27 cr against a book value of 5.68 (board 30-Oct-2026; deed ~06-Nov-2026) `[NSE ann; AR26 Note 42]`.
  This is a **~Rs 21.3 cr pre-tax gain in Q3 FY27**, which must be stripped from any "core" Q3. The FY25 fair value was 29.94.
- **Q2 FY27** `[Q2R; Q2MR]`:
  - Revenue 275 (+31% y/y vs 210 [SCR]). Other income 3, PBT before exceptionals 32, exceptional +6 (gain), PAT 24, EPS 3.56.
  - H1: revenue 653, PAT 64, EPS 9.33.
  - Consolidated EBITDA 36 (13.0%). Standalone revenue 170, EBITDA 30 (17.5%), gross margin 45.9% (−2.3 pp y/y).
- **Balance sheet Sep-2026** `[Q2R]`: equity 566, inventory 218, investments 452, cash 30, borrowings 23. Book per share **Rs 82.4** → P/B 6.4x.

## 4. Unit economics, capex and acquisitions (L3) — ROIIC and payback two ways (L42)
- **The core is a capital-light toll on Indian summer.** The air-cooling segment earned PBIT 131–295 on capital employed of 271–316 (FY25–FY26 pre-tax 48–93%) `[AR26]`.
  - Purchase of PPE was 18.95 in FY26 (23.19 in FY25) `[AR26 cash flow]`, i.e. capex ≈ D&A. Growth needs working capital (inventory days 129–193), not plants.
- **The acquisitions destroyed capital (payback two ways):**
  - (a) Accounting: the standalone investment in CHPL was impaired 50.15 (FY25) + **298** (FY26) `[AR26 standalone; AR25]`. The consolidated group wrote off goodwill 173.09 + PPE/intangibles 35.47 in FY26.
  - (b) Cash: on top of that, **A$25m (~Rs 165 cr) was put into CHPL on 27-Mar-2026**, to prepay the A$20m acquisition loan plus A$5m of working capital `[NSE ann 27-Mar-2026]`.
    **A$7.6m (~Rs 52 cr) followed on 04-Jun-2026**, for BUSA (Rs 30 cr) and IPRs (Rs 22 cr), and CTPL used all of it to repay its working-capital debt (to ~A$5.5m) `[NSE ann 04-Jun-2026]`.
  - CTPL lost ~Rs 60 cr over the 2 years to FY26 (Rs 33 cr in FY26) `[Q4MR]`. Australia's PBIT contribution has been ≤ 0 for most of the decade.
  - **ROIIC on overseas capital ≈ negative** over 10 years. IMPCO and GSK are profitable, but small (+6 / +48 in FY26, the latter inflated by an intra-group IPR sale).
- **Group ROIIC FY17→FY25** (best to best): incremental NOPAT ~+50 [EST] on incremental capital (equity + debt − treasury) of ~+150 → ~33%. FY17→FY26 is negative.
  Through-cycle group ROCE is 15–58% (median ~22%) `[SCR]`, well above a 12.5% CoE. **The core clears the hurdle easily; the question is reinvestment.**
- **New categories (ACs, BLDC fans, purifiers):** these launched into mature, crowded categories (Voltas, Daikin, LG, Blue Star in ACs; Crompton, Havells, Atomberg in BLDC fans) with outsourced
  products and "no launch-quarter spend" `[news 04-Nov-2026, unverified; TR Oct-26]`. Unit economics are unknown. The prior is low-margin BISP-like revenue.

## 5. Cost drivers (L4), ranked (FY26 consolidated, % of revenue 1,130.44)
| Rank | Cost | ₹ cr | % rev | Driver | Pass-through |
|---|---|---|---|---|---|
| 1 | Purchased finished goods (stock-in-trade) | 485.77 | 43.0% | Contract-manufacturer prices (plastics/ABS, motors, pumps), China sourcing for BISP, **INR** | Price increases taken from 1-Jul-2026 ("entire" increase promised, `[TR May-26 p.11]`), but standalone gross margin fell 2.3 pp in Q2 `[Q2MR]` → partial |
| 2 | Other expenses (freight, warranty, royalty, commissions) | 190.84 | 16.9% | Volume, fuel | partial |
| 3 | Employees | 136.11 | 12.0% | Australia/US headcount; Salisbury closure cut it in FY26–27 | n/a |
| 4 | Materials (own manufacturing: Australia, Mexico, China) | 109.23 | 9.7% | Metals, plastics | partial |
| 5 | Advertising & promotion | 88.19 | **7.8%** | Brand spend before summer | management target 4.5–5% `[TR Feb-23 p.16]` was missed (FY25 6.3%, FY26 7.8%) |
| 6 | D&A / finance | 19.71 / 16.42 | 1.7% / 1.5% | small; finance falls with Australian debt repaid | — |

### 5b. Weather / trade calendar (L45)
| When | What | Effect |
|---|---|---|
| Oct–Feb (Q3–Q4) | Channel fill for the Indian summer; Australian summer sales | inventory and receivables peak by Mar (net cash trough: ~178 at Mar-2026 vs ~459 at Sep-2026) |
| Mar–Jun (Q4–Q1) | Indian summer: liquidation by dealers | a hot, early summer brings repeat orders; a mild or wet one (FY26: summer 2025) brings a loss of operating leverage and high dealer stock |
| Apr (IMD) | IMD summer outlook | first read on Q4–Q1 |
| Jul–Sep (Q2) | Off-season; the smallest quarter | Q2 PAT 17–56 over 3 years [SCR] |
| 1-Jul-2026 | Price increase | partial pass-through so far |
| Q3 FY27 | New categories launch; Bodakdev land gain (~21.3) | one-off in Q3 |

## 6. Governance, ownership, related parties (L5)
### 6.1 Capital to Australia after a dissent vote (L42) `[NSE ann; AGM scrutiniser reports 01-Aug-2025, 04-Aug-2026]`
- **AGM 2025:** the special resolution raising the s.186 limit (loans, guarantees, investments) passed with 40,91,776 votes against out of 6,22,68,144, which is **6.57% headline**.
  - The promoter's ~5.04 cr votes were all for. **Net of promoter votes, 34.5% of the other votes were against**; institutions voted 43.35% against.
- What the raised limit funded:
  - **27-Mar-2026:** A$25m (~Rs 165 cr) into CHPL, to prepay the A$20m acquisition loan and add A$5m of working capital.
  - **15-May-2026:** the board "balance sheet reset" (impairments 215 + DTA 44) and "no further capital allocation" to Australia. *At the same meeting* it approved buying BUSA and IPRs from CTPL.
  - **04-Jun-2026:** A$7.6m (~Rs 52 cr) paid; CTPL used all of it to cut its working-capital debt to ~A$5.5m.
- On a consolidated view these moves are cash reshuffles that repaid external debt. For minorities they mean the standalone company's cash keeps backing a subsidiary that has lost money for a decade:
  - the standalone CHPL investment was impaired 50.15 (FY25) + 298 (FY26);
  - the divestment was explored on 12-Apr-2025 and rolled back on 28-Jan-2026 (Note 51).
- **AGM 2026** (04-Aug-2026): about 0 dissent on every item. That includes the appointment of Jonaki Bakeri (promoter relative), where the promoter voted although marked "not interested".
- **Capital-return timing:** buybacks of Rs 199.80 cr at Rs 2,000 (FY24) and Rs 71.40 cr at Rs 2,500 (FY25) + tax 62.67. That is ~Rs 334 cr returned at **3.8–4.8x today's price**.
  Dividends are steady (FY25 total payout Rs 178 cr = 84% of profit incl. buyback [TR May-25]).

### 6.2 Board, management, pay `[AR26]`
- CMD Achal Bakeri waived 9 months of salary in FY26 (paid Rs 9.09 lakh). ED & Group CFO Nrupesh Shah Rs 168.81 lakh.
- Group CEO Amit Kumar: Rs 316.72 lakh; **resigned effective 27-Mar-2026**, in the restructuring year.
- Median employee Rs 10.44 lakh; 479 permanent employees (standalone). KMP short-term pay 4.85 cr. Pay is not a flag here.
- Founder gift: ~3.43 lakh shares (0.5%) to employees' families over 4 years `[NSE ann 07-Sep-2026]`. Unusual and pro-staff; not dilutive.

### 6.3 Related parties, legal tails, other items
- Related parties: Elephant Design consultancy Rs 0.15 cr. Otherwise intra-group only (GSK loans, now Rs 4 cr; BUSA/IPR purchase).
- Regulatory: NSE fine of Rs 5,000 for a late RPT disclosure, waived 11-Mar-2026. PIT code violation by a relative of a designated person (Feb-2025, disclosed).
  Tax orders: GST/CE Daman (Nov-2025, under challenge), Bihar VAT, GST UP order (23-Apr-2026). All small in what we read.
- NCLT: the company's own Sharepro-era register-rectification petition, dismissed 04-Dec-2025 (selection check a).
- Audit-trail (edit-log) exception in both auditor reports. The KAM on goodwill: the auditor "compared the previous forecast to actual results".
  That previous forecast (FY25 test: 20–45% annual growth for Australia) was the one that failed.

### 6.4 News (run 05-Dec-2026, `tools/news/news.py --tickers SYMPHONY`; SYMPHONY added to `watchlist.csv`) and L50 verification
- The default run returned 98 items, **all name collisions** (orchestras).
- The watchlist name was tightened to "Symphony Ltd". A targeted 365-day Google News query through the tool's own `fetch`/`gnews_url` gave the items below.

| Date | Item | Verified? |
|---|---|---|
| 18-May-2026 | "Symphony shares fall most in 15 months after weather-led softness leads to Q4 loss" (CNBC TV18) | **yes**: Q4 FY26 PAT −218 [SCR]; impairments `[AR26 Note 43]` |
| 04-Aug-2026 | "Q1 profit slips 5% to Rs 40 cr" | **yes**: 40 vs 42 [SCR] |
| 07/08-Sep-2026 | Entry into room ACs, BLDC fans, air purifiers; shares +9–13% | **yes**: Q2MR and TR Oct-26 p.6 (launch in the Dec-2026 quarter; zero capex for ACs/fans) |
| 29-Oct-2026 | "Q2 FY27: overseas units lift consolidated revenue 31%" (BusinessLine) | partly: revenue 275 vs 210 = +31% [SCR]; the attribution to overseas is plausible (RoW Q2 114) but the Q2 FY26 RoW figure was not checked |
| 28-Jan-2026 | "Q3 profit dips 39%" (CNBC TV18) | **not reconciled**: [SCR] Q3 FY26 19 vs Q3 FY25 −10. Probably on the then discontinued-ops basis (Note 51, L53) |
| 09-Sep-2026 | "Downgraded to Strong Sell" (MarketsMojo) | noise (algorithmic rating) |

## 7. Override table (L7)
| Date | Flag | Decision | Why |
|---|---|---|---|
| 04-Dec-2026 | L61 order | broken (deviation) | Pi down; cloud-only; no agy job queued |
| 04-Dec-2026 | Survival core-asset threat | not set | no licence, lease or administered price is a core asset |
| 04-Dec-2026 | Both-flags (L39) | not triggered | pledge 0; ICR 5.89x FY / ~10x TTM; net cash |
| 04-Dec-2026 | L44 core EPS | done | adjusted 30x, core 40x, normalised 22.3x; Q3 FY27 land gain flagged |
| 04-Dec-2026 | L68 basis | both normalised | no basis warning |
| 04-Dec-2026 | L45 seasonal balance sheet | average net cash ~320 | Mar ~178 vs Sep ~459 |
| 05-Dec-2026 | Credibility | descriptive only (L71) | 0.37 (n=19), no peer median |

## 8. Promise credibility: **0.37 strict (7/19 resolved; 0.53 with partly as half); descriptive only (L71)**
The full ledger is `SYMPHONY_promises/` (29 rows, 15 transcripts + 2 filings, every quote page-matched).
- **Australia / overseas turnaround: 0 of 5 kept.** The statements ran from "witness in the next two years" (Feb-2023) to "entire turnaround in 12 months or maybe less" (Aug-2024) to "a matter of time" (Nov-2024).
  Then came the sale process, the rollback, impairments, and "no further capital".
- **Everything else:** 7 delivered, 6 partly, 1 missed (A&P back to 4.5–5%).
- **Open:** H2 FY27 standalone margin above 14.4%, zero capex for ACs/fans, no new Australia capital, India double-digit CAGR.
- Card use: none as a signal. The working rule for reading this management is to put zero weight on overseas promises.

## 9. agy comparison (L61 scoring): NOT DONE (deviation)
The Pi was down and no agy job was queued. If the user wants a second opinion later, it will be non-blind (this file exists). P(3x) is recorded below, before any calls.

## 10. Valuation, card and forward calls (L8)
**Worksheet** (`tools/valuation/live/SYMPHONY_worksheet.md`, **v1.4**):
- Inputs: normalised start (revenue 1,350, OPM 15.5% → NOPAT 10.5%, EPS 23.5 incl. treasury 3.8/share); average net cash 320 (L45); land proceeds 20 as non-operating.
- `eps_path` years 1–2: 21/24 base, 15/16 bear, 25/30 bull. No capex step (zero-capex model). Both bases "normalised" → no basis warning.
- Scenarios (written before running): bear 35% / base 45% / bull 17% / blow-up 3% (×0.4).
- Results:
  - base IRR **8.3%** vs CoE 12.5%;
  - the margin needed by year 10 for the price is **26.6% NOPAT** (base 10.5%);
  - scenario 5-yr multiples: bear **0.68x** / base **1.67x** / bull **3.05x**;
  - **EV 1.52x** (EV CAGR 8.7%); P(≥2x) 28%, **P(≥3x) 10%**, P(≤0.5x) 9%, P(blow-up) 3%;
  - probability-weighted DCF Rs 254 (−52%).
- **Exit-multiple gap fired:** the exit P/Es used (18/28/38) are 1.5–2.7x the DCF-consistent P/Es (12–14). At DCF exits EV is 0.75x; at the own median P/E (63.8, the glory years) it is 3.32x.
  The answer is mostly a bet on what the market will pay for the brand.

**Our P(3x in 5 yrs), recorded before any calls:** **9%** (worksheet 10%; judgement 7–10%) vs the **21.3%** class base rate (`thesis:forecast:CLAUDE:SYMPHONY:p3x-5y-2026-12`).
A 3x needs ~Rs 1,570 in 2031. That means EPS ~41 at 38x or ~55 at 28x; the best year so far was EPS 30.94 (FY25, a record summer).

**Card** (`tools/decision/live/SYMPHONY_card.md`, **card v1.5**, code unchanged, run without `--with-worksheet`): **size 0**.
- EV **1.53x anchored (raw 1.52x)** vs hurdle **1.76x**.
- Gates: S2 7/7 pass; PEAD Q3 clear; survival clear (FY 5.89x); 6 soft flags; credibility descriptive.
- Tails vs class:
  - P(≥3x) 10% vs 21.3% (0.49x);
  - P(≤0.5x) 9% vs 11.3% (anchored 10.1%);
  - P(blow-up) 3% vs 15.4% (anchored 9.2%).
- **13 of 13 live cards are size 0.** This one is the closest yet to the hurdle among non-cyclicals, but it still fails. The core franchise is excellent (48–93% pre-tax on segment capital), but growth is ~4–7%, and at a 12.5% CoE that is worth ~12–13x.
  The price (22x normalised) relies on the market's brand multiple persisting.

**Forward calls** (live; tags paper-call, deepdive-generated, live, india, sector-consumer-durables; specs appended to `tools/scoreboard/specs.json`).
Starting price = **latest available close 04-Dec-2026, Rs 523.95** (Nifty 500 24,066.25 the same day) [BHAV; YH].

| id (thesis:paper-call:SYMPHONY:…) | Claim | P | Base | Base reasoning | Resolver |
|---|---|---|---|---|---|
| q3fy27-net-profit-35cr-plus | Q3 FY27 consolidated PAT ≥ ₹35 cr (reported, incl. land gain) | 0.60 | 0.33 | last 4 quarters 19 / −218 / 40 / 24 → 1/4 → Laplace 2/6 | india_fin structured |
| fy27-net-profit-140cr-plus | FY27 consolidated PAT ≥ ₹140 cr (= consensus EPS 20.2) | 0.45 | 0.50 | coin flip around consensus | india_fin structured |
| fy28-net-profit-186cr-plus | FY28 consolidated PAT ≥ ₹186 cr (= consensus EPS 27.1) | 0.35 | 0.50 | coin flip around consensus | india_fin structured |
| beats-nifty500-to-sep27 | Total return beats Nifty 500, 04-Dec-2026 → 30-Sep-2027 | 0.45 | 0.50 | coin flip | price_relative structured |
| h2fy27-standalone-ebitda-margin-above-14p4 | H2 FY27 standalone EBITDA margin > 14.4% (management, TR Oct-26 p.13) | 0.55 | 0.50 | coin flip | doc_scan assisted |
| australia-new-capital-by-sep27 | New equity/loan/guarantee/asset purchase > ₹10 cr to Australian subs disclosed by 30-Sep-2027 | 0.30 | 0.60 | 2 flows in 15 months to Jun-2026 [EST] | doc_scan assisted |
| card 5y-ge3x / le0p5x / blowup | from the card | 0.10 / 0.09 / 0.03 | 0.213 / 0.113 / 0.154 | class base rates | human |

Reasoning per call:
- **Q3:** reported Q3 includes ~16.5 cr of land gain after tax, plus summer channel fill.
- **FY27:** needs Q4 ≥ ~36 after Q3 ~40; a bit below consensus odds given the track record.
- **FY28 ≥ 186:** only the record summer of FY25 cleared it in 10 years.
- **Australia:** the board said no, but its last "no" came with a Rs 52 cr purchase at the same meeting.

## 11. What this run taught the method (lesson candidates)
1. **Dissent → use (→ L72).** A resolution with heavy minority dissent net of promoter votes (34.5% here, vs 6.57% headline) told us where the money would go: the raised s.186 limit funded ~Rs 217 cr into Australia within 10 months. Add a dated "is it used within 12 months?" call to any ≥25% net-dissent approval.
2. **Weather businesses need three EPS views plus a seasonal balance sheet.** Reported TTM is a loss, adjusted is 30x, normalised is 22x; net cash swings from 178 to 459 within the year. Value from a normal-season year (L38/L68/L45), as with cyclicals.
3. **Separate the profit engine from the revenue engine.** BISP is 51% of revenue but a small share of profit. Group margins hide a ~18% EBITDA India franchise and a ~8% rest.
4. **A great core still fails the hurdle at ~4–7% growth.** This is the first non-cyclical in a while where through-cycle ROIC ≫ CoE, and EV is still below 1.76x. A high-ROIC/low-growth business is worth ~12–15x at our CoE, so most of the gap is the brand-multiple bet (exit-gap warning fired).
5. **News name collisions:** a one-word company name ("Symphony") gives 98/98 noise. The watchlist name needs the legal suffix plus product aliases; the daily run would otherwise miss real items.
6. **NSE from the cloud worked** with the repo's unchanged tools (plain UA), so this dive needed no BSE fallback, unlike dd12.

## 12. Open items
- Q2 FY26 rest-of-world revenue (to check the "overseas lifted revenue" news); Q3 FY26 "−39%" basis.
- GSK's last Rs 4 cr (due ~Nov-2026); whether the 7.7 cr loan impairment was reversed.
- Peer multiples (Crompton, V-Guard, Orient Electric, Bajaj Electricals, Voltas) on normalised EPS. Not fetched; the exit P/Es rest on own history.
- IMD summer-2027 outlook (Apr-2027) → Q4 FY27 / Q1 FY28 calls.
- Auditor's report read in text extraction only: an EoM was not found, but confirm on the page images.
- Consensus basis (adjusted vs reported).

## Sources
- NSE corporate archive (https://nsearchives.nseindia.in/corporate/ + file), fetched only through `tools/nse_fetch.py`:
  - AR FY26 `AR_29742_SYMPHONY_2025_2026_A_4453216_11072026142456.pdf`; AR FY25 `AR_26806_SYMPHONY_2024_2025_A_09072025142443.pdf`;
  - transcripts `SYMPHONY_*_Transcript_*.pdf` (20; list in `SYMPHONY_selection/nse_checks/SYMPHONY_tr.json`);
  - filings: board outcomes 12-Apr-2025 (IPR; subsidiary), 15-May-2026 (×2), media releases 15-May-2026, 04-Aug-2026 and 29-Oct-2026, BUSA update 04-Jun-2026, gift of shares 07-Sep-2026, AGM voting results 01-Aug-2025 and 04-Aug-2026, CTPL/WOS loan disclosures, resignation of the WTD 27-Mar-2026, GST UP order 23-Apr-2026, corporate presentation 05-Nov-2026.
- NSE bhavcopy sec_bhavdata_full_04122026.csv (via `tools/detectors/fein_common.http_get`).
- screener.in consolidated and standalone (04-Dec-2026); Yahoo v8 chart and quoteSummary SYMPHONY.NS, ^CRSLDX (04-Dec-2026).
- News: Google News RSS via `tools/news/news.py` functions (05-Dec-2026), verified as in §6.4.
- memdb: `case_study:symphony-2009-2018`, `insight:india-mb-pe70-exit`.
