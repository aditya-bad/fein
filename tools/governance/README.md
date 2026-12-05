# FEIN governance tools

Roadmap stage 2/3 (hard filter / signal): minority-shareholder dissent, net of promoter votes
(prereg `research_notes/Backtests/minority_dissent_prereg_DRAFT.md`; lessons L68, L70, L72).

| File | Job |
|---|---|
| `votes.py` | Per-resolution AGM / EGM / postal-ballot / court-convened voting results for a BSE scrip: Promoter, Public-Institutions, Public-Non-Institutions × shares held, votes polled, for, against; promoter-interested flag; resolution category; **non-promoter against-% = (inst_against + noninst_against) / (inst_polled + noninst_polled)**; headline against-%; accounting check. |
| `pilot.py` | The 20-company extraction pilot (seeded sample, coverage / scanned share / PDF-vs-XBRL agreement / flag counts). Extraction only — no returns or outcomes. |
| `tests/test_votes.py` | Offline tests on three tiny fixtures cut from public SYMPHONY filings (PDF text, plain XBRL 2017, inline XBRL 2025). |

## Sources (all public BSE; ≥ 1.5 s between requests through `tools/bse_fetch.py`, `curl --http2`)
1. **Structured "Voting Results" filings (primary).** `api.bseindia.com/BseIndiaAPI/api/VotingResults/w?fromdt=dd/mm/yyyy&todt=…&type=2|3|5|6&scripcode=…`
   (AGM | EGM | Postal ballot | Court convened). One row per resolution; `Fld_XMLName` points to an XBRL instance on
   `www.bseindia.com/XBRLFILES/…` (plain `.xml` 2016+, inline-XBRL `.html` ~2024+). Contexts are Resolution n ×
   CategoryOfShareholders × ModeOfVoting, so the Reg 44 table is read exactly. The API sometimes answers `{}` for a
   window that has meetings (and for the no-date call) — the tool halves the window until it answers.
2. **Announcement PDFs (fallback, and coverage study).** `bse_fetch.all_announcements`, category AGM/EGM / Postal
   Ballot, subject = scrutiniser report / voting results / outcome of meeting. Download order AttachHis → AttachLive →
   `xml-data/corpfiling/CorpAttachment/<yyyy>/<m>/` (pre-2019 rows with `PDFFLAG=2` exist only there). Cached in
   `~/fein-data/votes/pdf/` (outside the repo), `pdftotext -layout`, parsed by `parse_pdf_text`; scans are detected with
   `pdfimages -list` (page-size raster) and marked, not OCR'd (no OCR in the cloud — Pi tesseract / agy).

Downloaded files are untrusted: always run with `python3 -I`. API answers are cached in `~/fein-data/votes/api/`.

```bash
python3 -I tools/governance/votes.py scrip 517385 --from 20250701 --to 20250831 --out /tmp/sym.csv
python3 -I tools/governance/votes.py scrip 513023 --from 20170401 --to 20210331 --pdf-too   # also every PDF
python3 -I tools/governance/votes.py parse-pdf ~/fein-data/votes/pdf/<file>.pdf
python3 -I tools/governance/votes.py parse-xbrl ~/fein-data/votes/xbrl/<file>.xml
python3 -I tools/governance/pilot.py sample|run|summary
python3 -I tools/governance/tests/test_votes.py
```

Resolution categories (keyword rules, first match wins): accounts_dividend, auditor, scheme, related_party,
s186_loans_investments, asset_sale (180(1)(a) disposal of an undertaking, divestment of a subsidiary/stake),
s180_borrowing_charge (180(1)(c) borrowing and 180(1)(a) charge/mortgage),
preferential, remuneration, director_appointment, other. Flag set = related_party, s186, s180, scheme,
preferential, remuneration. Research data, not SEBI-registered advice.
