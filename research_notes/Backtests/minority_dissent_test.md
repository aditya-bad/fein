# Minority-dissent test — results (backlog #21, 05–06 Dec 2026)

Roadmap stage 2/3 (hard filter / signal). Unlocks: whether heavy minority dissent on value-moving resolutions earns a card
soft flag. Plan: `minority_dissent_prereg_DRAFT.md`, section **FROZEN DEFINITIONS — 05-Dec-2026** (frozen at 4fd8884, before
any outcome was seen). Analysis code `minority_dissent_outputs/analyse.py` was committed in ee86a7f (05-Dec 17:09 UTC)
before it was ever run on outcomes and was not changed afterwards. Research, not SEBI-registered advice.

## Verdict: **NOT ADOPTED**
Neither design passes. Primary (FY2018 cohort): flagged rows did *not* do worse — r5 +0.89x [−0.85, +3.39], o_fail −6.6 pp
[−17.4, +9.8]. Secondary event study: −0.8 pp/yr vs same-quarter unflagged meetings [−20.4, +14.5]. Decision rule needed
r5 ≤ −0.5x or o_fail ≥ +10 pp (CI excluding 0) **and** event study ≤ −5 pp/yr (CI excluding 0). Power was low (9 flagged rows,
25 flagged meetings), as stated at the freeze, so this is "no evidence of an edge", not "proven useless".

## 1. Frame and extraction
- **Frame:** card_strictness row rule on `solvency_india_outputs/panel.csv` → **205 rows / 129 companies** (FY2016 105, FY2018 100).
  BSE code = the panel's slug for 127 companies; **2 have no BSE listing** (Shrenik Ltd, India Power Corporation/DPSCLTD — BSE search by
  ISIN: no match) → 3 rows "unknown". No NSE vote tool exists in the repo; none was built.
- **Extraction** (`extract.py`, `tools/governance/votes.py` unchanged, ≥1.5 s pacing, cache `~/fein-data/votes/`, per-company copies in
  `minority_dissent_outputs/raw_votes/`): 127/127 companies, window 01-Apr-2017 – 31-Mar-2021.
  **760 meetings**: 690 from BSE vote XBRL, 10 from announcement PDFs (gap meetings), **60 "unknown"** (no XBRL; PDF a scan without text 20,
  scan with unusable OCR 8, PDF not downloadable 16, no vote table 9–10, table failing checks 3). 3,899 resolutions, 3,843 pass the
  accounting checks. Gap check: every vote-result announcement not 0–12 days after an XBRL meeting was treated as a meeting (70 such).
  In the primary window (01-Apr-2017 – 30-Sep-2018): 352 meetings, **38 unknown (11%)** — the early-FY18 XBRL gap the pilot predicted.
- **Flags (frozen D2–D5):** 438 flag-set resolutions → **35 qualifying resolutions in 25 company-meetings at 20 companies**
  (remuneration 19, s.180 5, s.186 3, preferential-to-promoter 3, related party 2, asset sale 2, scheme 1). Control-change guard dropped
  0 flagged meetings. Single-holder proxy (non-promoter against ≤ 2% of non-promoter shares): 1; dissent from one category only: 2.
  A single holder can't be identified from Reg-44 category tables; these are proxies.

## 2. Source check
- **Category, all 35 flagged:** read in full; 35/35 fit the frozen D3 set. 3 debatable, kept as coded: Texmaco 30-Sep-2020 #11 (renewing a
  promoter loan with a conversion right, coded preferential-to-promoter); Future Retail 2020 #3 and Zee Learn 2018 #2 (charge creation
  under s.180(1)(a), inside the s.180 category, see interpretation 4); Lanco Infratech Dec-2017 asset sale (company in CIRP, the XBRL
  "promoter" holds 99.6%, which can't be right; outside the primary window, one event in the secondary).
- **Numbers, flagged:** 14/35 had every non-zero number found in the PDF text. 5 more were checked by eye on page images, all matching:
  IHCL 2017 #8 (12/12), Zee Learn 2018 #1, Jindal Stainless 2018 #4, McLeod Russel 2017 #7, Texmaco 2017 #9. 2 partly matched
  (Ramkrishna 7/8, Texmaco 2021 4/7: OCR misses, no contradiction). **14 not checked against a source** (image-only scans not
  opened, or no PDF within 12 days: Jindal Poly 2017, Bajaj Consumer 2018). For those, only the XBRL accounting identities back
  the numbers. **0 discrepancies found.**
- **15 random unflagged (seed 20261205):** categories 15/15 correct. Numbers: 4 fully found in the PDF text, 5 partly (OCR text), 6 scans
  without text (not checked). No contradiction. Two near-misses outside the set by design: Syngene 2018 "provision of money for purchase
  of own shares" (67% np against, s.67 — not in D3) and Jet Airways 2019 loan conversion (17%).

## 3. Primary — FY2018 cohort (T = 30-Sep-2018; weights = panel `weight`; bootstrap by company, 10,000, seed 20261205, 95% percentile)
Row status: flagged 9, unflagged 66, unknown 25 (unreadable meeting in window 21, no BSE code 2, flag-set row failing checks 1,
no meeting in window 1).

| | Flagged (9) | Unflagged (66) | Difference [95% CI] | Rule |
|---|---|---|---|---|
| mean r5 (5-yr multiple) | 3.06x | 2.17x | **+0.89x [−0.85, +3.39]** | needs ≤ −0.5x → fail |
| winner (≥3x) | 18.0% | 23.2% | −5.1 pp [−29.8, +32.8] | — |
| o_fail (blow-up) | 5.4% | 12.1% | **−6.6 pp [−17.4, +9.8]** | needs ≥ +10 pp → fail |

Flagged companies: Bajaj Consumer (0.55x), Indian Hotels (3.10x), Jindal Poly (2.67x), Jindal Stainless (8.85x), McLeod Russel
(0.15x, failed), TCI Express (2.66x), Texmaco (2.41x), ZF CV Control (2.26x), Zee Learn (0.15x, failed). The positive r5 gap rests on
Jindal Stainless (weight 5.63) — the honest read is "no difference", not "dissent is good".
Size terciles (mcap cuts ₹1,871 / 4,270 cr), n flagged 4 / 2 / 3: r5 −0.09 / +3.34 / −0.29; o_fail −4.9 / −13.7 / −2.8 pp; all CIs wide.
(Small tercile winner −22.6 pp [−43.2, −5.4] is one of many cells; not in the rule.)

## 4. Secondary — event study (all companies, meetings 01-Apr-2017 – 31-Mar-2021)
25 flagged company-meetings (20 companies) vs 655 unflagged company-meetings; 8 with no usable price.
3-yr annualised excess vs Nifty 500: flagged **−9.8 pp/yr**, unflagged −10.4 pp/yr (small/mid caps lagged over 2017–24 in this panel).
**Flagged − same-quarter unflagged: −0.8 pp/yr [−20.4, +14.5]** → rule needs ≤ −5 pp/yr with CI below 0 → fail.
Prices: Yahoo adjusted close for 113 companies; panel Screener price series for 16 (delisted/renamed); 17 events where the series stopped
on a company the panel marks o_fail were scored as 0x (the panel row rule).

## 5. Sensitivities (descriptive, no weight)
| Variant | Primary flagged rows | r5 diff [CI] | o_fail diff [CI] | Event study pp/yr [CI] (n events) |
|---|---|---|---|---|
| Base | 9 | +0.89 [−0.85, +3.39] | −6.6 [−17.4, +9.8] | −0.8 [−20.4, +14.5] (25) |
| Turnout ≥ 10% | 8 | −0.28 [−1.28, +0.47] | −5.4 [−17, +16] | −1.5 [−22.5, +14.7] (24) |
| Threshold 15% | 12 | +0.72 [−0.64, +2.49] | −8.8 [−19, +2] | −6.2 [−23.4, +8.2] (40) |
| Threshold 35% | 5 | −0.78 [−2.22, +0.56] | +2.6 [−15, +88] | +2.8 [−17.8, +24.7] (17) |
| Asset sales excluded | 9 | same as base | same | +0.1 [−20.3, +15.4] (23) |
| Control guard off | 9 | same as base | same | −1.4 [−21.0, +14.0] (25) |
| Unknown rows as unflagged | 9 (of 100) | +0.63 [−1.11, +3.03] | −4.9 [−14, +11] | — |
| *Director-appointment dissent (exploratory)* | 12 | +0.99 [−0.67, +3.42] | −8.8 [−17, −1] | +2.2 [−10.1, +14.5] (54) |
None passes the rule. The strictest cut (≥35%) leans the hypothesised way on r5 (−0.78x) but on 5 rows with a CI across 0.
Director-appointment dissent, the commonest heavy-dissent item, shows nothing either.

## 6. Interpretations and deviations (fixed before outcomes unless marked)
1. CI level was not frozen → **95% percentile**, two-sided (in analyse.py docstring before the run).
2. T for FY2018 rows = the panel's snapshot date, 30-Sep-2018. Row "unknown" = no BSE code / no meeting / unreadable meeting / flag-set
   row failing checks; reported, left out (sensitivity: as unflagged).
3. Gap-meeting dates = the announcement date (meeting date not in the filing metadata), 10 meetings.
4. "s.180(1)(c) borrowing limits" read as votes.py's `s180_borrowing_charge` (borrowing limits + the charge that secures them); asset
   sales separate and in the set.
5. **Deviation:** index = ^CRSLDX (Nifty 500 *price* index; Yahoo carries no TRI) against dividend-adjusted stock prices → about +1–1.5 pp/yr
   in the stocks' favour, the same for both groups, so it cancels in the flagged − unflagged difference. Screener price series (no dividends)
   for 16 companies Yahoo no longer carries.
6. **Deviation:** the hand check did not cover *every* flagged resolution against its source: 14/35 rest on XBRL identities only
   (image-only scans not opened here; agy/Pi OCR would close it). No discrepancy in the 21 checked fully or partly.
   **Closed in part 07-Dec-2026** (agy job `minority-dissent-scancheck-2026-12`, Gemini 4 Neon High, blind transcription of the 13 flagged
   resolutions still unchecked after excluding pages already checked; Pi OCR of the BSE scans): 7 resolutions transcribed in full —
   **83/84 vote cells equal ours** (±1 share) and all 7 non-promoter against-% equal ours. The one difference (Lanco 2017 r8, non-institution
   shares held 222,403 vs ours 2,224,043) is an OCR digit drop on an upside-down scan; it does not enter against-% (96.79 both).
   Not verifiable (6): Texmaco 30-Sep-2020 r8/r10/r11 (category table illegible in the scan; totals readable only), and Jindal Poly
   2017-11-07 r5, Prestige 2020-12-11 r1, Bajaj Consumer 2018-07-23 r6 (no BSE attachment). **No discrepancy found; verdict unchanged
   (NOT ADOPTED).** Comparison: `research_notes/Antigravity/queue/minority-dissent-scancheck-2026-12/` vs `minority_dissent_outputs/resolutions.csv`.
7. **Deviation:** 2 companies (3 rows) not on BSE → unknown; no NSE vote source in the repo.
8. Run split across 05–06 Dec by a usage limit; extraction resumed from cache, no code change.

## 7. What this means
- No card soft flag. Keep L72's rule as a **reading habit** (for every ≥25% dissent net of promoter votes, write down what it enables and
  whether it gets used) — the SYMPHONY pattern stays a deep-dive question, not a score.
- What would change this: a forward log (2026+) with many more events, or a narrower hypothesis (e.g. dissent on loans/investments
  *into group entities* followed by use of the limit). Not queued unless the coordinator wants it.

Files: `minority_dissent_outputs/` — `extract.py`, `prices.py`, `analyse.py`, `handcheck.py`, `frame.csv`, `coverage.csv`, `meetings.csv`,
`resolutions.csv`, `flags.csv`, `row_flags.csv`, `events.csv`, `price_map.csv`, `handcheck_auto.csv`, `results.json`, `raw_votes/`.
