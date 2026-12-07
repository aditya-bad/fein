# MF-selling test — step 0 pilot result (07-Dec-2026)
Pilot: 20 random names from the universe, seed 20261207 (`shp.py pilot`), quarters ≥ Mar-2018 (no NSE XBRL before).
- **Parse rate: 608 / 618 quarters = 98.4%** (gate ≥ 90%: PASS); 608/611 = 99.5% of quarters that have an XBRL file. 20/20 companies.
  No XBRL link (7): Mar-2018 for INOXWIND, INDIANHUME, BANSWRAS, RALLIS, STERTOOLS, GILLETTE; STERTOOLS Jun-2021.
  Parse failures (3): AJOONI Mar-2018, BANSWRAS Dec-2021, DALMIASUG Mar-2022. A missing quarter only drops the two changes that use it.
- **Internal check:** computed MF % (MF shares / total shares) vs the filing's own reported MF %: **576/576 within 0.02 pp**
  (2025+ filings report a fraction; ×100 applied).
- **Parser-mapping check vs an independent field:** promoter % parsed from the XBRL vs NSE's `pr_and_prgrp` list field:
  **638/639 within 0.1 pp** (miss: AJOONI 13-Mar-2021, 52.44 vs 51.64).
- **Hand-check vs the human-readable SHP (10 rows, gate 10/10):** BSE blocks this cloud session (Access Denied) — not worked around;
  sent to the Pi (`hand_check_rows.csv`). The prereg is frozen only after the Pi returns 10/10.
- Note: the last 3 pilot companies' rows were lost from the CSV once (the file was replaced under the running writer by a git
  operation); re-appended from cache 07-Dec. Lesson: write outputs to $FEIN_DATA and copy into the repo at the end.
