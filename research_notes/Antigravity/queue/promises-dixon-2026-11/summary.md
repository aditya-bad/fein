# Dixon Technologies (India) Limited — Management Promises Summary (Q3 FY25 – Q2 FY27)

## Overview & Totals

Across the 8 earnings conference call transcripts analyzed (`docs/DIXON_TR_2025-01-24.txt` through `docs/DIXON_TR_2026-11-05.txt`), **279 forward-looking, measurable management promises** were extracted into [`promises.jsonl`](file:///home/aditya/Desktop/money/agy-work/q/jc377c7f138/promises.jsonl).

| # | Call Date | Transcript File (Filing Date) | Quarter | Promises | Management-Sourced | Analyst-Sourced | Publicly Reported (`yes`) | Not Publicly Reported (`no`) | `promises.jsonl` Lines |
|---|-----------|-------------------------------|---------|----------|--------------------|-----------------|---------------------------|------------------------------|------------------------|
| 1 | 2025-01-20 | `docs/DIXON_TR_2025-01-24.txt` (2025-01-24) | Q3 FY25 | **40** | 35 | 5 | 13 | 27 | L1–L40 |
| 2 | 2025-05-20 | `docs/DIXON_TR_2025-05-24.txt` (2025-05-24) | Q4 & FY25 | **30** | 26 | 4 | 7 | 23 | L41–L70 |
| 3 | 2025-07-22 | `docs/DIXON_TR_2025-07-28.txt` (2025-07-28) | Q1 FY26 | **41** | 35 | 6 | 12 | 29 | L71–L111 |
| 4 | 2025-10-17 | `docs/DIXON_TR_2025-10-24.txt` (2025-10-24) | Q2 FY26 | **32** | 29 | 3 | 12 | 20 | L112–L143 |
| 5 | 2026-01-29 | `docs/DIXON_TR_2026-02-03.txt` (2026-02-03) | Q3 FY26 | **35** | 33 | 2 | 8 | 27 | L144–L178 |
| 6 | 2026-05-12 | `docs/DIXON_TR_2026-05-15.txt` (2026-05-15) | Q4 & FY26 | **34** | 28 | 6 | 10 | 24 | L179–L212 |
| 7 | 2026-07-31 | `docs/DIXON_TR_2026-08-05.txt` (2026-08-05) | Q1 FY27 | **27** | 22 | 5 | 4 | 23 | L213–L239 |
| 8 | 2026-10-30 | `docs/DIXON_TR_2026-11-05.txt` (2026-11-05) | Q2 FY27 | **40** | 37 | 3 | 7 | 33 | L240–L279 |
| **Total** | | | **8 Calls** | **279** | **245** | **34** | **73** | **206** | **L1–L279** |

### Methodology & Field Notes
- **`call_date`**: Uses the actual earnings conference call date printed on PAGE 1–2 of each transcript (the filename reflects the BSE/NSE exchange filing date, 3–6 days later).
- **`number_source`**: `"management"` when Atul Lall or Saurabh Gupta first introduced the numeric target, date, or base comparison during that call; `"analyst"` when a participating analyst first stated the number, timeline, or comparison in a question and management confirmed, reaffirmed, or qualified it.
- **`publicly_reported`**:
  - `"yes"` for metrics Dixon publicly reports in quarterly financial statements, investor updates, subsidiary financials, or notes to accounts: consolidated revenue/EBITDA/margin/PAT, reported segment revenue/EBITDA/margin (Mobile & EMS, Consumer Electronics, Home Appliances, Lighting, Telecom & Networking, IT Hardware, Refrigerator revenue, Q Tech subsidiary revenue/margin), consolidated capex, working capital/cash release, and PLI income/receivables (referenced in Note 11 of FY26 accounts, `docs/DIXON_TR_2026-05-15.txt` PAGE 19 L992–L993).
  - `"no"` for operational, project-level, or customer-level metrics not reported as standard public financial disclosures: unit volumes (analysts routinely ask for volumes on calls), customer/brand-level volumes or ASPs, export volume/revenue splits, manufacturing capacities (units or sq ft), project-specific capex, standalone non-reported sub-segment/component margins (e.g., standalone refrigerator, HKC display, telecom/IT standalone margins, per-unit EBITDA), and dated operational/regulatory milestones.
- **Transcript formatting anomaly**: In `docs/DIXON_TR_2025-05-24.txt` PAGE 14 (L665–L683), the transcriber merged Atul Lall's response (`"So see, what we feel is in the current year, we are targeting to do 44 million..."`) into analyst Abhishek Ghosh's turn without a speaker label; these promises (`promises.jsonl` L60–L61) are correctly attributed to `Atul Lall`.
- **Declined/unconfirmed analyst figures (excluded from `promises.jsonl`)**:
  - `docs/DIXON_TR_2025-05-24.txt` PAGE 18 (L838–L852): Girish asked whether historical guidance of `>150 bps` component-led margin expansion still holds; Atul Lall declined to confirm a specific number (`"I don't want to share the specific numbers at this stage"`).
  - `docs/DIXON_TR_2025-10-24.txt` PAGE 10 (L440–L445): Vipraw Srivastava asked whether Dixon maintains `40%-45%` revenue growth guidance; both Saurabh Gupta and Atul Lall rejected it (`"First of all, we never give any guidance. We don't give any guidance."`).

---

## Per-Call Summary & Top 3 Most Important Promises

### 1. Call Date: 2025-01-20 — Q3 FY25 (`docs/DIXON_TR_2025-01-24.txt`)
- **Total Promises**: **40** (`35` management, `5` analyst | `13` publicly reported, `27` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **Mobile Segment Margin Expansion of 100–120 bps Net of PLI**: Over the next 24–36 months (starting H2 FY26), mobile segment margins can expand by 100–120 bps via backward integration even after netting off PLI income — `Saurabh Gupta`, PAGE 19 (L919–L923, L942–L943) [`number_source`: `management`, `publicly_reported`: `yes`, `promises.jsonl` L33–L34].
  2. **Smartphone Volume Scaling to 30M (FY25), 40–45M, and 60M (65%–70% of India Outsourcing)**: Targeting ~30 million smartphones in FY25 (9–10M in Q4 FY25), scaling to 40–45 million and then 60 million, aided by Vivo JV (67% of Vivo India sales, ramping 2H FY26) — `Atul Lall; Saurabh Gupta`, PAGE 8 (L331–L335), PAGE 11 (L515–L522), PAGE 21 (L1028–L1037) [`number_source`: `management`, `publicly_reported`: `no`, `promises.jsonl` L11, L17, L38–L39].
  3. **Display Fab ($2.7B–$3B Capex / $1.7B–$2B Revenue) & Telecom/IT Scaling**: Proposed Gen 8.6 display fab (60,000 substrates/month, $2.7B–$3B capex, $1.7B–$2B revenue, double-digit margins, ~3-year gestation, contingent on ISM 2.0), alongside Telecom closing FY25 at ~INR 3,000 cr and doubling in FY26 and Laptops reaching at least INR 2,500–3,000 cr in FY26 — `Atul Lall; Saurabh Gupta`, PAGE 17–18 (L828–L862), PAGE 20 (L984–L986) [`number_source`: `management`, `publicly_reported`: `no` (display fab) / `yes` (telecom & IT), `promises.jsonl` L26–L27, L29, L37].

### 2. Call Date: 2025-05-20 — Q4 & FY25 (`docs/DIXON_TR_2025-05-24.txt`)
- **Total Promises**: **30** (`26` management, `4` analyst | `7` publicly reported, `23` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **Smartphone Volume Targets of 43–44M (FY26) and 60–65M (FY27 incl. 18–20M Vivo)**: Building 60–65M capacity for FY27 target (including 18–20M from Vivo JV, representing 67% of Vivo's 28–30M India output) after targeting 40–44M (43–44M MD / 40–43M CFO) in FY26, including 10–12M exports — `Atul Lall; Saurabh Gupta`, PAGE 8 (L353–L354), PAGE 10 (L455–L459), PAGE 14 (L666–L668), PAGE 19 (L909–L914) [`number_source`: `management`, `publicly_reported`: `no`, `promises.jsonl` L50, L52, L60, L69].
  2. **Full Mitigation of 0.6% Mobile PLI Margin Expiry in FY27**: Management confirmed confidence in fully mitigating the 0.6%–0.7% PLI margin impact across FY27 through backward integration (ECMS components), scale, and automation — `Atul Lall; Saurabh Gupta`, PAGE 11 (L493–L496), PAGE 19–20 (L929–L944) [`number_source`: `management` (L54) / `analyst` (L70), `publicly_reported`: `yes`, `promises.jsonl` L54, L70].
  3. **IT Hardware Scaling to INR 4,000 Cr & Consolidated Capex of INR 900–1,000 Cr (FY26)**: Targeting INR 1,200–1,500 cr from Chennai laptops in FY26 and ~INR 4,000 cr combined (Dixon IT PLI + Inventec 60:40 JV, operational Q4 FY26) in a couple of years, supported by FY26 consolidated capex of INR 900–1,000 cr — `Atul Lall`, PAGE 12 (L544–L564), PAGE 13 (L588), PAGE 18 (L848–L849) [`number_source`: `management`, `publicly_reported`: `yes`, `promises.jsonl` L55–L56, L58, L67].

### 3. Call Date: 2025-07-22 — Q1 FY26 (`docs/DIXON_TR_2025-07-28.txt`)
- **Total Promises**: **41** (`35` management, `6` analyst | `12` publicly reported, `29` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **Mobile EBITDA Margin Expansion of 120–130 bps in FY27 (Net of PLI) and Higher in FY28**: Even after mobile PLI ends, component backward integration (HKC display modules + Q Tech camera modules) expected to expand mobile margins by 120–130 bps in FY27 (mostly H2 FY27) and further in FY28 — `Saurabh Gupta`, PAGE 16 (L680–L685), PAGE 19 (L821–L832) [`number_source`: `management`, `publicly_reported`: `yes`, `promises.jsonl` L107, L109].
  2. **Q Tech Camera Module Acquisition Scaling to INR 5,000 Cr & 9%–9.5% Margin**: Acquiring 51% of Q Tech India (~INR 400 cr share purchase + ~INR 150 cr primary capex; consolidating from Q3 FY26), ramping to 180–190M modules in 2 years, ~INR 5,000 cr revenue in 4–5 years, and expanding EBITDA margin from 7%–7.5% to 9%–9.5% — `Atul Lall; Saurabh Gupta`, PAGE 4–5 (L151–L158), PAGE 7–8 (L286–L303), PAGE 11 (L459–L461) [`number_source`: `management`, `publicly_reported`: `yes` (revenue/margin) / `no` (volume/capex), `promises.jsonl` L74, L85–L87, L95].
  3. **Mobile Export Surge to INR 7,000 Cr (FY26) & INR 11,000–12,000 Cr + Raised FY26 Capex (INR 1,150–1,200 Cr)**: Mobile exports jumping from INR 1,600 cr to INR 7,000 cr in FY26 and potentially INR 11,000–12,000 cr, alongside total FY26 capex & acquisition outlay of INR 1,150–1,200 cr (INR 750–800 cr for camera/display) and reaffirmation of 42–43M FY26 / 60–65M FY27 smartphone targets — `Atul Lall; Saurabh Gupta`, PAGE 8 (L314–L319), PAGE 12–13 (L516–L530), PAGE 15 (L652–L656) [`number_source`: `management`, `publicly_reported`: `no` (exports) / `yes` (capex), `promises.jsonl` L89, L97, L106].

### 4. Call Date: 2025-10-17 — Q2 FY26 (`docs/DIXON_TR_2025-10-24.txt`)
- **Total Promises**: **32** (`29` management, `3` analyst | `12` publicly reported, `20` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **Reaffirmed INR 1 Lakh Crore Revenue Target at 4.0%–4.5% EBITDA Margin (+70–80 bps) in 3–4 Years**: Confirmed confidence in hitting INR 1 lakh crore (INR 100,000 cr) consolidated sales over the next 3–4 years with EBITDA margins expanding 70–80 bps from ~3.7%–3.8% to 4.0%–4.5% — `Atul Lall; Saurabh Gupta`, PAGE 17–18 (L824–L851) [`number_source`: `analyst` (revenue) / `management` (margin), `publicly_reported`: `yes`, `promises.jsonl` L140–L141].
  2. **INR 3,000 Cr ECMS Components Commitment + HKC ($800M–$900M) & Q Tech (INR 6,000–7,000 Cr) Scale-Up**: Filed ECMS applications committing ~INR 3,000 cr over 3 years; HKC display JV targeting $800M–$900M revenue at mid-to-high teens margins in 2–3 years (60M smartphone Phase 2 capacity), and Q Tech upgraded to INR 6,000–7,000 cr revenue (190–200M modules, sub-10% margin) in 2–3 years — `Atul Lall`, PAGE 4 (L128–L151), PAGE 20 (L967–L974) [`number_source`: `management`, `publicly_reported`: `no` (ECMS/HKC) / `yes` (Q Tech), `promises.jsonl` L112–L114, L142].
  3. **Telecom Targeting $1B & IT Hardware INR 4,000–5,000 Cr (Long-Term $1.5B–$2B) + FY27 Mobile Margin Caution**: Telecom projected at INR 4,800 cr in FY26 and ~$1B in 2 years (entering US microwave radios); IT hardware targeting INR 1,200–1,300 cr in FY26 and INR 4,000–5,000 cr in 2–3 years; acknowledged potential margin pressure for a couple of quarters in FY27 if mobile PLI expires before display ramps — `Atul Lall`, PAGE 8 (L326–L341), PAGE 13 (L593–L600), PAGE 14 (L653–L660), PAGE 16 (L746–L747) [`number_source`: `management` (revenue) / `analyst` (margin pressure), `publicly_reported`: `yes`, `promises.jsonl` L124–L125, L133–L135, L138].

### 5. Call Date: 2026-01-29 — Q3 FY26 (`docs/DIXON_TR_2026-02-03.txt`)
- **Total Promises**: **35** (`33` management, `2` analyst | `8` publicly reported, `27` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **Ex-PLI Mobile Margin Floor of 2.8%–3.2% (Next 12M) & 70%–80% Component Integration by FY28**: Guided 2.8%–3.2% mobile EBITDA margin without PLI (acknowledging 0.5% PLI expiry hit) while ramping 70%–80% component integration by FY28 to more than offset PLI expiry, alongside positive YoY consolidated revenue/EBITDA growth in H1 FY27 — `Atul Lall; Saurabh Gupta`, PAGE 8 (L349–L356), PAGE 10 (L459–L467), PAGE 20 (L985–L993) [`number_source`: `management` (margins/integration) / `analyst` (H1 FY27 growth), `publicly_reported`: `yes` (margins/H1 growth) / `no` (integration %), `promises.jsonl` L157, L159–L160, L177].
  2. **Reaffirmed INR 1 Lakh Crore Long-Term Revenue & Conservative FY28 Volume Base (60–65M Smartphones)**: Reaffirmed commitment to >INR 1 lakh crore revenue in 3–4 years despite memory inflation, and laid out a conservative FY28 base of 60–65M smartphones, 160–170M camera modules, and 40–50M mobile displays (while cutting FY26 implied volume to ~34–34.5M via 7–7.5M Q4 FY26 guidance) — `Atul Lall; Saurabh Gupta`, PAGE 7 (L308), PAGE 11 (L493–L501), PAGE 21 (L1006–L1023) [`number_source`: `management` (volumes) / `analyst` (INR 1L cr), `publicly_reported`: `yes` (INR 1L cr) / `no` (volumes), `promises.jsonl` L156, L161, L178].
  3. **IT Hardware Jump to INR 3,500–4,000 Cr (FY27) & Detailed Component Capex Plan**: Raised FY26 IT hardware to ~INR 1,500 cr and guided INR 3,500–4,000 cr for FY27; Telecom FY26 raised to ~INR 5,200 cr; broke out component capex of INR 1,100–1,200 cr (HKC display), INR 250–300 cr (Q Tech), INR 50 cr (SFP/optical), and INR 50–60 cr (mechanicals) — `Atul Lall; Saurabh Gupta`, PAGE 14 (L646–L647), PAGE 17 (L824–L826), PAGE 19–20 (L940–L959) [`number_source`: `management`, `publicly_reported`: `yes` (IT/Telecom revenue) / `no` (project capex), `promises.jsonl` L167, L172, L174–L176].

### 6. Call Date: 2026-05-12 — Q4 & FY26 (`docs/DIXON_TR_2026-05-15.txt`)
- **Total Promises**: **34** (`28` management, `6` analyst | `10` publicly reported, `24` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **FY27 Consolidated Revenue Target of ~INR 56,000 Cr (+15%–17% YoY, Ex-Vivo) & Higher Absolute Profit**: Despite stating `"usually, I don't give guidance"`, Atul Lall guided ~INR 56,000 cr consolidated revenue in FY27 (15%–17% growth over INR 48,893 cr FY26) on flat ex-Vivo smartphone volumes (~32–33M) plus 12%–15% ASP inflation, with absolute profit rising YoY — `Atul Lall; Saurabh Gupta`, PAGE 8 (L366–L368), PAGE 10 (L440–L441), PAGE 15 (L707–L711, L720–L725) [`number_source`: `management` (revenue/ASP) / `analyst` (absolute profit), `publicly_reported`: `yes`, `promises.jsonl` L195, L200, L206, L208].
  2. **FY27 Margin Pressure (50–70 bps PLI Hit) Followed by +40–50 bps Expansion Over FY26 Post-Components**: Confirmed 50–70 bps PLI expiry impact plus optical ASP dilution in FY27 (per-unit ex-PLI EBITDA intact), followed by 40–50 bps consolidated margin expansion over FY26 once camera & display components deploy (largely FY28), with HKC targeting INR 5,500–6,000 cr at mid-teens margins — `Atul Lall; Saurabh Gupta`, PAGE 10–11 (L471–L483), PAGE 15 (L715–L718), PAGE 18–19 (L872–L915) [`number_source`: `management` (+40–50 bps/HKC rev) / `analyst` (50–70 bps/HKC margin), `publicly_reported`: `yes` (consolidated/mobile) / `no` (HKC), `promises.jsonl` L202, L207, L209–L210].
  3. **Strong Non-Mobile FY27 Targets + Specialty/Industrial EMS Foray (INR 3,000–4,000 Cr)**: Telecom targeting INR 7,500–8,000 cr, IT hardware >INR 4,000 cr (3x YoY), Lighting ~2x to INR 1,700 cr, Q Tech INR 2,500 cr, and a new high-margin Specialty/Industrial EMS vertical (aerospace, defense, auto, medical, industrial) targeting at least a couple of M&A deals in FY27 scaling to INR 3,000–4,000 cr — `Atul Lall`, PAGE 5 (L193–L196), PAGE 9 (L408–L422), PAGE 11 (L498–L508) [`number_source`: `management`, `publicly_reported`: `yes` (Telecom/IT/Lighting/Q Tech) / `no` (Specialty EMS), `promises.jsonl` L186–L187, L191, L199, L203–L204].

### 7. Call Date: 2026-07-31 — Q1 FY27 (`docs/DIXON_TR_2026-08-05.txt`)
- **Total Promises**: **27** (`22` management, `5` analyst | `4` publicly reported, `23` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **Vivo JV PN3 Approval Received — Consolidation from Q3 FY27**: Having received PN3 approval in July 2026, management committed to closing the Vivo JV transaction within 2 months and consolidating Vivo revenues from Q3 FY27 — `Atul Lall`, PAGE 4 (L166–L168), PAGE 13 (L629–L631) [`number_source`: `management`, `publicly_reported`: `no`, `promises.jsonl` L215].
  2. **Mobile PLI 2.0 Export Opportunity of +15–20M Units / INR 18,000–20,000 Cr in 2 Years**: Expects Mobile PLI 2.0 (with anchor customers) to add 15–20 million units and INR 18,000–20,000 cr revenue over the next couple of years (ramping in a couple of quarters), while reaffirming flat ex-Vivo FY27 smartphone volumes (~32–33M, with 20%–25% QoQ growth to 9–9.2M in Q2 FY27) — `Atul Lall`, PAGE 4 (L163–L164), PAGE 9–10 (L403–L414, L452–L455), PAGE 12 (L561–L564) [`number_source`: `management` (PLI 2.0/Q2) / `analyst` (32–33M reaffirmed), `publicly_reported`: `no`, `promises.jsonl` L214, L227–L229, L232].
  3. **No Margin Improvement Expected in Remainder of FY27 (Recovery Deferred to FY28) & Telecom Revised to INR 6,700–7,000 Cr**: Explicitly cautioned against expecting margin improvement during FY27 (restoration deferred to FY28 as HKC display ramps post-Q4 FY27), and revised FY27 Telecom revenue guidance to INR 6,700–7,000 cr (from INR 7,500–8,000 cr in Q4 FY26) — `Atul Lall; Saurabh Gupta`, PAGE 3 (L110–L113), PAGE 18 (L876–L881), PAGE 20 (L986–L989) [`number_source`: `analyst` (no FY27 margin improvement) / `management` (FY28 restoration & Telecom), `publicly_reported`: `yes`, `promises.jsonl` L213, L236, L238].

### 8. Call Date: 2026-10-30 — Q2 FY27 (`docs/DIXON_TR_2026-11-05.txt`)
- **Total Promises**: **40** (`37` management, `3` analyst | `7` publicly reported, `33` not publicly reported)
- **Top 3 Most Important Promises**:
  1. **Major IT Hardware Upgrade — INR 6,000–6,500 Cr (FY27) Scaling to INR 15,000–20,000 Cr (~2 Years, Ex-Servers)**: Upgraded IT PLI 2 capex commitment from INR 250 cr (hybrid) to INR 500 cr (global category); raised FY27 IT hardware revenue to INR 6,000–6,500 cr (1.3–1.4M units), targeting 1.8–2M units in FY28 and INR 15,000–20,000 cr (up to INR 22,000 cr on 3.5–4M units, excluding servers) in a couple of years, with +80–100 bps margin expansion from 2%–2.3% via 25%–30% BOM localization — `Atul Lall; Saurabh Gupta`, PAGE 6 (L266–L268), PAGE 10–11 (L470–L480), PAGE 15 (L692–L700), PAGE 18–19 (L873–L904) [`number_source`: `management`, `publicly_reported`: `yes` (revenue) / `no` (units/capex/margin), `promises.jsonl` L251, L260–L261, L271].
  2. **FY28 Smartphone Target of 55–60M (Incl. Vivo from Q4 FY27) & 80–100 bps Component Margin Expansion**: Guided FY27 ex-Vivo smartphones slightly higher to 33–34M (H2 ~17M matching H1) and FY28 total volumes to 55–60M (including 18–21M Vivo starting Q4 FY27, 6–10M new Indian brand, and >=6–7M Motorola exports); display (INR 1,750–2,100 cr in FY28, INR 6,000–7,000 cr peak) and Q Tech (INR 2,500–3,000 cr in FY28, recovering to 6%–7% margin) together targeted to expand margins by 80–100 bps over 2 years — `Atul Lall; Saurabh Gupta`, PAGE 5 (L196–L197), PAGE 9–10 (L403–L437), PAGE 17–18 (L816–L862) [`number_source`: `management`, `publicly_reported`: `yes` (margin expansion/Q Tech rev) / `no` (volumes/HKC rev), `promises.jsonl` L241, L256–L259, L264, L266, L268–L269].
  3. **Working Capital Release of 80%–85% by March 2027 & Fully Internally Funded Capex (INR 1,200–1,300 Cr/yr)**: Committed to releasing 80%–85% of blocked working capital before March 2027, funding FY27 (INR 1,200 cr) and FY28 (INR 1,200–1,300 cr, incl. INR 350–400 cr for HKC display) capex completely from internal accruals while still generating free cash flow, and stated Dixon will never see revenue degrowth even if memory prices normalize — `Atul Lall; Saurabh Gupta`, PAGE 17 (L794–L796), PAGE 22 (L1036–L1039, L1066–L1075), PAGE 23 (L1101–L1102) [`number_source`: `management`, `publicly_reported`: `yes`, `promises.jsonl` L263, L270, L275, L278].

---

## Reaffirmed / Referred-Back Guidance & "Won't Guide, But..." Statements

The table below consolidates every instance where management explicitly reaffirmed, referred back to, or revised prior guidance (including `"won't guide, but..."` statements), all of which are included in [`promises.jsonl`](file:///home/aditya/Desktop/money/agy-work/q/jc377c7f138/promises.jsonl):

| Call Date | `promises.jsonl` | Speaker | Topic / Reaffirmed Guidance | Verbatim Reference Signal | Page / Line | `number_source` | `publicly_reported` |
|-----------|------------------|---------|-----------------------------|---------------------------|-------------|-----------------|---------------------|
| 2025-01-20 | L14 | Atul Lall | Display module operational in 2–3 quarters | `"we had shared with the stakeholders... going to become operational in the next 2 to 3 quarters"` | PAGE 9 (L401–L404) | `management` | `no` |
| 2025-01-20 | L21 | Atul Lall | IT hardware / laptops 5-year revenue forecast | `"So, we are still maintaining that."` | PAGE 12 (L582–L585) | `analyst` | `yes` |
| 2025-01-20 | L31 | Atul Lall | Display module production by Q2 FY26 | `"We hope to start production by Q2 of the next fiscal."` | PAGE 18 (L872) | `management` | `no` |
| 2025-01-20 | L34 | Saurabh Gupta | Mobile margin expansion 100–120 bps over 24–36M | `"So I've already mentioned that there is a possibility that margin can expand by 100, 120 bps"` | PAGE 19 (L942–L943) | `management` | `yes` |
| 2025-01-20 | L36 | Atul Lall; Saurabh Gupta | Laptop FY26–FY27 earlier guided revenue | `"We maintain those numbers... we at least stick with those numbers that we had guided earlier."` | PAGE 20 (L972–L979) | `analyst` | `yes` |
| 2025-05-20 | L44 | Atul Lall | Amazon Fire TV & LG webOS rollout Q1 FY26 | `"expected to be rolled out by Q1 of current fiscal"` (reaffirmed from Jan 2025) | PAGE 5 (L190–L192) | `management` | `no` |
| 2025-05-20 | L51 | Atul Lall | Vivo JV production pushed from Q2 to Q4 FY26 | Analyst asked if on track for Q2 `"what we mentioned earlier"`; `"taken some part of it in Q4"` | PAGE 9 (L382–L385) | `management` | `no` |
| 2025-05-20 | L64 | Saurabh Gupta | Refrigerator 50% growth & 9.5%–10.5% margin | `"clearly that order book, that growth, that margin profile is clearly sustainable"` | PAGE 15 (L722–L724) | `management` | `no` |
| 2025-05-20 | L65 | Saurabh Gupta | Home Appliances margin (~12.2%) & growth | `"So margin wise as well as the revenue growth wise, it should be sustainable."` | PAGE 16 (L738–L747) | `analyst` | `yes` |
| 2025-07-22 | L75 | Atul Lall | HKC display trials Q4 FY26 / mass prod Q1 FY27 | Reaffirmed Q4 trials & FY27 production/revenue timeline | PAGE 5 (L160–L162) | `management` | `no` |
| 2025-07-22 | L77–L78 | Atul Lall | Refrigerator 2M capacity & 50% FY26 growth | Reaffirmed 1.2M→2M expansion and 50% FY26 growth | PAGE 5 (L182–L187) | `management` | `no` / `yes` |
| 2025-07-22 | L97 | Atul Lall | FY26 smartphone volume 42–43M (ex-Vivo) | Analyst asked `"are you broadly sticking to that [40–43M]?"`; `"42 million, 43 million, we are going to hit"` | PAGE 12–13 (L516–L530) | `analyst` | `no` |
| 2025-07-22 | L110 | Atul Lall; Saurabh Gupta | FY27 60–65M smartphones (incl. 18–25M Vivo) | Confirmed 60–65M includes Vivo (~18–20M / 20–25M) starting end of FY26 | PAGE 19–20 (L840–L858) | `analyst` | `no` |
| 2025-10-17 | L116 | Atul Lall | Noida 1M sq ft campus completed March 2026 | `"is on track... expected to be completed by March '26"` | PAGE 5 (L182–L183) | `management` | `no` |
| 2025-10-17 | L123 | Atul Lall | Rexxam Dixon Chennai facility Q4 FY26 | `"will be operational by Q4 of this fiscal"` (reaffirmed) | PAGE 7 (L299–L300) | `management` | `no` |
| 2025-10-17 | L126–L127 | Atul Lall | FY26 40–42M & FY27 60–65M smartphones | `"40 million, 42 million. That is what we have been talking about"` & `"One still maintains somewhere between 60 to 65"` | PAGE 9 (L392–L406) | `management` / `analyst` | `no` |
| 2025-10-17 | L129 | Saurabh Gupta | FY26 capex ~INR 1,100 cr (H2 matching H1) | Analyst asked `"you stick to that [earlier guidance]?"`; `"Yes... 550-odd crores in the first 6months. Broadly, that should be the going run rate"` | PAGE 11 (L487–L491) | `management` | `yes` |
| 2025-10-17 | L136 | Atul Lall | 65%–70% India smartphone addressable share | Reaffirmed 65%–70% addressable share | PAGE 15 (L684–L685) | `management` | `no` |
| 2025-10-17 | L140 | Atul Lall; Saurabh Gupta | INR 1 lakh crore sales in 3–4 years (CNBC) | Analyst cited CNBC interview `"haven't given any formal guidance, but..."`; `"We feel confident about it."` | PAGE 17 (L824–L830) | `analyst` | `yes` |
| 2026-01-29 | L147, L166 | Atul Lall; Saurabh Gupta | Q Tech 180–190M / 190–200M camera modules | `"our target... continues to remain the same, which we guided earlier. The idea is to take the numbers up to 180 million, 190 million"` | PAGE 5 (L172–L173), PAGE 13 (L594–L596) | `management` | `no` |
| 2026-01-29 | L155 | Atul Lall | Rexxam Dixon Chennai facility Q4 FY26 | `"operationalizing a new upcoming Chennai facility by end of Q4"` (reaffirmed) | PAGE 7 (L291–L292) | `management` | `no` |
| 2026-01-29 | L157 | Saurabh Gupta | Mobile 0.5% PLI margin expiry impact | `"0.5% of margins will get impacted in our mobile business, which we have communicated earlier as well"` | PAGE 8 (L350–L352) | `management` | `yes` |
| 2026-01-29 | L171 | Atul Lall; Saurabh Gupta | Consolidated FY26 capex INR 1,100–1,200 cr | Reaffirmed INR 1,100–1,200 cr (INR 1,100–1,150 cr CFO) | PAGE 17 (L811–L818) | `management` | `yes` |
| 2026-01-29 | L173 | Atul Lall | Longcheer JV 8–10M units in FY27 | Reaffirmed 8–10M units in FY27 | PAGE 19 (L931–L932) | `management` | `no` |
| 2026-01-29 | L178 | Atul Lall; Saurabh Gupta | INR 1 lakh crore revenue in 3–4 years | Analyst asked `"would that guidance remain intact?"`; `"We feel committed to that... nothing changes as far as long-term outlook is concerned."` | PAGE 21 (L1006–L1023) | `analyst` | `yes` |
| 2026-05-12 | L194 | Atul Lall | Refrigerator 375,000 sq ft expansion | Reaffirmed 375,000 sq ft facility expansion | PAGE 7 (L295–L297) | `management` | `no` |
| 2026-05-12 | L202 | Atul Lall; Saurabh Gupta | Mobile 50–70 bps PLI margin impact | Analyst cited `"what we had earlier kind of discussed that 50 to 70 basis points"`; `"That's right... You have captured it absolutely."` | PAGE 10–11 (L471–L483) | `analyst` | `yes` |
| 2026-05-12 | L206 | Atul Lall | Consolidated FY27 revenue ~INR 56,000 cr (ex-Vivo) | **`"usually, I don't give guidance, but then, let me just share with you... targeting almost INR56,000 crores... growing at almost 15% to 17%."`** | PAGE 15 (L707–L711) | `management` | `yes` |
| 2026-05-12 | L210 | Atul Lall; Saurabh Gupta | HKC display mid-teens margin over 2 years | Confirmed mid-teens margin ramping up over 2 years | PAGE 19 (L904–L915) | `analyst` | `no` |
| 2026-07-31 | L217–L219 | Atul Lall | Q Tech 180–190M, HKC Q3/Q4, microwave radio exports | Reaffirmed capacity/timeline commitments from Q4 FY26 | PAGE 5 (L177–L195) | `management` | `no` |
| 2026-07-31 | L228 | Atul Lall | FY27 smartphone volume ~32–33M (ex-Vivo) | Analyst asked `"is the guidance of 32 million phones still intact?"`; `"we still feel that we'll be holding on to our numbers of last year"` | PAGE 9 (L403–L414) | `analyst` | `no` |
| 2026-07-31 | L230 | Atul Lall | Feature phone export base shift to India | `"what we had shared was that one of our anchor customers is shifting the export base to India... that is on track"` | PAGE 10–11 (L475–L490) | `analyst` | `no` |
| 2026-07-31 | L238 | Atul Lall | Telecom FY27 revenue INR 6,700–7,000 cr | `"we feel, as I mentioned earlier, we're going to be somewhere between INR6,700 crores to INR7,000 crores"` (revised from INR 7,500–8,000 cr) | PAGE 20 (L986–L989) | `management` | `yes` |
| 2026-10-30 | L242–L244, L246, L255 | Atul Lall | Noida 1M sq ft Q3, Longcheer Q3, Q Tech 180–190M, microwave exports FY27, Ref 375k sq ft | Reaffirmed timelines/capacities (`"180 to 190 million, which is as per the original plan"` at L745–L746) | PAGE 5–8 (L197–L364) | `management` | `no` |
| 2026-10-30 | L256 | Atul Lall | FY27 smartphone volume 33–34M (ex-Vivo) | Reaffirmed and edged up from 32–33M to 33–34M | PAGE 9 (L403–L405) | `management` | `no` |
| 2026-10-30 | L265 | Saurabh Gupta | HKC display high double-digit / teen margin | `"as guided earlier also, we feel that these are high double-digit teen margin businesses"` | PAGE 17 (L822–L824) | `management` | `no` |

---

## Comparisons Against a Measurable Base

The table below lists all forward-looking management statements expressed relative to a measurable historical, current, or peer/segment baseline (all included in [`promises.jsonl`](file:///home/aditya/Desktop/money/agy-work/q/jc377c7f138/promises.jsonl)):

| Call Date | `promises.jsonl` | Speaker | Metric | Comparison Against Measurable Base | Page / Line | `number_source` | `publicly_reported` |
|-----------|------------------|---------|--------|------------------------------------|-------------|-----------------|---------------------|
| 2025-01-20 | L8 | Atul Lall | Telecom FY25 revenue | `>4x` vs FY24 revenue (`INR 700 cr` base per L854) | PAGE 6 (L234–L235) | `management` | `yes` |
| 2025-01-20 | L9 | Atul Lall | 5G FWA capacity | `2x` (double) vs current 5G FWA capacity | PAGE 6 (L238–L240) | `management` | `no` |
| 2025-01-20 | L19 | Saurabh Gupta | FY26 consolidated capex | Similar run rate (`INR 600–700 cr`) vs FY25 (`~INR 800 cr`) | PAGE 12 (L547–L548) | `management` | `yes` |
| 2025-01-20 | L28 | Atul Lall; Saurabh Gupta | Display fab return ratios | Similar ROCE/ROE profile as current core business (`42.6%` ROCE / `33.3%` ROE base) | PAGE 17 (L836–L842) | `analyst` | `no` |
| 2025-01-20 | L29 | Atul Lall | Telecom FY26 revenue | Double (`2x`) FY25 target (`~INR 3,000 cr` → `~INR 6,000 cr`) | PAGE 17–18 (L854–L862) | `management` | `yes` |
| 2025-01-20 | L40 | Saurabh Gupta | Telecom EBITDA margin & quarterly revenue | Margin (`3.5%–4%`) similar to or slightly better than mobile; revenue `>=INR 1,000 cr/qtr` run rate and improving | PAGE 23 (L1141–L1145) | `management` | `no` |
| 2025-05-20 | L41 | Atul Lall | Anchor mobile customer capacity | `+50%` vs current capacity levels | PAGE 4 (L148–L150) | `management` | `no` |
| 2025-05-20 | L54 | Atul Lall | Post-PLI mobile margin gains | Automation, scale & ECMS gains `"much more"` than `0.6%–0.7%` PLI margin contribution | PAGE 11 (L493–L496) | `management` | `yes` |
| 2025-05-20 | L62 | Atul Lall | FY27 smartphone export upside | Exports represent upside above `60–65M` target | PAGE 15 (L686–L690) | `analyst` | `no` |
| 2025-05-20 | L65 | Saurabh Gupta | Home Appliances FY26 margin & revenue | Q4 FY25 margin (`12.2%`) sustainable; FY26 revenue higher than FY25 | PAGE 16 (L738–L747) | `analyst` | `yes` |
| 2025-05-20 | L66 | Atul Lall; Saurabh Gupta | Smartphone FY26 ASP | Higher in FY26 vs FY25 base | PAGE 17 (L816–L818) | `analyst` | `no` |
| 2025-05-20 | L67 | Atul Lall | FY26 consolidated capex | Similar range (`INR 900–1,000 cr`) vs FY25 (`~INR 900 cr`) | PAGE 18 (L848–L849) | `management` | `yes` |
| 2025-07-22 | L72, L98 | Atul Lall; Saurabh Gupta | Mobile Q2 FY26 volume & revenue | Volume `>=15%` QoQ vs Q1 FY26 (`9.6M`); revenue growth in line with or slightly better than `15%` QoQ | PAGE 4 (L137–L138), PAGE 14 (L578–L582) | `management` / `analyst` | `no` / `yes` |
| 2025-07-22 | L102 | Atul Lall | Lighting JV revenue | Double (`~2x`) from `INR 850–900 cr` base to `INR 2,000 cr` | PAGE 14 (L596–L597) | `management` | `yes` |
| 2025-07-22 | L104 | Atul Lall | Smartphone export vs domestic margin | Higher initial cost; steady-state margin similar to domestic mobile margin | PAGE 15 (L639–L641) | `analyst` | `no` |
| 2025-07-22 | L105 | Atul Lall | FY27 mobile volume (Longcheer JV) | Longcheer JV provides upside above `60–65M` FY27 guidance | PAGE 15 (L647–L652) | `analyst` | `no` |
| 2025-07-22 | L107 | Saurabh Gupta | Mobile margin FY28 vs FY27 | `+120–130 bps` in FY27 (net of PLI) and `"even be higher in FY 27-28"` | PAGE 16 (L680–L685) | `management` | `yes` |
| 2025-07-22 | L109 | Atul Lall; Saurabh Gupta | Blended margin H2 vs H1 FY27 | Slow component accretion in H1 FY27; full impact in H2 FY27 (H2 better than H1) | PAGE 19 (L821–L832) | `analyst` | `yes` |
| 2025-10-17 | L129 | Saurabh Gupta | Consolidated capex H2 vs H1 FY26 | H2 FY26 run rate matching H1 FY26 (`~INR 550 cr`) | PAGE 11 (L487–L491) | `management` | `yes` |
| 2025-10-17 | L137 | Atul Lall | IT hardware cost structure vs China | Eliminate `4%–5%` cost disability in 7–8 months to match China cost structure | PAGE 16 (L740–L743) | `management` | `no` |
| 2025-10-17 | L141 | Atul Lall; Saurabh Gupta | Consolidated EBITDA margin vs current | `+70–80 bps` uptick to `4.0%–4.5%` vs current `~3.7%–3.8%` | PAGE 18 (L843–L851) | `management` | `yes` |
| 2025-10-17 | L143 | Saurabh Gupta | Q Tech FY26 revenue vs FY25 | Double-digit growth over `INR 2,000 cr` FY25 base | PAGE 20 (L983–L984) | `management` | `yes` |
| 2026-01-29 | L164 | Atul Lall | Smartphone export revenue FY27 vs FY26 | FY27 run rate similar to FY26 (`INR 5,500–6,000 cr`) | PAGE 12 (L555–L556) | `management` | `no` |
| 2026-01-29 | L165 | Saurabh Gupta | Q Tech FY26 revenue & volume vs FY25 | Similar run rate (`~INR 2,000 cr`, `~40M` units) to FY25 | PAGE 12 (L572–L575) | `management` | `yes` |
| 2026-01-29 | L170 | Saurabh Gupta | Anchor mobile customer FY26 vs FY25 | Positive YoY volume growth in FY26 vs FY25 | PAGE 16 (L751–L752) | `management` | `no` |
| 2026-01-29 | L177 | Atul Lall | Consolidated H1 FY27 vs H1 FY26 | Positive YoY revenue & EBITDA growth in H1 FY27 (not flat/degrowth) | PAGE 20 (L985–L993) | `analyst` | `yes` |
| 2026-05-12 | L181, L200 | Atul Lall; Saurabh Gupta | Mobile FY27 revenue vs volume growth | Revenue growth `>=12%–15%` higher than volume growth (high double-digit QoQ volume in Q1 FY27 vs `5.6M` Q4 FY26) | PAGE 4 (L154–L157), PAGE 10 (L440–L441) | `management` | `no` / `yes` |
| 2026-05-12 | L187, L191 | Atul Lall | IT hardware & Lighting FY27 vs FY26 | IT hardware `3x` FY26; Lighting `~2x` FY26 (`INR 800–850 cr` → `INR 1,700 cr`) | PAGE 5 (L193–L196), PAGE 9 (L421–L422) | `management` | `yes` |
| 2026-05-12 | L195 | Atul Lall | Smartphone FY27 ex-Vivo volume vs FY26 | Flat / similar to FY26 (`~32–33M` units) | PAGE 8 (L366–L368) | `management` | `no` |
| 2026-05-12 | L201 | Saurabh Gupta | Vivo JV ASP vs current portfolio ASP | Higher selling price than existing portfolio weighted-average ASP | PAGE 10 (L446–L447) | `management` | `no` |
| 2026-05-12 | L205 | Atul Lall | Mobile per-unit EBITDA (ex-PLI) | Intact / unchanged vs prior base despite ASP inflation | PAGE 14 (L640–L647) | `analyst` | `no` |
| 2026-05-12 | L207 | Atul Lall | Consolidated margin FY27 & post-component vs FY26 | Slightly lower in FY27 vs FY26; `+40–50 bps` vs FY26 once components deploy | PAGE 15 (L715–L718) | `management` | `yes` |
| 2026-05-12 | L208 | Atul Lall; Saurabh Gupta | Consolidated absolute profit FY27 vs FY26 | Higher absolute profit in FY27 vs FY26 | PAGE 15 (L720–L725) | `analyst` | `yes` |
| 2026-05-12 | L211 | Atul Lall | Consolidated FY27 capex vs FY26 | Similar range to FY26 (`~INR 1,000–1,058 cr`) | PAGE 19 (L920–L936) | `analyst` | `yes` |
| 2026-05-12 | L212 | Saurabh Gupta | Specialty EMS vs IT hardware | Much higher operating margin than IT hardware; smaller revenue opportunity than IT hardware | PAGE 19–20 (L948–L964) | `analyst` | `no` |
| 2026-07-31 | L214 | Atul Lall | Smartphone Q2 vs Q1 FY27 volume | `+20%–25%` QoQ vs Q1 FY27 (`7.5M` base) | PAGE 4 (L163–L164) | `management` | `no` |
| 2026-07-31 | L231 | Atul Lall; Saurabh Gupta | Smartphone export vs domestic margin | Similar to domestic mobile margin (ex-incentive) | PAGE 11–12 (L533–L544) | `analyst` | `no` |
| 2026-07-31 | L235 | Atul Lall | Smartphone H2 FY27 vs H2 FY26 volume | `~16M` in H2 FY27 (strong YoY growth vs `~12M` H2 FY26; matching `~16M` H1 FY27) | PAGE 17 (L838–L844) | `analyst` | `no` |
| 2026-07-31 | L236 | Atul Lall; Saurabh Gupta | Margin trajectory FY27 vs FY28 | No margin improvement in remainder of FY27 vs Q1 FY27; margins improve in FY28 | PAGE 18 (L876–L881) | `analyst` | `yes` |
| 2026-07-31 | L237 | Atul Lall | Q Tech margin QoQ | Improving QoQ from Q1 FY27 base | PAGE 19 (L930–L931) | `management` | `yes` |
| 2026-07-31 | L239 | Saurabh Gupta | IT hardware & Telecom margins vs Mobile | IT hardware similar/slightly lower than mobile; Telecom slightly higher than mobile | PAGE 21 (L1012–L1013) | `management` | `no` |
| 2026-10-30 | L263 | Saurabh Gupta | Blocked working capital release | `80%–85%` of blocked working capital released before March 2027 | PAGE 17 (L794–L796) | `management` | `yes` |
| 2026-10-30 | L272 | Atul Lall | Telecom EBITDA margin vs IT hardware | `3.0%–3.2%`, slightly higher than IT hardware (`2.0%–2.3%`) | PAGE 19 (L896–L897) | `management` | `no` |
| 2026-10-30 | L274 | Atul Lall; Saurabh Gupta | Smartphone Q3/Q4/H2 vs Q1/Q2/H1 FY27 | Q3 (`7–7.5M`) ≈ Q1; Q4 (`~9.5M`) ≈ Q2; H2 (`~17M`) ≈ H1 | PAGE 20 (L969–L975) | `management` | `no` |
| 2026-10-30 | L276 | Atul Lall | New Indian smartphone brand ASP vs current | `25%–30%` difference vs current `INR 14,000–15,000` ASP | PAGE 21–22 (L1019–L1042) | `analyst` | `no` |
| 2026-10-30 | L277 | Saurabh Gupta | Advanced packaging / silicon photonics ROCE | Closer to current group ROCE | PAGE 21–22 (L1024–L1051) | `analyst` | `no` |
| 2026-10-30 | L278 | Saurabh Gupta | Consolidated revenue floor vs memory normalization | No revenue degrowth (`>=0%` YoY) even if memory prices normalize | PAGE 23 (L1101–L1102) | `management` | `yes` |
