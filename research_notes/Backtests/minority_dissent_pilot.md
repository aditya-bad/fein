# Minority-dissent pilot — extraction only (backlog #21 step 2, 05-Dec-2026)

Stage 2/3 (hard filter / signal) for `minority_dissent_prereg_DRAFT.md`. **No stock returns, blow-ups or other outcomes were
looked at or computed** — this pilot only measures whether the votes can be collected and read correctly.
It unlocks: freezing the prereg and the full extraction (~800 companies × FY2017–FY2021). Research, not SEBI-registered advice.

Code: `tools/governance/votes.py` (extractor), `tools/governance/pilot.py` (this pilot), tests in `tools/governance/tests/`.
Data: `research_notes/Backtests/minority_dissent_pilot/` — `sample.csv` (the seeded walk), `meetings.csv`, `resolutions.csv`
(390 resolutions, one row each), `pdfs.csv` (every announcement document tried), `pdf_resolutions.csv` (what the PDF parser read),
`summary.json`. Downloaded files are cached outside the repo in `~/fein-data/votes/` (not committed).

## 1. Method
**Sample.** `universe.csv` (1,547 symbols) shuffled with `random.Random(20261205)`; walked in that order; BSE scrip code from
`industry_map.csv` (`bse_code`, from BSE ComHeadernew/ISIN); market cap = `shares` (universe.csv) × BSE last price
(`getScripHeaderData` LTP, 04-Dec-2026 close) / 1e7; kept the first 20 inside ₹1,000–20,000 cr. 40 symbols walked
(3 had no BSE code, 17 out of band). Window 01-Apr-2017 – 31-Mar-2021. Plus SYMPHONY (517385) AGM 01-Aug-2025 as the known-answer check.
⚠ This is **today's** market cap and **today's** universe — fine for measuring extraction, wrong for the test (see §6, D1).

**Sources found (better than the draft assumed).**
1. **BSE structured "Voting Results" filings** — `api.bseindia.com/BseIndiaAPI/api/VotingResults/w?fromdt&todt&type&scripcode`
   (type 2 AGM, 3 EGM, 5 postal ballot, 6 court-convened; found in the bseindia.com Angular bundle). Each resolution row links an
   **XBRL instance** (`/XBRLFILES/VTUploadDocument/…xml`, 2017+; inline-XBRL `.html` from ~2024). Its contexts are
   Resolution × CategoryOfShareholders (Promoter / Public-Institutions / Public-Non-Institutions) × ModeOfVoting, with shares held,
   votes polled, for, against, promoter-interested flag, resolution text and type. Read exactly — no layout guessing, no OCR.
2. **Announcement PDFs** (scrutiniser report / Reg 44 outcome) via `bse_fetch.all_announcements`; downloaded AttachHis → AttachLive →
   `xml-data/corpfiling/CorpAttachment/<yyyy>/<m>/` (pre-2019 rows with `PDFFLAG=2` live **only** there; AttachHis/Live give 404/406),
   `pdftotext -layout` under `python3 -I`, parsed by a table reader; scans detected with `pdfimages -list` (page-size raster).

**API quirk:** `VotingResults/w` sometimes answers `{}` for a window that holds meetings (NAVA: 01/04/2017–31/03/2021 returns 4 AGMs,
01/04/2017–01/04/2018 and the no-date call return `{}`; MIDHANI's Sep-2019 AGM only appeared with ≤ 16-day windows). The tool retries
once, then halves the window down to 7 days. After that, the only windows still answering `{}` were JASH Apr–May 2018 (before it
listed). 227 VotingResults calls for 84 company × type series (2.7 per series).

**Measure.** non-promoter against-% = (inst_against + noninst_against) ÷ (inst_polled + noninst_polled); headline = all against ÷ all
polled; non-promoter turnout = (inst_polled + noninst_polled) ÷ (inst_held + noninst_held). Every row passes accounting checks
(for + against ≤ polled ≤ held per category; categories sum to the total).

## 2. Coverage
| | |
|---|---|
| Sampled companies | 20 (+ SYMPHONY check) |
| …with any meeting in FY2017–21 | **13**; the other 7 listed after the window (ROUTE Sep-2020 IPO, APTUS, PARADEEP, FUSION, INDIASHLTR, CELLO, JASH) |
| Meetings found | **70** (45 AGM, 19 postal ballot, 4 EGM, 2 court-convened); 2–8 per company, median 6 |
| Meetings with a structured XBRL file | **70 / 70** read, all 390 resolutions pass the checks |
| Meetings the XBRL path missed | **2 of 72** identifiable (JMFINANCIL AGM 25-Jul-2017, PUNJABCHEM AGM 14-Sep-2017 — no XBRL filed; JM's PDF is an image-only scan, PUNJABCHEM's PDFs have no category table) → **97% coverage**, the gap is early FY18 |
| Announcement PDFs tried | 187 rows: 70 are the XBRL disclosures themselves (no PDF), **117 / 117 PDFs downloadable** (AttachHis 61, CorpAttachment 56, AttachLive 0) |
| PDFs with a vote table (excl. 39 cover letters / proceedings) | 78; **63 (81%) are scans** (page images; many carry a scanner-OCR text layer); 23 image-only (no text at all) |
| PDF table reader on those 78 | 32 parsed and passing checks, 10 tables found but failing checks, 13 scans with unusable OCR text, 23 no text |

## 3. Accuracy
**Hand check (every number) — 16 resolutions × 12 numbers (held, polled, for, against × 3 categories) of the XBRL rows against the
PDF text** (scrutiniser/Reg 44 report; mode rows summed by hand where the PDF shows E-voting + poll separately):

| Company | Meeting | Resolution | Headline against % | Non-promoter against % | NP turnout % |
|---|---|---|---|---|---|
| TTKHLTCARE | 2019-08-09 AGM | #4 director appointment | 7.36 | 53.01 | 47.2 |
| TTKHLTCARE | 2020-09-11 AGM | #4 director appointment | 7.19 | 45.53 | 55.0 |
| GODREJAGRO | 2018-06-19 postal ballot | #1 employee share scheme | 2.96 | 12.19 | 66.6 |
| SATIN | 2019-07-06 AGM | #7 director appointment | 9.67 | 15.36 | 70.5 |
| MIDHANI | 2020-09-29 AGM | #3 director appointment | 3.97 | 24.01 | 56.4 |
| ORCHPHARMA | 2020-12-30 AGM | #11 related party | 0.07 | 0.07 | 0.0 |
| BOMDYEING | 2020-07-15 AGM | #5 promoter MD pay | 0.62 | 95.62 | 0.7 |
| JMFINANCIL | 2018-07-18 AGM | #5 related party | 34.95 | 34.95 | 21.6 |
| BAJAJCON | 2020-09-21 AGM | #3 director appointment | 11.21 | 22.74 | 59.6 |
| JMFINANCIL | 2019-07-19 AGM | #5 director appointment | 10.94 | 37.64 | 66.9 |
| SANGHVIMOV | 2020-09-25 AGM | #3 director appointment | 0.19 | 0.88 | 23.4 |
| GODREJAGRO | 2019-08-02 AGM | #3 director appointment | 0.04 | 0.34 | 27.0 |
| BOMDYEING | 2017-08-10 AGM | #8 director appointment | 2.85 | 24.57 | 14.4 |
| GODREJAGRO | 2020-07-31 AGM | #6 director appointment | 1.31 | 6.25 | 62.0 |
| SUDARSCHEM | 2020-09-04 AGM | #1 accounts | 0.00 | 0.00 | 45.0 |
| BOMDYEING | 2019-08-05 AGM | #8 promoter MD pay | 0.67 | 14.93 | 5.2 |

Result: **191 / 192 numbers equal, 0 wrong**; 1 not checkable (JMFINANCIL 2018 institutions' shares held is illegible in the OCR
text; the other 11 numbers of that row match). GODREJAGRO 2019 category holdings checked through the printed grand total. Chosen to
over-weight high dissent (the rows that matter), scans with OCR layers and digital PDFs, 10 of 13 companies.
**Known answer: SYMPHONY AGM 2025 s.186 limit — 34.54% non-promoter against (institutions 43.35%), headline 6.57%** from the XBRL
*and* from the PDF table — matches L72's 34.5%. (BSE holds two XBRL filings of that AGM, 3 minutes apart; the tool keeps the one
whose rows pass the checks, then the later one.)

**PDF table reader vs XBRL** (same resolution, rows passing checks): 189 pairs, 133 (70%) all 9 vote counts identical,
173 (92%) non-promoter against-% within 0.1 pt; the misses are OCR digit errors and category rows read one line off. Not good
enough alone; usable only as a fallback with a human/agy check.

## 4. Flag counts (count only — no outcomes)
390 resolutions, 13 companies. Flag categories (related party, s.186, s.180 borrowing/charge, scheme, preferential, remuneration): 60.
| Definition | ≥15% | ≥25% | ≥35% |
|---|---|---|---|
| Draft (broad categories, no turnout floor) | 14 res / 4 cos | **11 res / 4 cos** | 6 / 2 |
| + non-promoter turnout ≥ 5% | — | 6 / 4 | — |
| Proposed narrow (§6 D3–D4, turnout ≥ 5%) | 8 / 4 | **6 / 4** | 1 / 1 |
| Headline against ≥ 25% (what a screen sees) | — | 2 / 1 (JM related-party items, promoters barred from voting) | — |

The 11: NAVA 2019 #10 promoter-director pay (28.8%), JMFINANCIL 2018 #5/#6 related party (35.0%) and #9 s.186 (34.6%), BAJAJCON 2018 #6
MD pay (42.4%), BOMDYEING 2017 #1/#2 s.180 (77.8%, turnout 4.6%), 2018 #9 promoter MD pay (31.0%, turnout 5.1%), 2020 #5 #8 #9
(95%, turnout 0.7% — a single institution with 0.65 m votes). Director appointments, outside the flag set, carry the most heavy
dissent: 13 at ≥25% (11 with turnout ≥ 5%).
Rough scale: ~4 of 13 companies with meetings had ≥1 flagged resolution in four years; 800 companies would give on the order of
150–250 flagged companies — n is not the binding constraint, matching is.

## 5. Problems found
1. **Survivorship / look-ahead in the sample frame:** universe.csv is today's NSE list and today's market cap; 7 of 20 draws had no
   meetings in the window, and current cap is partly the outcome. Delisted/merged firms are absent.
2. **Tiny turnout:** BOMDYEING 2020 shows 95% "dissent" from 0.7% non-promoter turnout (one institution). ORCHPHARMA 2020 turnout 0.03%.
3. **Promoter tagging can be wrong after a control change:** ORCHPHARMA (post-IBC) shows "promoter" with 0.1 m shares while the new
   holding company's 3.99 cr shares sit in Public-Non-Institutions (its votes declared invalid on the related-party item).
4. **One holder can be the "dissent":** TTKHLTCARE 2019/2020 — a single non-institutional holder cast 0.90 m against, 53%/46%.
5. **Early FY18 gap:** ~3% of meetings have no XBRL; their PDFs are mostly scans.
6. Classification is keyword-based; a hand look at all ~100 flag-category and "other" rows found and fixed 5 misses (spaced-out "A u d i t o r s",
   "Cost Audiors", "divided", asset sales filed under s.180). Remaining ambiguity: "issue of securities up to ₹650 cr" (QIP vs preferential).
7. `VotingResults/w` answers `{}` intermittently — halving windows costs ~2.7 calls per company × type.

## 6. Definition changes suggested for the prereg (before freeze)
- **D1 Sample frame:** point-in-time — companies listed on BSE/NSE on 01-Apr-2017 with market cap ₹1,000–20,000 cr **as of that
  date** (BSE scrip master incl. delisted/suspended + `tools/universe/dead_companies.py`), not today's universe.csv or today's cap.
- **D2 Turnout floor:** a resolution counts only if non-promoter votes polled ≥ 5% of non-promoter shares held (sensitivity 10%).
- **D3 Categories:** preferential → only when promoter/promoter group is interested (allotment to promoters); remuneration →
  executive/promoter/KMP pay (MD, WTD, executive director, chairman, CEO/CFO, or promoter-interested), not cost-auditor fees or
  non-executive commission; split **asset sale** (s.180(1)(a) disposal of an undertaking, divestment of a subsidiary/stake) from
  s.180 borrowing/charge and decide now whether it is in the flag set (it is value-moving; 3 such resolutions in the pilot, none ≥25%).
- **D4 Unit:** the event is the company-meeting with ≥ 1 flagged resolution (JM's three items in one AGM = one event); cluster by company.
- **D5 Control-change guard:** drop meetings where the promoter group holds < 10% of shares (no controlling promoter, or an acquirer
  not yet reclassified).
- **D6 Source:** BSE structured voting XBRL is the primary source; PDFs only for meetings without XBRL (agy/Pi OCR, human check).
- **Coordinator's call (not recommended as primary, to avoid a forking path):** a secondary arm on heavy dissent against
  *director appointments* (most common heavy-dissent item; L68 CHENNPETRO pattern).

## 7. Cost / time for the full sample (~800 companies × FY2017–21)
- XBRL path per company: 4 meeting types × ~2.7 VotingResults calls + ~5 XBRL files ≈ 16 requests ≈ 30–40 s at ≥ 1.5 s apart →
  **~7–9 h** for 800 companies, no LLM tokens (deterministic parser). Adding the announcement listing for the gap check
  (~8 requests/company) → ~11–13 h. Disk ~0.5 MB/company (XBRL ~120 kB each).
- Gap meetings (~3% → ~70–100 meetings), mostly scanned PDFs: OCR with tesseract on the Pi or agy (page images), then a
  human/Claude spot check — a few hours of Pi time, small Claude use.
- **Recommendation: cloud/Pi deterministic XBRL parser for the full run (no agy needed for 97%);** send only the gap meetings'
  scanned PDFs to agy (Gemini, strongest model, "extract the 12 numbers, flag, don't judge") or Pi tesseract. Run it on the Pi as a
  background job (polite pacing, resumable caches) to save cloud usage; Claude verifies ~20 random rows + every flagged row.
