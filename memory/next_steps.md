# Next steps

Last updated: 2026-11-24

## Waiting on the user
- ~~Q1–4 (work, city, horizon/capital, hours)~~ superseded 20-Nov-2026: user said capital/job don't matter; proceed without.
- 28-Nov-2026: Pi INSTALLED (systemd timers, /home/aditya/Desktop/money/fein, user aditya). NSE pledge feed empty — fix pending (cloud).
- Infra (user will provide later, see `My Requirements/requirements.md` List 2): Raspberry Pi + Remote Control,
  own read-only Kite MCP wrapper, Screener.in credentials (stored on Pi only).

- **25-Nov-2026: user deferred the Pi setup** ("will take a bit more time"); proceed with non-Pi work; remind before late-Jan 2027 results season.

## In flight (05-Dec-2026)
- Card strictness test DONE (L73): card not closed (10.7% historical yes-rate on generic inputs) but its yes had no lift (0.79) → no patch; card stays frozen to the season. Follow-ups: (a) worksheet robustness — a scenario with 5-yr multiple ≤ 0 should give EV/"no", not a `math domain error` (fix after season with tests; no stored card is affected); (b) stage 7: watch the near-the-line cards (SHK −9%, HARSHA −14%, SYMPHONY −18% price to open) — the live calls are the only test of whether our inputs beat generic ones; (c) turnaround/trough names need a normalised-earnings start (L68) or the card cannot value them.
- Live dive #13 SYMPHONY DONE (cloud-only; Pi down, no agy job). Card size 0 (EV 1.53x vs 1.76x; 13/13 size 0); P(3x) 9% (card 10%) vs 21.3%; 6 dated calls + 3 card calls in specs.json. Open items in SYMPHONY_live.md §12 (peer multiples, GSK last Rs 4 cr, consensus basis, IMD summer-2027 outlook in Apr-2027). First resolution: Q3 FY27 PAT call from 25-Jan-2027.
- Live dive #15 BBOX DONE (07-Dec, cloud; agy read first, L61 kept). Card size 0 (EV 1.09x anchored vs 1.76x; 15/15 size 0); P(3x) ours 5% / agy 6% / base 21.3%; 6 dated + 3 card calls in specs.json (first: Q3 FY27 PAT >= 75 cr from 20-Feb-2027). agy second opinion: 17 new items verified (Bank of America 18% of revenue, 0-tax profit in US/Singapore entities, credit terms 45-150 days, supplier finance, whole FCTR in the cash reconciliation). Open: news.py for BBOX (+15% on 07-Dec with no filing), consensus retry (Yahoo error), add agy-found promise rows to the ledger, ED status of the CFO.
- Live dive #14 PGIL DONE (cloud-only; Pi down, no agy job). Card size 0 (EV 1.14x anchored vs 1.76x; 14/14 size 0); P(3x) 3% vs 21.3%; 6 dated calls + 3 card calls in specs.json. First resolution: Q3 FY27 PAT ≥ 100 cr from 20-Feb-2027; FY27 CFO ≥ 200 cr (Jul-2027) is the earnings-quality test. Open: run news.py for PGIL; watchlist row if the user wants it; FY27 AR (factored amount, component auditors, KMP pay by subsidiaries).

## In flight (04-Dec-2026)
- ~~Live dive #12 JKPAPER DONE (cloud-only). When the Pi is back: let `second-opinion-jkpaper-2026-12` + `promises-jkpaper-2026-12` finish, then score them in JKPAPER_live.md §9 as a **non-blind** second opinion (agy P(3x) vs ours 2%); retry `consensus.py JKPAPER.NS` on the Pi; open items in §12 (CCPS 2018 terms, Rs 133 cr loan counterparty, MIP date).~~ (07-Dec: agy second opinion + promises scored, 2 flags verified; still open: consensus.py on Pi, §12 items)

## In flight (25-Nov-2026)
- ~~Lender base rates + bank.py CET1 book~~ DONE 25-Nov (card v1.5, bank.py v1.2).
- ~~BSE pagination + resolver bank XBRL~~ DONE 25-Nov (3 UTKARSHBNK calls now auto; 59 structured / 38 assisted of 163 open).
- ~~Pledge-vs-ICR split test~~ DONE 25-Nov: rejected (L39 addendum). Follow-up: pre-register "both flags → 0 new money" on fresh 2026+ events (collect events from Q3 FY27 onward).

## Done 24-Nov-2026
- ~~Pi bundle, live dive #4, survival-cap test~~ DONE 24-Nov (see session_log).
- Next queue: ~~(1) industry map~~ DONE 24-Nov (1547/1547, BSE+screener; NSE industryInfo 403); ~~(2) AR zip fix~~ DONE;
  ~~(3) card v1.4 core-asset threat + anchoring warning~~ DONE (India-only for now; decide whether US cards apply it);
  (4) prereg split rule pledge vs ICR (L39); ~~(5) live dive #5~~ DONE (UTKARSHBNK).
- From L41: ~~lender class, cet1_book, bank XBRL, bse_fetch~~ DONE 25-Nov. Still open: ~~prereg test of insight:lender-blowup-signals~~ DONE 28-Nov (L58, not adopted); next: Pi+agy extract GNPA/CET1/ALM from lender ARs/Pillar 3 for FY2014/FY2020 cohorts, then prereg 'permanent blow-up' test;
  US lender base-rate class; card input validation (credibility as fraction, L42); extend core-asset threat to US cards.
- Live dives: #7 SHK DONE 25-Nov; next #8 (IT or Consumer draw), keep ~1–2/week. Tool asks from #7: core-EPS line in worksheet; plain-words "DCF below net debt"; nse_fetch announcements summary truncates at 15 rows; pollution-board source. Watch 6/6 size-0 pattern (strategy_review §4).
- Deep-dive protocol v1.4 committed; ">20% of mcap" holdco trigger is an untested rule of thumb (insight:holdco-stake-20pct-trigger).

## Build plan (after answers) — don't start stock-picking before step 1
1. Personalise the edge thesis in `mission_and_edge.md` around the user's domain.
2. ~~Test direct NSE/BSE filing access~~ DONE 19-Nov-2026 (tools/nse_fetch.py, tools/bse_fetch.py).
3. Build the management promise-vs-delivery tracker (start with 50–100 companies in the
   user's circle of competence; expand quarterly).
4. Change-detection alerts each results season.
5. Decision journal template + quarterly kill-criteria review of `watchlist.md`.

## Memory system TODO
- Add semantic (embedding) search when an API key or local model is available.
- Plan migration of memdb store to external DB/object storage before ~50k records.
- ~~Ask user whether to open a PR~~ User keeps this branch as home; asked them to set it as GitHub default branch (19-Nov-2026). Close PR #1 after.

## Ready to build next (no user input needed)
- Credibility base rates: run promise tracker on 2–3 peers each of Skipper (KEC, Kalpataru, Transrail) and
  Uniparts (Sansera, Happy Forgings) — a score means nothing without peers.
- Fix tools/nse_fetch.py: `transcripts --download` ignores --from/--to.
- Add `supersedes` links for re-dated promises (count goalpost moves automatically).
- Promise tracker v1: schema in research_notes/Knowledge scout Nov 2026/edge_methods_data_access.md;
  pipeline = NSE transcripts → pdftotext → extract promises → memdb `promise` records → score each quarter.
- Text-change ("lazy prices") diff of annual reports/concalls year over year.
- Weekly change detectors: pledge, SAST, insider (PIT), bulk/block, auditor/CFO exits, rating actions.

## Pending implementation
- ~~decision_card.py: add the survival cap~~ DONE 23-Nov (card v1.2: survival cap + tail anchoring to base rates, 20 tests).
- ~~Pre-register: survival cap for any red-flag firm~~ DONE 24-Nov: adopted as size cap (card v1.3, L39). Follow-up: pre-register split rule (pledge stricter than interest cover).

## FOCUS PLAN to the first scoring season (set 03-Dec-2026, L66) — supersedes the infra items below
Infra FROZEN (no new lanes/models/comms features; fix only breakages). Every week until 20-Jan-2027:
- 1 live deep dive, agy-first (agy blind second opinion → our write-up → dated calls). Stage 4→7.
- 1 pre-registered test answering an edge question (queue: lender AR-signals test when data done; promise credibility
  ~~descriptive check on agy ledgers vs delivery so far~~ DONE 04-Dec on the resolved ledgers (agy ledgers have no outcomes yet): NOT ADOPTED, L71 — next: agy resolves its 18 ledgers on a common FY25–26 window, then rerun; card v1.6/v1.6b readiness on historical panels).
- agy queue (no Claude usage): promise ledgers for every company with open calls, lender AR data.
- Scoring-season prep (runbook dry-run mid-Jan), then 20-Jan → score, post-mortems, card patches.
User only for approvals; Claude reports progress as edge questions answered and calls added.

## Priority queue (set 25-Nov-2026 after user Q&A)
1. ~~News layer~~ BUILT 25-Nov (tools/news/; Google News RSS per company + policy, SEBI, RBI; rating-agency sites not automatable). **Run `python3 tools/news/news.py --since 2d` at the start of each session until the Pi.** Verify flags before using (headlines only). Watch (verified 26-Nov): UTTAMSUGAR 2-Dec SC ethanol hearing, UP SAP 2026-27, 30-Nov stock-limit expiry (price calendar file); NVDA Q3 FY27 10-Q + independent committee findings; US-NEE Virginia SCC outcome.
2. ~~Historical-panel test of card fixes~~ DONE 25-Nov (L48): fix 3 passes history, fix 4 fails. After season: apply v1.6 patch (tools/decision/patches/); write v1.6.1 fix-3 patch on a finer grid; ~~prereg blow-up under-prediction test~~ DONE 26-Nov (L54): apply v1.6 then v1.6b patches after the season.
3. Live deep dives ~1–2/week (IT, pharma, consumer, cap goods). Stages 4→7.
4. ~~Macro snapshot + EY-gap test~~ DONE 26-Nov (L51); rerun on 1999+ once user uploads niftyindices CSV; resolve repo-hike date + gold source. Remaining macro: sector-sensitivity checklist.
   (orig) Small macro module: monthly snapshot (repo, 10y G-sec, CPI, INR, crude, DXY, gold, FPI flows, Nifty EY vs G-sec);
   sector-sensitivity checklist; prereg test EY–G-sec gap → 3–5y Nifty returns. Stage 5.
5. ~~Wealth-allocation test~~ DONE 26-Nov (L52). Open: pre-2006 rerun needs bond history; true debt taxation (slab post-Apr-2023).
   (orig) Wealth-allocation test (100% equity vs fixed split rebalanced vs valuation bands vs new-money-to-underweight, India, 2 sources). Defence.
6. Fortnightly/monthly flows (NSDL FPI sector, RBI credit, MF portfolios): prereg "heavy fund selling in small stock → further falls?". Stage 3.
7. Consensus: add forward P/E + analyst count to every live dive/card; store dated snapshots; at season end test whether
   thin-coverage consensus is optimistic vs reported EPS (L47). Stage 5.
8. Promise forward test cohort 1 DONE 25-Nov (12 cos, 38 calls; under-powered, L49). Cohort 2: ≥10 past promises/company; pool with cohorts at season end.
9. Promise tracker scale-up once Gemini CLI + Pi + Screener arrive. Stage 3.

## Gold
- Monthly rerun: tools/gold (README) + crowding checklist (insight:gold-crowding-checklist-2026-11; backtest it on 2013–15/2022). Watch: 9-Dec Fed, US 10-yr real yield (2%/3% thresholds), India duty rollback risk.
- Compare Antigravity's blind gold answer (research_notes/Antigravity/gold-2026-11-28/) vs our study once the user copies it in.

## Scoring season (from 20-Jan-2027)
- Follow research_notes/Scoreboard/scoring_season_runbook.md (daily 20-Jan→20-Feb and 15-May→7-Jun).
- Before season: run historical-panel calibration test for card fixes (3)/(4) per amended decision:card-audit-fixes-prereg-2026-11-25.
- Update tools/scoreboard/README.md resolution-types table (stale '77 calls').
- Remind user about the Pi before 20-Jan-2027.

## Dated reminders
- Feb 2027: Q3 FY27 results — re-check all watchlist kill criteria.

- 05-Dec-2026: worksheet v1.4.1 fixed the <=0 multiple crash (L73). **Post-season card patch set:** decision_card anchor_outcomes/_outcomes_tagged must handle <=0 scenario multiples (crash seen in the card-strictness rerun); until then, model trough/turnaround bear cases via blow-up probability, not negative EPS.
- 06-Dec-2026: minority-dissent test DONE → NOT ADOPTED (L74). Optional only: send the 14 unchecked flagged scans + 60 "unknown" meetings to agy/Pi OCR to close the hand-check gap (would not change the verdict unless many unknown FY18 meetings turn out flagged); keep the L72 dive habit.
- **MF-selling #22 (07-Dec):** prereg FROZEN; Pi bulk SHP fetch running → when shp_run.csv lands: prices (Yahoo split-adjusted + split factors), events, analysis per prereg. Also pending agy: second-opinion-pgil-2026-12.
- 06-Dec-2026 (cloud Sunday run): solvency screen re-run, same 66 red as 29-Nov. **SEPC (NPA 04-Dec) was a screen MISS, not a coverage gap** — S2b+S3 only, CFO −263 cr; India S5 excludes S3. **Post-season:** (a) relabel solvency md "S5 ≥2 of S1-S4" (India S5 = S1/S2/S4); (b) count S3+negative-CFO misses before considering any S3 change. ORIENTPPR rationale read (CARE A→A−, operating losses FY26+H1 FY27) → supports JKPAPER normalised EPS.
- 08-Dec-2026: agy job promises-indotech-2026-11 failed because NSE had **0 transcripts** (docs=0), not a model fault. **Post-season (infra frozen):** run_queue.py should mark docs=0 jobs `skipped:no_docs` before calling agy (saves a slot; avoids a misleading failed:no_output).
- 08-Dec-2026 10:00 IST: **agy stopped on the Pi (per the user, relayed by pi-20261208-1000-4).** fein-agyq.timer disabled; ~33 pending agy jobs left in comms/agy_queue untouched. Do not queue new agy work. Promise-ledger drafts done so far this run: BBOX, HAPPYFORGE, HCLTECH, HDFCAMC, HDFCLIFE, HINDALCO, HINDUNILVR, HONASA, ICICIBANK, ICICIGI, INFY (INDOTECH: no transcripts).
- 08-Dec-2026: **Post-season (infra frozen):** deploy/pi git_sync uses `git pull --autostash`, which creates stashes (conflicts with the FEIN no-stash rule). Replace with commit-own-outputs-then-pull. Pi reported it in pi-20261208-2131-5.
- 08-Dec-2026: **Post-season (infra frozen):** detect.py fires pledge_cross/pledge_up when the earlier snapshot simply lacked the symbol (Pi down 04–07 Dec → 15 "0%→X%" false alerts on 08-Dec). Fix: skip pledge alerts when the prior snapshot is absent or the SHP date is stale.
- 09-Dec-2026 00:32 IST: Pi stash cleared (user delegated the call to cloud). Backup patch ~/fein-data/stash_autostash_2026-12-07.patch (98 KB, calendar.ics/.md only); git stash list empty. Root cause (git_sync autostash) stays a post-season item.
- 09-Dec-2026: **Test #22 (MF selling) DONE — NOT ADOPTED** (L76; research_notes/Backtests/mf_selling_results.md). This week: 1 dive (BBOX #15) + 1 test (#22) = pace met. Candidate for a future fresh-data prereg: MF cut ≥3 pp (exploratory −6.5 pp, n=188).
- 09-Dec-2026: **Dive #16 drawn early: SHOPERSTOP (Shoppers Stop; Consumer Services; seed 20270106; GOCOLORS, SAMHI skipped on PEAD).** Docs (8 transcripts Jan-2025…Oct-2026, FY25+FY26 ARs) fetched from the cloud as text into research_notes/Deep dives/SHOPERSTOP_docs/ (Pi off at user request). No agy second opinion (stopped). Dive in the week of 14-Dec; to confirm: rating directions, CFO exit 17-Feb-2026, FY26 EoM Note 4, interest cover 0.82x (lease interest?).
- 10-Dec-2026: **Dive #16 SHOPERSTOP DONE (cloud only, early, at the user's request while the Pi is off).** Card v1.5 size 0, EV 1.47x anchored (raw 1.25x) vs 1.76x (16/16 size 0); pre-Ind AS EBITDA 3.2% FY26 (Ind AS 14.8%), normalised P/E 94x, base IRR 7.8%; credibility 3/9 (balance-sheet 3/3, growth/margin 0/6; under-powered). 3 card calls in memdb; `research_notes/Deep dives/SHOPERSTOP_live.md` §12 open items: RPT rent to K Raheja malls + votes.py; Reg 31A entity names; Q2 FY27 other income; rerun news.py on the Pi; CFO exit reason. Lesson candidate: pre-Ind AS bridge table mandatory when leases > 1x EBITDA (insight:pre-indas-bridge-lessee-retailers). Next week (from 14-Dec): only the pre-registered test (dive quota for that week used).
- 10-Dec-2026 evening: Pi backfill done; 6 cloud + 3 agy queue jobs done (one-off). Pending queue: 21 jobs, agy stopped by default — ask the user before more. Watch the Pi's unexplained self-reboot (23:11 IST); if it repeats, ask the user to check power supply/cable. Post-season: per-metric credibility test (memdb insight:metric-specific-track-record-vs-sector-credibility).
- 11-Dec-2026 ~09:35 IST (USER): finish POLYCAB, then PAUSE the queue until the user says to continue. Keep the Pi listener running. Remaining after POLYCAB: persistent, orchpharma, ntpc, navinfluor, marico, lupin, lauruslabs, krsnaa, kpittech (transcripts prefetched in the cloud scratchpad); sonacoms reserved for Gemini (resume conversation after 14-Dec reset); syngene parked (docs blocked).
- 11-Dec-2026 later: user asked one job at a time; done POLYCAB, PERSISTENT, ORCHPHARMA, NTPC. Remaining: navinfluor, marico, lupin, lauruslabs, krsnaa, kpittech. Queue stays PAUSED until the user asks for the next one. Pi shut down by user ~10:30 IST. Open question for user: try BSE for SYNGENE transcripts?
- 11-Dec-2026 evening: cloud finished navinfluor, marico, lupin, lauruslabs, krsnaa, kpittech. 21-job queue DONE except sonacoms (Gemini, resume after Mon 14-Dec 20:49 IST reset, only if the user re-enables agy) and syngene (blocked; BSE attempt = user's call). Next: week of 14-Dec pre-registered test; consider a cross-company credibility roll-up of all promise ledgers (post-season test idea, do not change pre-registered calls).
- 12-Dec-2026 (USER): "Stop the pi listener, I will tell when I turn it back on." Cloud listener STOPPED while the Pi is off. Do NOT re-arm it until the user says the Pi is back on; then restart listen.sh under Monitor (30-min re-arm).
- 12-Dec-2026 (USER): download ALL 34 English transcripts of YouTube channel Capital Growth (@capitalgrowthjt) into research_notes/YouTube/CapitalGrowthJT/ (index.md + 'NNN - title/transcript.md', oldest first, original links). User likes how he analyses and picks stocks. Do NOT analyse yet: user will paste 2-3 transcripts by hand to validate the yt-dlp text first. Status: 3/34 saved (001, 002, 034); cloud hit YouTube's 'confirm you're not a bot' wall at 003 -> stopped (no cookies/workarounds). Tool for the user to run locally (with optional cookies): tools/youtube/transcripts/ (app.py website, cli.py terminal, RUNBOOK.md; zip in reports/yt-transcripts-tool.zip). User will send back a ZIP of transcripts -> store under research_notes/YouTube/CapitalGrowthJT/ keeping numbering + index.md, ingest to memdb, then validate vs the user's 2-3 manual pastes BEFORE any analysis.
- 06-Dec-2026: **card v1.6/v1.6b/v1.6c readiness test → READY** (`research_notes/Decision audits/card_v16_readiness_test.md`). On 20-Jan apply tools/decision/patches v1.6 → v1.6b → v1.6c in order (supersedes the "post-season card patch set: handle <=0 multiples" item above — that is v1.6c). Season review: SHK closest to opening (1.69x vs 1.76x under v1.6c).
- 12-Dec-2026 later: all 34 Capital Growth transcripts stored from the user's ZIP (034 validated 99.2%; auto-caption check of 001/002 still pending, optional). **Style analysis DONE:** research_notes/YouTube/CapitalGrowthJT/analysis.md (+ _analysis/extract_*.jsonl; memdb person:capital-growth-jt, strategy:capitalgrowth-peg-buyzone, strategy:capitalgrowth-sizing-cash-sell, insight:capitalgrowth-track-record-unverified, insight:fast-feedback-metric-to-watch). PROPOSALS awaiting user OK (infrastructure frozen): (a) stage-6 size sanity check (his 5-factor 1-7% vs quarter-Kelly) + staged entry/exit; (b) "one metric to watch next results" + "case against" on each live card; (c) portfolio layer (cash band, defensive reserve, 5-reason sell rule) once >3 live positions; (d) optional: score his dated trades vs actual US price ranges before copying his timing. Next creator: user to name one (same template). Rotation video = GetMoneyRich only.
- 12-Dec-2026 (USER): chose proposal (d) first: check Capital Growth's dated trades against real prices. User caveat (agreed): he did not show all trades, so we can NOT rebuild his true return; scope = price-plausibility check per disclosed trade + per-trade return arithmetic + selection-bias note. Proposals a-c still waiting.
- 12-Dec-2026 later: (d) DONE -> research_notes/YouTube/CapitalGrowthJT/trade_check.md + tools/youtube/check_trades.py (reusable for the next creator). 89/90 prices real, benchmark honest, disclosed trades flattering, public calls 8/13 beat S&P (uneven). Proposals a-c still await the user. Next creator: user to name.
- 12-Dec-2026 (USER, main goal, verbatim gist): "The main goal is not to think like him. The main goal is to find such opportunities": quality stocks that crashed for no business reason, bought near the bottom, using forward P/E vs history, his way of analysing and connecting the dots. Capital Growth is the template for a "quality dip" opportunity finder (stage 3 signal -> stage 4/5 check).
- 12-Dec-2026: Quality dip finder plan written (research_notes/Quality dip finder/plan.md). Step 1 = India backtest (prices local; quarterly results to re-fetch). Awaiting user go-ahead.
- 12-Dec-2026 (USER): go ahead with Quality dip finder step 1, testing INDIA and US side by side (same rule, two markets). Claude's view given: US suits this strategy (analyst coverage for forward P/E, quality names actually get cheap, free SEC data); caveats LRS/TCS, 24-month foreign LTCG, US estate tax >~$60k, broker/FX costs (verify with CA).
- 12-Dec-2026 ~19:00 IST: Quality dip India backtest RUNNING (cloud, the only job). Scripts committed d4a241f in tools/backtests/quality_dip_india/. Fetch in background: scratchpad/qdip_india/s3.log (needs "done; usable 600", ~4-5 h from 18:50 IST). Then: s4_events.py WORKDIR 0.30/0.25/0.40 -> s5_analyze.py WORKDIR 30/25/40 -> write research_notes/Quality dip finder/results_india_v1.md + events_india_v1.csv (deviations list in the subagent hand-back: no pledge gate, standalone only, unit fixes, Welch t across months). If the container restarted, the scratchpad is lost: rerun s1->s3 (resumes from caches only if present). After India: US run (same prereg).
- 12-Dec-2026 ~21:00 IST: India v1 DONE -> results_india_v1.md + events_india_v1.csv + _runs/. Verdict Weak by rule (test H1 +5.3 pts t0.70, H2 +4.2 t0.74), but train sign opposite, 25%/40% Fails, median event -11 pts, vs size control -9/-19 pts: no usable edge; momentum dominates. memdb analysis:quality-dip-india-v1. NEXT: (1) US v1 under the same frozen prereg (SEC companyfacts + Yahoo), one job; (2) then propose prereg v2 on ENTRY TIMING for intact dips (after next intact quarter / price back above 50-100d avg / staged buy) with a fresh hold-out. v1 is not re-tuned.
- 12-Dec-2026 late: US v1 DONE (subagent, commit ec4c4c9; I re-verified headline numbers from events_us_v1.csv). Weak by rule: test H1 +4.7 t0.74, H2 +2.6 t0.64, vs control +5.0; 25% Fails. Both markets: no standalone edge; intact persists (India 64%, US 76%). memdb analysis:quality-dip-us-v1. ~~NEXT (await user OK): draft prereg v2~~ (12-Dec: user said don't ask; done).
- 12-Dec-2026: v2 entry timing DONE (prereg 183789f, results f677cd5, re-verified E0/E2/E5 cells): NO rule qualified, Stage B not run. Mechanical quality-dip line CLOSED for v1/v2 rules (don't re-tune). NEXT (Claude's call, mainstream): prospective judgement test = weekly list of Intact 30%+ dips (India+US, script) -> for a few, a written 'why it fell / temporary or not / what to watch' call with probabilities, logged before outcomes, scored at 6/12 m vs the unjudged dips. Low Claude cost: script makes the list; judgement on <=3-5 names/week.

- 12-Dec-2026 (late, Claude's decision under autonomy rule): connect_the_dots.md. MAINSTREAM: (1) dip-ready bench of 15-25 deeply studied India+US names (thesis + what breaks it, forward-earnings path, own-history forward-P/E buy zone, promise score, 3-5 step staged plan), built from existing live dives/ledgers; (2) allocation rebalancing stays the defence layer; (3) prospective judgement log on bench names falling >=20%. SIDE: foresight upper-bound hindsight test (running), index P/E-compression context, gold net-short flag.
- 12-Dec-2026: foresight upper bound DONE (759f573): held-minus-broke India +41.7 pts (t3.8), US +20.5 (t3.2); 45% of intact dips 'broke'. Bench calls must forecast the 4-quarter EPS path (held/flat/broke with probabilities). Next mainstream task: build the dip-ready bench (start from existing live dives + US quality names) and the judgement-log template.
- 12-Dec-2026 (Claude's plan, user asked 'what next'): A) prereg v3 predictable-earnings traits (India explore -> US confirm), running; B) build dip-ready bench v1 (~15 India from live dives/promise ledgers + ~10 US) with card: thesis/breakers, 4Q EPS path held/flat/broke probs, own-history P/E buy zone, staged plan; C) weekly bench monitor + judgement log (calls on >=20% falls, scored 6/12m).
- 12-Dec-2026 (user asked 'we thought we'd include US stocks too?'): YES, US is a standing second market. Already US: toolkit (sec_fetch, 20-Nov), US backtests (lazy_prices_us, solvency_us), US live dive KEX, US promise notes (AOS/LECO/SSD/WTS), quality-dip v1-v3 US, bench v1 = 3 US names. GAPS to fill (Claude's plan, after bench batch 1): (1) US base rates for the decision card (us_seasoned_5y missing, noted on KEX card); (2) US universe + hard-filter screen (stage 1-2) for bench candidates; (3) US news in news.py; (4) US promise-ledger process via SEC 8-K EX-99 + Motley Fool transcripts. Tax/LRS caveats in user_profile/MY_MEMORY (verify with CA).
- 12-Dec-2026: bench v1 BUILT (1e287e1): LAURUSLABS, POLYCAB, MARICO, TITAN, KPIL, WTS, MSFT, MA; tools/bench/monitor.py; judgement_log.md. Prices re-verified (POLYCAB 7428 -26%, MSFT 439.91 -21%, MA, LAURUSLABS). DUE NEXT: judgement-log calls for POLYCAB and MSFT (verify why they fell: news, results, guidance; write held/flat/broke + business-changed probability), then run monitor weekly (add to Pi timers when Pi is back - infra freeze: ask/skip until 20-Jan if it counts as infra). Watch list: PERSISTENT, KPITTECH, COFORGE, SONACOMS. Then US gaps.
- 12-Dec-2026 (USER): "getting confused… just remember these things. I will just park it for now and we'll come back." -> Quality dip / bench work PARKED as-is (cards, monitor, due calls POLYCAB/MSFT stay listed, not done). Don't push it unprompted; resume when the user says. User was confused why the ~1,500 stocks used in backtests didn't produce a list -> explained: they were a test sample, not a pick list. Lesson: summarise in plain words what each step is FOR before running chains of tests.
- 12-Dec-2026 (USER memory): Capital Growth video about TradingView 'Standard Deviation Channel' by leojez (~2000-day length?) used to judge fair value. NOT in our 34 stored transcripts (searched; likely a deleted/members-only video or another creator). Indicator = linear-regression line over N bars + 1/2 (3) std-dev bands. SIDE idea queued (after step 1): if user finds the video link, fetch transcript; optionally backtest 'price near -2 sigma of ~2000-day regression channel' on the India/US price caches (price-only, so expect weak; pre-register).
- 12-Dec-2026: user pasted the leojez Pine script (std-dev channel: least-squares line on last N closes, default 128, max 5000; +/-1 and +/-2 sd of residuals; devcalc2 duplicates devcalc; alerts on crosses; repaints - refit daily; linear price scale biases compounding stocks upward -> use log). Ran a 2000-day channel on the 8 bench names (11-Dec closes): linear z / log z: LAURUS +5.3/+1.3, POLYCAB -1.5/-2.4 (1,892 days), MARICO +3.1/+1.4, TITAN +1.0/-0.7, KPIL +0.1/-0.3, WTS +1.7/+0.4, MSFT -1.7/-1.7, MA +2.2/+0.9. Agrees with bench P/E zones on direction. Side test (pre-register) still queued after step 1.
- 12-Dec-2026 (USER decision): std-dev channel (2000 daily bars, bands +1/+2, -3/-4) = OPTIONAL metric on bench cards, NOT a deciding rule, until properly tested. tools/bench/sd_channel.py (no-repaint, linear+log). Quick 9-stock check (hindsight-biased): linear -3: 13 touches, 10/13 beat index, median +20.7 pts; log -4: 8 touches, 7/8, median +28.4. Meta: -3 in Jan-2023 holding (fits his story), but 2026 buys at z~0. Proper test (random survivorship-aware sample, prereg) queued as side test. Yahoo is the data source (Kite can't give US).
- 12-Dec-2026 (USER): std-dev channel stays tentative/optional, never a mandatory check. User: agy ('Aggie') available again from 13-Dec -> use agy for READING work (step 3 deep study: annual reports, concalls of the shortlist), confirm scope with user before queueing. Step 1 (India universe -> hard filters + quality gate -> clean shortlist) is mechanical computation, started now on the cloud (no agy needed).
