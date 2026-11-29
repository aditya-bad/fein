# Does a blind second reader add to our deep dives? Antigravity vs our 6 live dives (29-Nov-2026)

**Backlog #8 · Stage 4 (deep dive), with spill-over into stage 5 (valuation inputs) and stage 7 (a second forecaster to score).**
It unlocks a decision on whether every future deep dive gets a standing agy pass, and a checklist of what that pass must cover.
Research, not SEBI-registered advice.

**What was compared.** For each company, Antigravity (agy, model `gemini-4-neon-high`, effort high, per
`comms/agy_queue/*.done.json`; the queue folders themselves do not record the model, which breaks the Antigravity-first
rule) read only the documents in `docs_list.txt` and wrote a blind `second_opinion.md`. It saw no deep dive, no memory and no price feed.
We compared it with `research_notes/Deep dives/<TICKER>_live.md` (written 23–26 Nov 2026).

**Verification limit (important).** The document texts agy read (`docs/*.txt`) live on the Pi and are **not** on this machine (no copy
under `~/`). So no agy page citation could be checked against the page itself. Every agy point below is marked one of:
- **≡ ours**: the same number appears in our dive from our own reading of the same filing (an independent match, not a page check);
- **unverified, cited p.X**: agy only; still to be checked against the page.
Across about 45 numbers that both reports state, **we found no mismatch caused by agy**. Two mismatches look like errors in *our* dives (see UTTAMSUGAR, INDRAMEDCO).

## 0. What agy actually read (docs_list.txt)

| Company | Docs given | Current? | Gaps vs what our dive used |
|---|---|---|---|
| AUTOAXLES (v4) | AR FY26 (18-Jul-2026) + 4 calls (Feb, May, Aug, Nov 2026) | yes (runs v1–v3 had the wrong docs; ignored) | we used 11 calls (May-2024 →), NSE filings, ICRA letter, bhavcopy, screener |
| INDRAMEDCO | AR FY26 only | yes (the company holds no calls) | press on the lease/Supreme Court, SC orders, Reg-44 votes, Q2 FY27 XBRL |
| UTKARSHBNK | AR FY26 + 4 calls (Feb–Nov 2026) | yes | investor decks, Pillar 3 (Sep-2026), XBRL, rating letters, Bihar gazette, NSE scheme filings |
| SUNFLAG | AR FY26 only | yes (no transcripts exist) | AR FY23 (origin of the LMEL stake), SAST filings, Parivesh, LMEL price |
| UTTAMSUGAR (v3) | AR FY26 only | yes, but **PDF pages 3–13 are missing from the text** (agy flagged this) | Q2 FY27 deck, XBRL, ethanol tender news, SAP news, Reg-44 votes |
| VIYASH | AR FY26 + 4 calls (Feb–Nov 2026) | yes | XBRL, deck, NSE SHP, Reg-30 (BioForLife price), FDA import-alert page, consensus |

No run used old or wrong documents. Two had a single AR and nothing else. UTTAMSUGAR's text had a hole, which the Pi's
`pdftotext` step should fix.

---

## 1. AUTOAXLES (Automotive Axles)

**(a) Points agy found that we missed or under-weighted**
1. **The promoter owns a competitor.** Bharat Forge (the Kalyani co-promoter) bought American Axle's India business, now K Drive Mobility. K Drive has been a related party since 1-Jul-2025, and AAL owes it a ₹13.8 mn receivable. Management calls it a competitor on the Feb and Aug calls. The chairman took leave from the second of two same-day board meetings (30-Oct-2025, 4-Feb-2026), which fits the CCI ring-fencing. **We cited the CCI order but never named the competitor, so the conflict was under-weighted.** *Unverified, cited AR p.18 (MR-3), p.148/151 (n.35); TR Feb p.18, Aug p.7, p.11; AR p.78/83 (attendance). Our 3/6 attendance ≡ ours.*
2. **Exports don't reconcile with related-party sales.** Rest-of-world revenue is ₹219 cr (≡ ours). Management says "we export only to the CDBS global centers or plants". Yet related-party sales to group plants are only ~₹62–80 cr. About ₹140–160 cr of exports either go to non-group buyers or to Cummins entities that are not disclosed as related parties. Either answer matters for how the fee is charged: our call 5 assumes group exports pay no fee. *Unverified, cited AR p.135 (n.21.1), p.146 (n.35); TR Aug p.14.*
3. **Depreciation method changed** from WDV to straight-line from 1-Jul-2025. The FY26 effect was ₹3.3 mn; the future effect is "impracticable to estimate". It flatters FY27–30 PAT just as capex triples. *Unverified, cited AR p.125–126 (n.3.1, n.4).*
4. Smaller items:
   - The auditor modified the Rule 11(g) audit-trail report for the second year. We had written "clean audit".
   - Overdue receivables (<6m) rose 140%, and the ECL provision went from ₹2.9 mn to ₹12.1 mn.
   - Overdue MSME payables doubled, with nil MSMED interest accrued.
   - ₹62 cr of payables sit under supplier finance.
   - Transfer-pricing documentation for FY26 had not been updated at sign-off.
   - The WTD's term expires 6-Apr-2027.

   *All unverified, cited AR p.100–101, p.128–129, p.134–135, p.160, p.86.*

**(b) Points we found that agy missed**
- The FY26 like-for-like revenue gross-up from direct billing (materials ratio 71.0% → 67.5%), which leaves real growth ~flat against an industry up 16%. Agy saw the gross-margin shift but not the revenue effect: **missed**.
- The 79.5% minority vote against the material RPT in Dec-2024. **Not in its docs** (FY25 event).
- The fee excludes group exports. **Not in its docs** (Q1 FY26 call, Aug-2025).
- An 11-call promise ledger (43% credit); peak-cycle valuation (P/E 12.9 trailing vs 25.8x normalised; 80% fall after the FY19 peak); KSPCB notices. **Not in its docs**, apart from price data, which agy never gets.

**(c) Agy factual errors.** One likely: it calls Dr B N Kalyani "Executive Director" of Bharat Forge; he is its Chairman & MD (from general knowledge, not checked here). It also calls cash "idle" (₹457 cr vs our net cash ₹394 cr). That is a definitional difference, not an error.

**(d) P(triple in 5y):** agy **15%** · our card **5.6%** · class base 21.3%.

---

## 2. INDRAMEDCO (Indraprastha Medical)

**(a) Agy found, we missed or under-weighted**
1. **SEBI LODR breaches that the report denies elsewhere.** The secretarial audit flags Reg 31(2) (GNCTD's 26% is not in demat) and Reg 17(1A): directors aged 75+ were appointed without prior special resolution. The CG report still says "complied with Regs 17–27" and "no non-compliance in 3 years". The same company secretary signed both documents. *Unverified, cited p.26 / AR p.47; p.38 / AR p.70; p.39.*
2. **The dividend was cut** from ₹4.50 to ₹4.00 while PAT rose 14%, and ₹146 cr moved into FDs longer than 12 months. We recorded "₹4" without the cut. *Unverified, cited p.18, p.74.*
3. **Receivables rose 49%** (₹75 → ₹112 cr) and 0–6m overdue rose 85%. Dues from Apollo's own TPA (FHPL) rose 126%. *Unverified, cited p.74, p.84, p.86.*
4. **Apollo may grow Delhi-NCR outside IMCL.** Dr Suneeta Reddy sits on Apollo Hospitals North Ltd while IMCL has no expansion plan (CWIP down to ₹2.8 cr; commitments ₹10 cr). That is a channel-conflict question we did not ask. *Unverified, cited p.17, p.81, p.85.*
5. Smaller items:
   - Medical-claim contingent liabilities ₹105 cr (+19%).
   - Building depreciation fell 31% with no explanation (+₹2.3 cr PBT).
   - 53% of CSR went to Apollo-linked agencies, not shown in the RPT note.
   - The CEO/CFO certificate is dated before the accounts and refers to "quarter ended 31-Mar-2025".
   - Shareholder complaints doubled.

   *All unverified.*
- **Agy pointed at our key fact without knowing it.** It called the missing lease expiry date "an extraordinary omission". That is exactly the L40 disclosure flag (the lease expired 31-Jul-2023, a fact we found only in the press).

**(b) We found, agy missed**
- The lease expired in Jul-2023, GNCTD's hostile affidavit (Jan-2026), the SC hearings and the AIIMS-takeover warning: **not in its docs** (news, court records).
- GNCTD polled zero votes at the AGM: **not in its docs** (Reg-44).
- ROIC ~54% as a land subsidy: agy said "concessional land" but did not quantify it, so this is under-weighted.
- Valuation and tails: agy had only the Mar-2026 market cap.

**(c) Agy errors:** none found. One open item: AHEL's holding is 22.97% in agy (cited Note 12) vs **22.45% in our dive §0b**. Ours is probably the stale or wrong figure; check it against the SHP.

**(d) P(3x):** agy **10%** · ours **7.1%** · base 21.3%.

---

## 3. UTKARSHBNK (Utkarsh Small Finance Bank)

**(a) Agy found, we missed or under-weighted**
1. **FY25 profit was propped up by an accounting change.** From 1-Apr-2024 the bank booked processing fees upfront (+₹94.6 cr PBT) and ran its floating provision (₹149–190 cr) down to nil. Without those, FY25's +₹27.7 cr PBT was deeply negative. This bears on how far to trust the last "good" year in our normalised-earnings work. *Unverified, cited AR p.362 (n.18.30), p.135, p.326.*
2. **Management reversed its CGFMU promise.** In Feb and May 2026 the CEO said "we will provision as if there is no coverage". In Q1 FY27 the bank booked a ₹75 cr CGFMU credit. We had the ₹75 cr credit (≡ ours) but not the reversal, which is a credibility datum. *Unverified, cited TR Feb p.17, TR May p.10.*
3. **ESOPs were re-loaded after the rights issue.** Seven days after the ₹14 rights issue, 3.0 cr ESOPs were granted at ₹14 (26 lakh to the CEO), with no malus or clawback after a ₹1,151 cr loss. The new ED has minimum remuneration guaranteed in loss years. *Unverified, cited AR p.225, p.342, p.347–348, p.365.*
4. Smaller items:
   - Employee attrition is 41% (from 35%), and the median pay rise was 0%.
   - RBI Ombudsman complaints are up 122%.
   - The NRC chair sits on the boards of competitors (Midland Microfin, India Shelter, Protium).
   - JLG NPA collections are applied to interest first.
   - The Board's Report says "no qualifications" despite an audit-trail modification.
   - 100% of CSR goes to a KMP-influenced foundation.

   *All unverified.*

**(b) We found, agy missed**
- Tier-1 fell from 15.1% to 12.8% in Q2 FY27 when the new core banking system was capitalised; CET1 book is ₹10.71 vs ₹15.04 reported: **not in its docs** (Pillar 3 / deck). Agy did get the Mar-2026 CET1 deduction right (≡ ours: DTA ₹473 cr, intangibles ₹53 cr).
- The Bihar Micro Finance Institutions Act 2026: **not in its docs**. The company never mentions it (our L41 flag).
- The 699:100 swap ratio and the overhang from UCL's DFI/PE holders: **missed**. Agy said the swap terms were not in its docs, but UCL's holders are on AR p.11, which agy cited for other facts.
- The lender base rate (11%) and P/B valuation: **not in its docs**.

**(c) Agy errors (framing, not numbers)**
- "Market borrowing is nil" is called a contradiction of ₹2,829 cr of borrowings. Most of that is refinance and RBI money, so the charge holds only for the repo (₹511 cr) and the Tier-2 bonds. Overstated.
- "CET1 14.98%, at your stated 15% floor" mixes management's own comfort level with the regulatory minimum (Tier-1 7.5%; CRAR 15%). Misleading.
- Ratings conflict: agy has ICRA/CARE **A (Negative)** from the AR; our dive has "A-". That could be a later downgrade. Check the rating letters; it is not counted as an agy error.

**(d) P(3x):** agy **12%** · ours **7.4%** · class used on the card 21.3% (non-financial). The India lender base rate, available since 25-Nov, is **11%** (L41 follow-up, addendum only).

---

## 4. SUNFLAG (Sunflag Iron & Steel)

**(a) Agy found, we missed or under-weighted**
1. **Commission to promoter NEDs may break the shareholder-approved cap.** In FY25 the chairman took 84% of NED commission against the 37th AGM's 50% single-director cap. In FY26 the pool was split 46.96% / 46.96% between the chairman and his son Suhrit Bhardwaj, who is Kenya-based, attended 2 of 5 meetings and sits on no committees. Independent directors were capped at ₹4 lakh. Our dive had "commission doubled" (≡ ours: ₹4.16 → ₹8.22 cr) but not the cap. *Unverified, cited p.74–75 / AR p.70–71.*
2. **FY26 earnings include an ₹18.1 cr Industrial Promotion Subsidy** (FY25: ₹0.65 cr) in other operating revenue. Our normalised FY26 PAT (~₹230 cr) adds back the prior-year tax but does not strip this. *Unverified, cited p.121 / AR p.117 (n.25a).*
3. ₹10.5 cr was charged straight to consolidated retained earnings ("on account of consolidation", suspended-mines CWIP). Three JVs were consolidated on unaudited figures. Madanpur North's last audited balance sheet is from 2019. *Unverified, cited p.146, p.158, p.162, p.136, p.175.*
4. Smaller items:
   - ₹10.6 cr sits in Sunflag Power (sub judice since 2023) with no impairment.
   - ₹15 cr of adverse claims, including an ₹11 cr arbitral award, are classed "remote".
   - The CSR "fully spent" note contradicts the ₹0.85 cr in the unspent account.
   - The secretarial auditor resigned in Jun-2025, and BSE/NSE fined the company for a late Reg 24A report.
   - Supplier-finance payables rose 5.6x.

   *All unverified.* We had the ₹25.1 cr prior-year deferred tax (≡ ours). Agy adds that it came right after the auditor rotation.

**(b) We found, agy missed**
- The LMEL stake came from a 2022 arbitral award and LMEL is **not** a related party: **not in its docs** (AR FY23). Agy treated "why it is held" as an undisclosed mystery.
- SOTP: the stake is worth 156% of market cap, a ~52% discount, and the stock tracks LMEL (correlation 0.54): **not in its docs** (prices).
- The mining-timeline credibility ledger across years: partly matched (agy saw the stalled blocks), but **not in its docs** for the history.

**(c) Agy errors:** none found. Stock-statement gaps (≡ ours ₹19–31 cr), the 74 lakh LMEL shares pledged (≡), commission on sales ₹3.35 → ₹16.52 cr (≡) and the CEO dates (≡) all match.

**(d) P(3x):** agy **15%** (on intrinsic SOTP; no price) · ours **6.4%** · card base 0.444 (card v1.2 class) / standard class 21.3%.

---

## 5. UTTAMSUGAR (Uttam Sugar Mills)

**(a) Agy found, we missed or under-weighted**
1. **FY26 core earnings carry ₹11.4 cr of one-offs inside operating lines.** These are ₹6.71 cr of prior-year power-tariff arrears (UPERC order) and an unexplained ₹4.68 cr gratuity "plan amendment" credit. That is more than the whole YoY PBT gain. Our L44 core EPS (₹22.9–23.0) stripped only other income and the exceptional item. *Unverified, cited p.96 / AR p.189; p.98–99 / AR p.193–194.*
2. **UDL shares were bought from a promoter entity at a 58% premium.** Tranche 2 (1.62 cr shares) came from Uttamenergy at ₹15.82, against ₹10 for tranche 1, while UDL was loss-making. UDL then paid a ₹2 cr capital advance back to Uttamenergy. We had the purchase (≡ ours: 16.2 m shares, ₹25.6 cr) but not the premium or the round-trip. *Unverified, cited p.96, p.101, p.135.*
3. **AGM resolution #8** lets the board mortgage all assets up to ₹1,750 cr for the debts of "any other body corporates" or group companies. *Unverified, cited p.15 / AR p.26.*
4. **The auditor's key audit matter cites "CPPA-G"**, which is Pakistan's power agency: a copy-paste error, and an audit-quality signal a year before rotation. Agy also lists other copy-paste and number errors in the AR. *Unverified, cited p.73, p.107, p.135.*
5. **A ₹93 cr Supreme Court claim** under the UP Sugar Promotion Policy 2004 is pending and not on the books. It is upside optionality (~6% of market cap). *Unverified, cited p.96 / AR p.188.*
6. Smaller items:
   - The Directors' Report says no s.186 guarantee was given; CARO shows a ₹55 cr guarantee to UDL.
   - The postal ballot says promoters were "not interested", yet promoters cast 100% of the votes.
   - ₹11.3 cr of payables are more than 3 years old.
   - The MD's sons were newly put on the payroll.

**(b) We found, agy missed**
- The ESY 2026-27 tender excludes B-heavy and juice ethanol (Oct-2026); the 2026-27 SAP is pending: **not in its docs** (news after the AR).
- Price-calendar sensitivity (₹10/qtl = 15–19% of EBITDA): agy described the squeeze qualitatively but did not quantify it.
- Valuation temperature (15.2x vs own median 8.0x), average seasonal capital, and dissent net of promoter votes: **not in its docs** (price, XBRL, Reg-44).

**(c) Agy errors:** none found. Two conflicts, where our dive looks wrong or loose:
- Uttarakhand loan: ours says interest "unprovided since 2008". Agy says accrual stopped after 31-Mar-2024, and its arithmetic fits: ₹26.26 lakh × 2 years = the ₹52.52 lakh in our own EoM line. **Ours probably conflates "no demand since 2008" with "unprovided".**
- Preference redemptions in FY26: ours ₹8.85 cr, agy ₹17.10 cr. Check against the cash-flow statement.

**(d) P(3x):** agy **15%** (10–20%) · ours **0.8%** · base 21.3%. Our own dive already wrote that 0.8% is "probably too low" (12.7x in 2020–23). Agy's number points the same way.

---

## 6. VIYASH (Viyash Scientific)

**(a) Agy found, we missed or under-weighted.** This was the biggest gap of the six; our dive says "RPT note not fully tabulated".
1. **The MD was paid ₹78 cr in FY26, about 44% of owners' PAT**, including a ₹73–74 cr pre-merger bonus accrued in FY25 exceptional items. We had only "116.7x median" (≡ ours). *Unverified, cited p.108, p.125–126, p.208, p.222.*
2. **Warrant hurdles were removed.** Before the merger, all IRR/MOIC/EHS vesting conditions were taken off 1.53 cr founder warrants. The 97.9 lakh swapped warrants (≈ 54.9 lakh at 56:100) do not reconcile with the 2.03 cr allotted at ₹181.94. *Unverified, cited p.230–232 (n.52).*
3. **₹56 cr of contract-cost assets were capitalised in FY26** (₹130 → ₹741 mn; amortised ₹5 mn), about 16% of PBT if they would otherwise have been expensed. Cash conversion is weak: CFO / adjusted EBITDA 46% in FY26 (78% in FY25) and 44% in H1 FY27. *Unverified, cited p.184–185 (n.10), p.149; TR Nov p.3.*
4. **Gross debt hides behind "net debt ≈ 0".** ₹293 cr of bullet loans mature in Apr-2027 at 11.3–12.35%, secured by pledges of core subsidiaries' shares. The MD said "we are not paying too much" interest. *Unverified, cited p.195–197 (n.23); TR Aug p.11.* (Our H1a row shows ₹531 cr of borrowings but treats the company as net-debt-free.)
5. Smaller items:
   - The CG report says NEDs had no pecuniary relationship, but ₹1.3 cr of consultancy and professional fees went to two NEDs' entities.
   - ₹6 cr sits as a current asset with new related party Aterna Labs.
   - 40% of group revenue is outside the principal auditor's scope, and the material subsidiary Alivira NV shows a blank auditor.
   - ₹474 cr was lent to loss-making Alivira India with no repayment terms.
   - Ind AS 29 Turkey adds ₹29 cr to income.
   - The 1.3 cr new ESOPs bring FY27 ESOP cost to ₹148 cr.

   *All unverified.*

**(b) We found, agy missed**
- FDA import-alert / 483 check, SHP (Carlyle 61.3% → 49.2%; agy had only "~11% block" from the call), dissent net of promoter votes, consensus (4 analysts): **not in its docs**.
- The BioForLife price (EUR 16.976 m, Reg-30 21-Jul-2026): **not in its docs**. Agy wrongly turned this into "never disclosed" (see c).

**(c) Agy errors**
- "BioForLife purchase price never disclosed" is false: it is in a Reg-30 filing, just not in agy's docs or the calls. This is the over-reach pattern: "not in the documents" became "management avoids".
- "Contract-cost capitalisation shields PBT by ₹556 mn" is an interpretation. Ind AS 115 permits capitalisation if the criteria are met.

**(d) P(3x):** agy **15%** (anchored on the ₹230 price quoted on the call) · ours **2.0%** · base 21.3%.

---

## 7. Probabilities side by side

| Company | agy P(3x in 5y) | Our card P(≥3x) | Class base | agy had a price? |
|---|---|---|---|---|
| AUTOAXLES | 15% | 5.6% | 21.3% | no |
| INDRAMEDCO | 10% | 7.1% | 21.3% | Mar-2026 mcap from AR |
| UTKARSHBNK | 12% | 7.4% | 21.3% (lender class 11%) | rights price ₹14 / book |
| SUNFLAG | 15% | 6.4% | 21.3% (card used 44.4%) | no (SOTP only) |
| UTTAMSUGAR | 15% | 0.8% | 21.3% | Mar-2026 price from AR |
| VIYASH | 15% | 2.0% | 21.3% | ₹230 from a call |
| **Mean** | **13.7%** | **4.9%** | 21.3% | |

Both readers sit below the base rate on all six. Agy sits **about 2.8x above us**, and close to "base rate minus a skeptic's haircut". Its
numbers carry little information: five of six are a round 15%, and it had no current price for most. The gold study said the same: agy is
weak on derived probabilities. Still, **it is a free, independent forecaster that we can score.** Our cards are 9 of 9 at size 0, with right tails
we suspect are too thin (L45, UTTAMSUGAR 0.8%). In Nov-2031 the scored question is whether agy's blunt 15% beats our modelled tails.
Recommendation: record agy's P as a parallel `agy-blind` forecaster in the scoreboard (stage 7). It needs a spec; it is not done here.

## 8. "Would change" (dated calls are NOT edited; these are inputs for addenda or the next review on 2027-02-15)

| Company | Point | What it would move | Direction |
|---|---|---|---|
| UTTAMSUGAR | ₹11.4 cr one-offs inside operating lines | L44 core EPS ₹22.9 → **~₹20.7** [EST: ×(1−25%) tax ÷ 3.81 cr shares]; P/E 15.2x → ~17x; card EV lower (still size 0) | worse |
| UTTAMSUGAR | ₹93 cr SC subsidy claim (contingent asset) | Small right-tail optionality | better |
| SUNFLAG | ₹18.1 cr IPS subsidy in FY26 revenue | Normalised FY26 PAT ~₹230 → ~₹216 cr [EST]. Calls 2 (FY27 OPM ≥ 11%) and 3 (FY27 PAT ≥ ₹240 cr) are slightly less likely **if** it is a one-time arrear | worse |
| SUNFLAG | NED commission above the AGM cap | Governance soft flag (new OPEN) | worse |
| VIYASH | Contract-cost capitalisation; CFO/EBITDA 46%; ₹293 cr Apr-2027 bullet loans; MD pay ₹78 cr | Quality of the "net debt ~0" good flag (8.1) → qualify it. Our P(3x) is already 2%; no dated call is directly hit | worse |
| AUTOAXLES | Bharat Forge owns a competitor (K Drive) | Raises the blow-up path "Customer A dual-sources" and lowers bull odds; governance OPEN flag | worse |
| AUTOAXLES | Export / related-party reconciliation gap | Call 5 (fee ≤ 4.75%) rests on "no fee on group exports"; whether the fee base includes these exports is open | unclear |
| AUTOAXLES | WDV → SLM depreciation | Call 4 (FY27 PAT ≥ ₹220 cr): tiny upward | better |
| UTKARSHBNK | FY25 upfront-fee change + floating-provision use; CGFMU reversal | Credibility table (more "said X, did Y"); the normalised base year is worse than it looked | worse |
| INDRAMEDCO | Reg 17(1A) breach plus CG contradiction; dividend cut; receivables +49% | Disclosure-quality flag strengthened; no dated call hit | worse |

Our own dives to correct (data hygiene, not calls): UTTAMSUGAR Uttarakhand loan "unprovided since 2008"; UTTAMSUGAR preference redemption
amount; INDRAMEDCO AHEL holding 22.45% vs 22.97%; UTKARSHBNK rating (A-neg vs A-); AUTOAXLES "clean audit" (Rule 11(g) modification).

## 9. Cross-company verdict

**Yes: run agy as a standing second reader on every deep dive.** Cost is about zero Claude usage beyond one review like this, and it found
**3–9 material points per company that we missed or under-weighted (6 of 6 companies, about 35 points in all)**. None of them needed outside
data; every one was sitting in the annual report or the calls we also had. Its numbers matched ours wherever both stated one.

**What it adds (its edge = patience with the whole AR):**
1. **Notes-to-accounts detail:** one-offs buried in operating lines (UTTAMSUGAR tariff arrears and gratuity; SUNFLAG subsidy), accounting-policy
   changes (AUTOAXLES depreciation; UTKARSHBNK upfront fees and floating provision), capitalisation (VIYASH contract costs), entries straight to
   equity (SUNFLAG), and debt maturity and pricing behind "net debt" (VIYASH).
2. **Internal contradictions between sections of the same AR**, the one type we never look for:
   - IMCL: CG report vs secretarial audit;
   - Uttam: s.186;
   - Utkarsh: "no qualifications";
   - Viyash: NED pecuniary relationships;
   - Sunflag: CSR.
3. **Pay and incentive mechanics:** caps vs actual (SUNFLAG), warrant hurdles removed (VIYASH), ESOP re-loading after a distressed raise (UTKARSHBNK),
   minimum remuneration in loss years.
4. **Related-party reconciliation and round trips:** AUTOAXLES exports vs RPT; UTTAMSUGAR UDL premium plus advance back; VIYASH Aterna.
5. **Management-statement vs filing contradictions** across four calls: the CGFMU promise, "not paying too much interest", the receivable-days answer.
6. **Detecting a hole:** it flagged the missing lease date at IMCL as an "extraordinary omission" without knowing the lease had expired.

**What it misses (structurally, by design of the input):**
1. **News-only and filing-only external facts:** lease expiry and SC orders (IMCL), the Bihar MFI Act (Utkarsh), the ethanol tender (Uttam),
   Reg-30 deal prices (Viyash), SHP changes, Reg-44 votes, the FDA import-alert list.
2. **Valuation:** no price, so no reverse DCF, temperature or SOTP discount. Its probabilities are therefore blunt (five of six at 15%).
3. **Base rates and history:** only four calls (our promise ledgers use 7–11), and no older ARs (the origin of SUNFLAG's LMEL stake).
4. **Quantified sensitivities** (cane price per ₹10/qtl; fee per 0.5 pt). It describes them; it does not compute them.

**Its error pattern:** no invented numbers found. The failure is **over-reach in framing**: "not in the documents" becomes "management avoids"
(BioForLife price), and regulatory terms get mixed up (the Utkarsh "CET1 floor"; "market borrowing"). Every "management avoids" line needs checking
before we use it.

**How to run it (proposed protocol change; not applied here):**
1. **Timing:** queue agy as soon as the AR and transcripts are fetched, *before* our L5/L2 write-up and the dated calls. Points must reach the card,
   not arrive as hindsight. Here every point came after the call date, so all of them are "would change" only.
2. **Prompt additions:**
   - give it the price and market cap with the date;
   - add a fixed sweep list: one-offs inside operating lines, accounting-policy changes, capitalised costs, entries straight to equity,
     debt maturity and rate table, pay caps vs actual, RPT reconciliation (sales and exports by counterparty), contradictions between AR sections;
   - ask for P(3x) **relative to a stated 21% base rate**, with explicit up and down reasons;
   - forbid "management avoids" unless it was asked on a call.
3. **Inputs:** also give it the deck and the Pillar 3 (lenders), the prior year's AR, and a fixed `pdftotext` check (no missing pages, as with UTTAMSUGAR 3–13).
4. **Verification:** copy the `docs/*.txt` to a cloud-readable path (or have the Pi grep the cited pages). Claude then checks only the points that
   would enter a card. This review could not check any page itself.
5. **Records:** write `model` and effort into each queue folder (missing for these six; recovered from `comms/agy_queue/*.done.json`).

Confidence in this review: **single-source** for agy-only points (page checks pending). **Verified** for the cross-company pattern: six of
six companies show the same add/miss split, and about 45 shared numbers matched with no agy-caused mismatch.

Links: `analysis:antigravity-eval-gold-2026-11-28` (gold study: same verdict, first-pass researcher plus scored second opinion, never final);
`decision:antigravity-first-2026-11-28`; HARSHA/SHK second opinions in `research_notes/Antigravity/second-opinion-2026-11/` (not scored here).

## Addendum 29-Nov-2026 — page-citation checks (Gemini re-reading each cited page ±1)
| Company | Claims | yes | partly | no |
|---|---|---|---|---|
| AUTOAXLES | 112 | 96 | 16 | 0 |
| INDRAMEDCO | 80 | 61 | 18 | 1 |
| SUNFLAG | 131 | 117 | 13 | 1 |
| UTKARSHBNK | 112 | 96 | 15 | 1 |
| UTTAMSUGAR (v4, OCR) | 79 | 58 | 20 | 1 |
| VIYASH | 92 | 67 | 24 | 1 |
| **Total** | **606** | **495 (82%)** | **106 (17%)** | **5 (0.8%)** |
"partly" = right fact but wrong page/extra sub-claim; "no" = mostly small arithmetic/sum errors (e.g., VIYASH capacity sum off by 7 KL).
Self-check by the same model family — a floor on errors, not proof. Combined with our 45/45 number matches: agy is reliable enough
to be a standing second reader; anything entering a card still needs our own page check (L62).
