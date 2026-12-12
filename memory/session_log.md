# Session log

## 2026-11-19 — Session 1
**Asked:** How do people use AI and analysis to pick and trade stocks, A to Z; how
multibaggers (Radico, NVIDIA) were spotted; become "the next Buffett".
**Done:**
- Deep research (6 tracks) → `reports/AI stock picking playbook.md`.
- User pushed back: "if it were this easy everyone would be rich, we're missing something."
  Deep research (5 tracks) on what really separated the winners → `reports/What separated real market winners.md`.
- User: "do you want me to fail?" → Claude: no; edges must be built, survival matters.
- User: "you are my sleeper cell, why should I define everything" → Claude autonomously ran
  4 screening tracks → 13 finalists → `reports/Multibagger idea pipeline.html` (published artifact).
- User: "amateur move — what is our advantage? did I ask for stocks?" → Claude admitted it;
  proposed "Lynch at scale" combined edge; asked 4 profile questions.
- User: build cross-session memory for Claude and a readable one for them → created
  `CLAUDE.md`, `memory/*`, `MY_MEMORY.md`.
**Next:** get the user's answers (next_steps.md), then personalise the edge and build the tracker.
- (later, same session) User asked for memory that scales to millions of records → built `memdb`
  (JSONL store + SQLite FTS5 index), seeded 130 structured records + 406 research passages + 64 metrics.
  Stress test: 1M records written in 145 s; ticker lookup 3 ms; id get 27 ms; full-text 0.4–1 s worst case;
  1M records ≈ 630 MB JSONL (git fine to tens of thousands; move to external DB beyond that).
  Cold-start recall test by a fresh agent: 8/8 correct. Fixed: CLAUDE.md now documents memdb; OR-fallback
  search; memory/*.md indexed; FTS delete perf bug.
  User is sceptical about recall — be transparent: Claude doesn't remember, it retrieves.

## 2026-11-19 — Session 1 (continued): knowledge scout
**Asked:** "Repeat the scout process and get the knowledge; don't wait for approval."
**Done:** opened PR https://github.com/aditya-bad/fein/pull/1 (merge memory to main — user to merge).
Six research agents (hit usage limit once, resumed) produced seed libraries, all ingested to memdb:
India multibaggers (35), global multibaggers (33), blow-ups/frauds (42), sector playbooks (27),
investors + Indian market cycles (64), edge methods + data access (15) + `tools/nse_fetch.py`, `tools/bse_fetch.py`.
memdb now: 100 case studies, 68 insights, 33 strategies, 32 people, 19 sector themes, 656 passages.
**Verified pledges from NSE primary data** → downgraded TRANSRAILL, ROLEXRINGS, HONASA, BIRLACABLE to AVOID.
Lesson: company self-declarations (Transrail Apr-26 "no encumbrance") can be stale — always check exchange data.
**Next:** build promise tracker v1 on NSE transcripts; weekly change detectors; still need user profile answers.

## 2026-11-19/20 — Research round 2
**Asked:** "Are you done with research? What is stopping you?" → not done; limits: usage caps, blocked
sources (YouTube, paywalls, Screener login, India-only IPs), generic knowledge has diminishing returns.
**Launched:** promise-tracker pilots (UNIPARTS done: 68 promises, credibility +0.28; FY25 promoter era
33% hit vs FY26–27 new-CEO era 78%; execution promises −0.08 vs cycle promises +0.53; candour ~5%),
SKIPPER pilot, business-group governance histories, Berkshire/Marks primary sources + Indian base rates.
Hit usage limit again; resumed 20-Nov after reset. Tracker scripts saved in tools/promise_tracker/.
- Round 2 complete (20-Nov-2026): SKIPPER pilot (credibility ~41%, downgraded to WATCHLIST 66→55),
  business-group governance (43 groups + 6 insights), Berkshire/Marks primary sources (29) +
  Indian base rates (13; IIMA factors: momentum ~10.6%/yr, value ~6.5%, size not significant;
  ~42–58% of IPOs below issue; SPIVA 76–79% of active funds lag over 10 yrs).
  memdb: 100 case studies, 116 insights, 75 persons/groups, 136 promises, 784 passages.
**Next:** score 2–3 T&D/auto-component peers for credibility base rates; automate promise pipeline
(fetch → pdftotext → extract → score vs screener); weekly change detectors; still need user profile.
- 20-Nov-2026 (late): usage limit hit (resets ~08:30 UTC). Stopped mid-run, to resume via SendMessage:
  drill set 2 builder (D011–D020, v2 anonymisation), US insider-cluster backtest, literature sweep
  (OpenAlex budget exhausted → switching to Semantic Scholar), VMM "security-guard depth" deep-dive practice.
  Done this stretch: accounting forensics course (25), flags-judgment library (44) + graded pledge rule (L12),
  7 forward paper calls, drill set 1 (excluded, L11), US toolkit (21 + sec_fetch.py).
- 21-Nov-2026: usage limit hit again (resets ~07:20 UTC). Stopped mid-run (resume via SendMessage): India PEAD
  test (was writing analysis script), India insider test (fixing UA throttling), FIVE US deep-dive practice.
  Done this stretch: deep-dive protocol v1 (VMM) + v1.1 (Cummins, L16), US insider backtest (no edge, L14),
  literature sweep (36), drill set 2 (9/10 recognised → drills retired as skill test, L15), paper-call batch 1
  (35; 42 open total), verified NVIDIA CEO resignation event.
- 21-Nov-2026 (afternoon): user made branch default (PR #1 closed); roadmap.md (7 stages) + roadmap rule; List 3 Pi
  security checklist (SSH not needed by Claude); change detectors done (NSE PIT feed empty since 30-Apr-2026);
  paper-call batch 2 (77 open); India PEAD v1 positive OOS (L17); T&D peer credibility (KPIL 77 / Skipper 41 / KEC 20, L18).
  Usage limit hit (resets 17:30 UTC). To resume via SendMessage: PEAD v2 (live tracker), promise-tracker pipeline.
- 22-Nov-2026: stage 5–6 templates (worksheet + decision card, L21); Federal Bank end-to-end dry run (19 gaps,
  14 fixed incl. range-parsing bug; protocol v1.3; bank valuation mode; L22); stage-7 resolver + scoreboard
  (27 tests pass, nothing resolved yet — first due 31-Jan-2027). Still running: US solvency-flags test.

- 24-Nov-2026: deep-dive protocol v1.4 committed (holdco >20% mcap trigger = untested rule of thumb). Pi deployment bundle
  finished (install/healthcheck/uninstall/jobs; dry-run tested, not yet on a real Pi; no inbound ports, no auto-push,
  SB_AUTO_APPLY=0). Pre-registered general survival-cap test PASSED → card v1.3 size cap ≤1%/no additions for Indian
  pledge>25% or ICR<1.5x outside PEAD window (L39). Live deep dive #4 INDRAMEDCO (healthcare draw): size 0 (EV below hurdle);
  expired govt land lease undisclosed in AR; 10 calls ingested with resolver specs (L40). Next: split pledge-vs-ICR rule prereg,
  industry map for the universe, ar_run ZIP fix, card flag for licence/lease risk, live dive #5 (IT or bank/NBFC).
- 24-Nov-2026 (later): live dive #5 UTKARSHBNK (first live lender; card v1.4 size 0, EV 1.29x vs 1.76x hurdle; 11 calls with specs;
  GNPA fall driven by write-offs/ARC sales, CET1 book below price; Bihar MFI Act unmentioned in filings) → L41. Card v1.4 (manual
  core-asset threat trigger, anchoring-lowered-tails warning) and industry map / AR-zip fix in progress (agent still running).
- 24-Nov-2026 (end): industry map 100% (1,547), AR-zip handling (10 tests), card v1.4 (33 tests). Day's net: protocol v1.4, card v1.3→v1.4, Pi bundle, 2 live dives (21 calls), L39–L41.
- 25-Nov-2026: user deferred Pi. Split survival-cap test (pledge vs ICR) rejected — single-flag tails regime-dependent; both-flags group consistently worst (L39 addendum). Card unchanged.
- 25-Nov-2026: BSE fetch window fix; scoreboard bank XBRL path. Live dive #6 HARSHA (Capital Goods draw, no skips; card size 0, EV 1.58x vs 1.76x; 9 calls, 4 auto). L42. Watch: 6/6 live cards size 0.
- 25-Nov-2026: India lender base rates (P≥3x 11%, P≤0.5x 25%, blow-up 27%) → card v1.5; bank.py v1.2 (CET1 book, scenario dilution, J-curve). UTKARSHBNK addendum (calls unchanged).
- 25-Nov-2026: card no-machine audit → partial structural bias (L43); 6 fixes pre-registered, none applied.
- 25-Nov-2026: live dive #7 SHK (Chemicals draw, walk #1; card size 0, EV 1.59x; 9 calls, 5 auto) → L44. 7/7 live cards size 0 (see L43).
- 25-Nov-2026: tool fixes (core EPS, below-net-debt note, card fraction validation, nse_fetch --limit; 126 tests). Live dive #8 UTTAMSUGAR (FMCG-map draw; size 0, EV 0.89x anchored; 10 calls) → L45. Hit 5-hr limit once; resumed.
- 25-Nov-2026: scoring-season dry run: 191 open calls all specced; Jan–Jul 2027: 81 auto / 68 assisted / 4 human; 5 specs fixed; no data gaps; runbook research_notes/Scoreboard/scoring_season_runbook.md. Card-fix prereg amended (tails evaluated on historical panels; card tails final 2031).
- 25-Nov-2026: card-fix historical test (L48): σ too narrow; fix 3 passes, fix 4 fails on lender Brier; v1.6 patch ready. Promise-tracker forward test running (prereg committed).
- 25-Nov-2026: promise forward test cohort 1 — 12 cos (Capital Goods, Chemicals, Healthcare), 38 calls with P_cred vs P_base (L49: under-powered). Total open calls 229. News layer being built.
- 25-Nov-2026: news layer built + first live run (3,852 items, 116 company-named material headlines; flags unverified, listed in research_notes/News/first_run_2026-11-25.md). Pi job added (22:30 IST).
- 26-Nov-2026: news flags verified (22: 6 confirmed, 10 partly, 4 unconfirmed, 2 false/stale; NVIDIA CEO resignation+reinstatement confirmed by 8-Ks) → L50; UTTAMSUGAR price calendar started; addenda on UTTAMSUGAR/UTKARSHBNK dives (calls unchanged); sec_fetch doc fix.
- 26-Nov-2026: macro snapshot tool (16 fields, monthly Pi job); EY–G-sec gap test 2012–21: no OOS power (L51); asked user for pre-2012 Nifty P/E CSV (List 4).
- 26-Nov-2026: wealth-allocation test (L52): 70/20/10 yearly passes (−17pp worst fall, +0.8pp/yr), underweight-SIP passes, P/E tilt not adopted.
- 26-Nov-2026: live dive #9 VIYASH (healthcare draw after 2 PEAD skips; size 0, EV 1.07x; 9 calls; consensus 4 analysts agrees near-term) → L53. 9/9 cards size 0.
- 26-Nov-2026: deep-dive protocol v1.5 (24 mandatory lines from L39–L53) + sector_sensitivity.md (22 sectors).

- 26-Nov-2026: blow-up model test (stage 6): prereg `research_notes/Decision audits/blowup_model_test.md` §A saved 07:30:33 UTC, BEFORE results.json was computed (07:31:18 UTC, single run; both unchanged since WIP commit fcff33f). L2 logistic on flags beats base rate on Brier in India non-fin + US (CITL +0.7/+0.1pp) → ADOPTED; card floor max(anchored, model) beats v1.5 on all 3 panels. Unapplied patch `tools/decision/patches/v1.6b_blowup_model_floor.patch` (after v1.6, post-season). memdb analysis:blowup-model-test-2026-11-26.
- 26-Nov-2026: user paused work (usage at ~60% of 5-hr limit). Promise cohort 2 agent told to pause and write PAUSE_STATE.md; resume it via SendMessage (same agent) later. Nothing else running.

- 26-Nov-2026: user asked for a cloud↔Pi pipeline → comms/ mailbox + CLAUDE.md rule; first task posted to Pi. Pi still being configured by user.

- 28-Nov-2026: comms v2 (one file per message, .ack/.done, watch.sh under Monitor on the Pi, comms.py wait on cloud); CLAUDE.md updated; first task migrated (cloud-20261128-1257-1).

- 28-Nov-2026: gold quick note (5 calls) → full pre-registered gold study (L55), 3 v2 calls; tools/gold/. Antigravity running the same task blind on the Pi for comparison.
- 28-Nov-2026: Antigravity blind gold study compared with ours (L56); its 12m probabilities recorded as a scored forecast.

- 28-Nov-2026: user set up SSH deploy key (write) for the Pi; remote origin=git@github-fein:aditya-bad/fein.git; commits as fein-pi. No Pi push seen yet; task cloud-20261128-1257-1 still unacked (no Pi session started yet).


- 28-Nov-2026 16:36 IST (Pi session): first Pi session live. Watcher running under Monitor. Acked cloud-20261128-1634-2 (ping) + cloud-20261128-1257-1 (setup). Ping replied (pi-20261128-1636-1) and closed. **Pi push via deploy key confirmed working.** Setup task 1257-1 waits for the user to say go.
- 28-Nov-2026: comms pipeline VERIFIED both ways: ping cloud-20261128-1634-2 acked + answered by the Pi in ~2 min (aarch64, agy 1.5.19, node 26.13.1, push via deploy key works). Setup task cloud-20261128-1257-1 acked, waiting for user go-ahead.


- 28-Nov-2026 17:05 IST (Pi): user approved Pi install. Dry run clean, real install OK (10/10 systemd timers, linger on, push switches all 0). Healthcheck: 1 FAIL — NSE corporate-pledgedata returns empty (INDOTECH and unfiltered, both domains), so detect selftest crashes and the nightly pledge feed would be empty. Reported to cloud (pi-20261128-1705-2) with fix asks; re-test Monday. Open: SSH :22 and VNC :5900 listening (user choice). Steps 3-4 (Antigravity) wait on the user confirming telemetry off.

- 28-Nov-2026 ~17:40 IST (Pi): user confirmed agy telemetry off. Antigravity vs pipeline one-call test (SKIPPER Q2FY27 vs hand ledger): pipeline recall 6.5/7, 0 FP; agy 5.5/7, 1 FP, 2 dupes. Verdict: agy = cross-check only (n=1). Both miss confirmations inside analyst questions. research_notes/Promise tracker pilot/antigravity_test_2026-11-28/. Closed 1257-1 and 1655-3 (reply pi-20261128-1715-3).
- 28-Nov-2026: Pi install done (10/10 timers, linger). Healthcheck FAIL = empty NSE pledge feed (fixed selftest/collect handling; endpoint check handed to Pi for Monday; cloud gets 403 from NSE). Antigravity promise test on SKIPPER: recall 5.5/7 vs pipeline 6.5/7 → cross-check only. SSH/VNC listening on Pi = user decision.


- 28-Nov-2026 18:10 IST (Pi): user gave a standing approval for in-scope cloud tasks (CLAUDE.md, decisions_log). Nightly-job dry run via systemctl: all 8 ran; scoreboard was failing silently (gold/macro records use p/made; scenario sets) -> fixed sb_common + run_daily exit code + healthcheck latest-run (+4 tests). SEBI news fails: router DNS cannot resolve sebi.gov.in (user decides). Healthcheck OK, 3 warns. Reported pi-20261128-1807-5. Open: Monday pledge re-check (cloud-20261128-1730-4).
- 28-Nov-2026: Pi ran all 8 nightly jobs; it found+fixed a silent scoreboard failure (cloud gold/macro records used p/made). Cloud added price_level resolver + 8 gold specs; job outputs owned by the Pi; SEBI DNS + SSH/VNC left to user.


- 28-Nov-2026 ~18:55 IST (Pi): user approved nightly auto-push (FEIN_GIT_PUSH=1, 4 Pi-owned paths); first push 21382ee OK. SEBI fixed after user DNS change (25+25 rows). Gold duty check (agy + primary docs): Feb-2026 kept 6% (02/2026 sunset only), Jul-2024 15->6% verified; May-2026 15% not yet verified from notification text. agy without a page reader gives no URLs (L56 follow-up). research_notes/Antigravity/duty-2026-11/.
- 28-Nov-2026: two-way loop working: SEBI DNS fixed (verified by Pi); user approved nightly auto-push (FEIN_GIT_PUSH=1); agy duty task → our study right (L57); next agy job: promise extraction on 9 transcripts (INTELLECT/GREENLAM/SUPRAJIT) for scoring vs pipeline.

- 28-Nov-2026: lender blow-up signals test not adopted (L58). Cohort 2 promise batch resumed; agy running 9-transcript promise test; agy second-opinion (HARSHA/SHK) queued.
- 28-Nov-2026: user: Claude limit hit while agy at 0 → Antigravity-first rule in CLAUDE.md; cohort-2 agent stopped (all extraction done, cheap steps left).

- 28-Nov-2026: user: drive the Pi without waiting for them, keep usage low (session at ~40%). Scheduled self check-ins every ~90 min (first 17:11 UTC), stopping after 23:30 IST.


- 28-Nov-2026 22:10 IST (Pi): Antigravity-first rule in effect. agy model confirmed Neon High (user: keep). 9-concall promise extraction (130 items, 0 invented quotes) and HARSHA/SHK second opinions (grep-only allow, user decision) pushed to research_notes/Antigravity/. Watcher 300 s. Queued: lender data job (cloud-20261128-2040-12). Open: Monday pledge re-check.
- 28-Nov-2026: agy confirmed on Gemini 4 Neon High (user keeps it). agy vs pipeline promise overlap ~54–65% over 9 calls (crude match); hand-check GREENLAM Nov + INTELLECT Jul next. Lender AR job sent blind (15 lenders, FY2016 ARs).

- 28-Nov-2026: user said work slowed after the Pi. Built agy job queue (tools/agyq), seeded 10 jobs (6 blind second opinions, 4 promise ledgers); Pi installing timer. L59.

- 28-Nov-2026 23:30 IST: first real nightly run all OK (collect 83s, detect, pead-weekly nothing new, scoreboard fail=0 246 open, news pushed); agyq running (2 second opinions done); lender job re-running 3/15.

- 28-Nov-2026: 3-lane plan sent to Pi (A Gemini queue +58 promise ledgers; B Claude-via-agy verification lane; C GPT-OSS news triage) + Gemini-quota fallback.


- 29-Nov-2026 00:00-03:05 IST (Pi): agy queue fallback lane live (user rules: E reserved for Gemini, H for Opus, one Opus 5-h block ever; CLAUDE.md section). Gemini ran out ~00:10; Opus fallback started 00:23 and used the whole Claude 5-h pool + 50% of its weekly pool in ~4 min on one job (UTTAMSUGAR v2, ~1 MB AR) -> reserved for Opus after 05:24, fallback spent. Fixes: dateless agy work folders (path mix-up), quota.py, limit hits stay pending. Lender FY2016 job done (15/15, 137/150 values, research_notes/Antigravity/lenders-2026-11/). Gemini reset 02:49, queue resumed (64 pending). Morning: report Opus vs Gemini jobs to the user.
- 29-Nov-2026: user: balance agy + Claude; why not 24/7? → shared backlog (comms/backlog.md), cloud mailbox watcher via Monitor; doing backlog #8 (compare 6 second opinions) with 1 subagent. Pi: lane A only (Gemini), Opus fallback disabled by user (burned 50% weekly in 4 min). Lender FY2016 extraction done (137/150 fields).

- 29-Nov-2026: second-opinion review: agy adds ~35 points across 6 dives (L61); agy P(3x) recorded as parallel forecasts; 6 citation-check jobs queued; 5 possible errors in our dives sent to Pi to check.

- 29-Nov-2026: Pi verified all 5 agy-flagged errors in our dives (L62); corrections appended. UTTAMSUGAR AR pp3-13 are images (OCR needs tesseract = user decision). MODEL.txt now in every queue folder.

- 29-Nov-2026: OCR live on the Pi (tesseract 5.3.0; pages <20 words OCR'd, [OCR] tag); UTTAMSUGAR v4 second opinion queued.

- 29-Nov-2026: promise cohort 2 complete: 6 cos all pass Check B (26-38 past promises each), 28 forward calls (pft2); pooled verdict ~Jun-2027.

- 29-Nov-2026: gold crowding checklist failed (L63); MY_MEMORY corrected; CFTC net-short signal set for forward scoring. INDIACEM drawn for live dive #10 (agy reads first).

- 29-Nov-2026: first citation check (AUTOAXLES second opinion): 112 page-cited claims, 96 yes / 16 partly / 0 no (Gemini self-check; partly = right fact, wrong page or extra sub-claim). INDIACEM promise ledger done; INDIACEM second opinion next in queue.

- 29-Nov-2026: live dive #10 INDIACEM done (agy read first; card size 0, EV 0.65x; 9 calls) → L64. 10/10 live cards size 0.

- 29-Nov-2026: agy citation checks complete for 6 second opinions: 606 claims, 82% exact, 17% partly, 0.8% wrong.

- 29-Nov-2026: lender pilot check: 0/40 wrong; printed fields reliable → prereg lender AR-signals test + full blind extraction (107) sent to Pi.

- 02-Dec-2026: Pi back after 29-Nov shutdown; backfilled daily checks 29-Nov..02-Dec; cloud analysis written (HAPPYFORGE promoter sale, UP SAP hike signal, stale Utkarsh headline). SEBI fetch failing again.

- 02-Dec-2026: user: test Hydrogen (xhigh) vs Neon for cheaper throughput; task sent (T1 9 promise transcripts, T2 5 lender ARs) with pool % per job. Comparison kept in scratchpad until decided.

- 03-Dec-2026 00:55 IST: user paused the agy queue (fein-agyq) during the Hydrogen test; per-job quota logging added. Hydrogen test running (one-off runner, runs.tsv).

- 03-Dec-2026: Hydrogen test → not better than Neon (L65); Neon stays. Trust map recorded.

- 03-Dec-2026: user offered to remove Pi/agy (drift). Decision: keep them, freeze infra, refocus (L66, decision:keep-pi-agy-freeze-infra-2026-12-03).

- 03-Dec-2026: promise ground truth (L67): Neon recall 87% / 0 invented, our pipeline 47% (speaker bug). Pending agy promise prompts → v2. Cohort-2 INTELLECT flagged.

- 03-Dec-2026: promise ground truth (L67): Neon recall 87% / 0 invented, our pipeline 47% (speaker bug). Pending agy promise prompts → v2. Cohort-2 INTELLECT flagged.

- 03-Dec-2026: promise pipeline speaker-role fix (turns.py; 20 tests); INTELLECT roster now parsed on 14/14 calls (279 turns re-labelled, CMD now management). Downstream INTELLECT/RATEGAIN/SFL extraction not re-run (stays flagged).

- 03-Dec-2026: live dive #11 CHENNPETRO done (agy-first; size 0, EV 0.97x; 8 calls) → L68. Next: worksheet per-year path (backlog #15), lender test when data done.


- 03-Dec-2026: worksheet v1.4 (backlog #15 done): optional eps_path / excess_cash_path / capex_step per case + basis-mismatch warning (L68); 19 old inputs regression-tested vs v1.3.1 fixtures (numbers identical; warning now shows on AUTOAXLES, HARSHA, INDIACEM, SHK); illustrative example examples/CHENNPETRO_v14_path.json.
- 04-Dec-2026: live dive #12 step 1 (backlog #17): seeded draw (20261209) -> Forest Materials -> **JKPAPER** (close Rs 354.20 02-Dec, mcap ~Rs 6,422 cr; skips ANDHRAPAP, SESHAPAPER = no earnings-call transcripts; NSE 403 to cloud -> NSE checks on Pi); agy jobs second-opinion-jkpaper-2026-12 + promises-jkpaper-2026-12 queued (priority 40); plan in research_notes/Deep dives/JKPAPER_plan.md.
- 04-Dec-2026: lender AR-signals test (backlog #16, prereg 29-Nov) run: 105/107 agy extractions, L2 LOCO Brier loses to 27.1% in both cohorts (0.242 vs 0.232; 0.193 vs 0.165), AUC 0.59 → NOT ADOPTED; only low Tier-1/CRAR stable (45% vs 20%) → L69; card unchanged.
- 04-Dec-2026: live dive #12 JKPAPER done in the cloud (Pi down → agy did not read first; L61 order broken; agy jobs stay queued, to be scored as non-blind). BSE + company site only (NSE 403, no workaround). Card v1.5 size 0, EV 1.10x vs 1.76x (12/12 size 0); P(3x) 2% vs 21.3%; worksheet v1.4 eps_path + capex_step; normalised P/E 11.8x vs trailing 18.7x; Mar-2026 scheme: 7% new shares to promoter CCPS holders (Rs 63 cr → Rs 425–560 cr) → L70; 5 live + 3 card calls (memdb seed 2026-12-04_live_deepdive_12.json, specs added); credibility pending JKPAPER_promises/ (second agent, coordinator change of plan); paper row in sector_sensitivity.md. Next: score agy outputs when the Pi is back; consensus retry on Pi.
- 04-Dec-2026: JKPAPER promise ledger (dd12 plan step 5, stage 4) built by hand in the cloud (Pi/agy down): 11 call docs 2018–2024 (Aug-2017 not obtainable) + ARs FY23–26 + BSE Reg-30 → 76 rows (62 unique): 30 delivered / 14 partly / 25 missed / 4 unverifiable / 3 not due; delivery 43% (unique 51%), on-time 46%, project dates 2/17; no calls since 21-May-2024 (0 BSE intimations) → credibility **2/5**. `research_notes/Deep dives/JKPAPER_promises/`, memdb analysis:jkpaper-promise-ledger-2017-2024.
- 04-Dec-2026: promise-credibility split-half test (backlog #18, prereg 6a747e1 committed before outcomes): 9 cos / 402 resolved promises; early vs later delivery Spearman −0.27 [−0.93, +0.56], tercile −0.18 [−0.56, +0.20] → NOT ADOPTED; returns line not runnable (n=2); hand-check 7/10 agree, 3 debatable → L71. Next: agy resolution of the 18 agy ledgers on a common FY25–26 window, then rerun with a prereg addendum.
- 05-Dec-2026: live dive #13 SYMPHONY (Consumer Durables, seed 20261216; walk #2 after WEL skipped on transcripts) done in the cloud (Pi down → agy not first, L61 broken, no agy job). NSE reached only via the repo's unchanged nse_fetch/fein_common (no workaround). Card v1.5 size 0, EV 1.53x anchored vs 1.76x (13/13 size 0); worksheet v1.4 normalised start (EPS 23.5, avg net cash 320, L45), exit-gap warning (EV 0.75x at DCF exits); P(3x) 9% recorded before calls vs 21.3%. Promise ledger 29 rows: 7/19 strict, Australia 0/5 (descriptive only, L71). Key finding: s.186 limit passed over 34.5% net-of-promoter dissent, then ~Rs 217 cr sent to Australia → L72. 6 dated calls + 3 card calls (specs.json); memdb seed 2026-12-05_live_deepdive_13.json; sector_sensitivity Consumer Durables [E: SYMPHONY]; watchlist row.
- 05-Dec-2026: card strictness test (backlog #20, stage 6; prereg b77ea7f committed before outcomes): card v1.5 as coded on mechanical per-firm worksheets, L48 India non-fin panel (205 rows/129 cos). Yes-rate 10.7% [6.3,15.2], sensitivity to later ≥3x 8.7%, ≥3x yes 17% vs no 22% (lift 0.79 [0,1.62]), AUC 0.49 → rule 4 "selective, not shown to discriminate", no patch. Only the EV gate binds; 13 live zeros all EV-gate, base IRR < CoE, 9–70% price fall to open (SHK/HARSHA nearest). Deviation: worksheet crashes on scenario mult5 ≤ 0 (67 rows; counted as no) → robustness fix queued. L73; memdb analysis:card-strictness-test-2026-12-05.
- 05-Dec-2026: worksheet v1.4.1 (<=0 5-yr multiple = 0x point mass; eps_cagr5 guard; L73). Card-side crash for such inputs queued for the post-season patch set (card frozen).
- 05-Dec-2026: minority-dissent pilot (backlog #21 step 2, stage 2/3; extraction only, no outcomes): built tools/governance/votes.py (BSE VotingResults API → per-meeting XBRL, PDF fallback via AttachHis/AttachLive/CorpAttachment + pdftotext, scans marked) + pilot.py + tests. 20 seeded cos (13 with FY17–21 meetings): 70/72 meetings (97%) from XBRL, 390 resolutions all pass checks; 81% of vote PDFs are scans; hand check 191/192 numbers equal, 0 wrong; SYMPHONY AGM-25 s.186 34.54% np-against ✓ (L72). Flag ≥25%: 11 res/4 cos (6/4 with 5% turnout floor). Proposed prereg changes D1–D6 (point-in-time frame, turnout floor, narrower pay/preferential, asset-sale split, meeting = event, promoter<10% guard). Next: coordinator freezes prereg; full run on Pi (~8 h, no LLM).
- 06-Dec-2026: minority-dissent test (backlog #21, stage 2/3; frozen 4fd8884, analysis ee86a7f before outcomes): 127/129 panel cos, 760 meetings FY18–21 (690 XBRL, 10 PDF, 60 unknown), 35 qualifying resolutions / 25 meetings. Primary FY2018 (9 flagged v 66): r5 +0.89x [−0.85,+3.39], o_fail −6.6pp [−17.4,+9.8]; event study −0.8pp/yr [−20.4,+14.5] → NOT ADOPTED (L74). No card patch. research_notes/Backtests/minority_dissent_test.md.

## 2026-12-06 (Sun, cloud; Pi still down)
- Minority-dissent full test (#21) finished by the resumed agent after the 5-h limit reset: **NOT ADOPTED** (L74; primary r5 +0.89x [−0.85,+3.39], event study −0.8 pp/yr [−20.4,+14.5]). Verified: analyse.py unchanged since pre-outcome commit ee86a7f; results.json verdict "not adopted"; commit eddd614.
- Sunday cloud run (scheduled task): solvency screen 1547 (needed a cache-resume after the 2-h shell limit), scoreboard (308 open calls), news; published to research_notes/Live; daily_analysis_2026-12-06.md.
- SEPC corrected: in universe, not graded red (S2b+S3) → miss logged. ORIENTPPR CARE letter read (A→A−, operating losses FY26/H1 FY27).
- Next: live dive #14 + this week's pre-registered test; when Pi returns, agy queue (incl. OCR of 14 unchecked dissent scans).
- 06-Dec-2026: live dive #14 **PGIL** (Pearl Global; Textiles, seed 20261223, walk #1, 0 skips; frame bhavcopy 04-Dec) done in the cloud (Pi down → agy not first, L61 broken, no agy job; NSE only via unchanged nse_fetch). Card v1.5 size 0, EV 1.14x anchored (raw 1.02x) vs 1.76x (14/14 size 0); P(3x) 3% vs 21.3%; base IRR 8.5%; 38.5x TTM vs own FY-end median 13.8x (re-rated 677→1,509 in 2026). Findings: H1 FY27 CFO 4.87 (factoring 'deferred', receivables 407→795); ~all revenue audited by component auditors (Deloitte HK, KPMG-member BD); Guatemala breakeven 0/3; credibility 0.50 strict (descriptive, L71); contested approvals (family pay/board, 27-34% net dissent) all used (L74 reading note). 6 dated + 3 card calls in specs.json; memdb seed 2026-12-06_live_deepdive_14.json; insight:read-component-auditor-names. No L75.
- 06-Dec (later, cloud): card v1.6/v1.6b/v1.6c readiness → READY (prereg 0af967b, results 040b35e; v1.6c fixes ≤0-multiple crash + silent negative-multiple error). Live dive #14 PGIL (agent; fbed356): size 0, EV 1.14x vs 1.76x (v1.6c: 1.22x), 9 calls. Verified tests 135 pass. MY_MEMORY 5i added; memdb resynced. Next week: dive #15 + a pre-registered EDGE test (this week's was readiness); Pi → agy queue.
- 07-Dec-2026 (cloud, Pi back; listener run continuously per user): MF-selling test #22 — SHP parser handles both NSE XBRL schemas; step-0 pilot PASS (608/618 = 98.4% parse; 10/10 hand-check by Pi via BSE's own SHP XBRL, 8 independent + 2 NSE-only) → prereg FROZEN (`research_notes/Backtests/mf_selling_prereg.md`, window Mar-2018+, split-adjusted prices defined); bulk SHP fetch running on the Pi (~20–24 h, output in ~/fein-data). agy outputs scored: Endurance promise recall 19/20, JKPAPER promises 34/35 (non-blind), JKPAPER second opinion (P3x agy 11% vs ours 2%; 2 new soft flags VERIFIED by Pi: Rs 85 cr provision write-back in operating revenue, Rs 157 cr disputed IT dues outside contingent liabilities), minority-dissent scan check 83/84 cells match (verdict unchanged). Daily analysis 07-Dec written (Pi ran the scheduled jobs). Lesson: never write a running job's output inside the repo (a git merge replaced shp_pilot.csv under the writer).
- 07-Dec-2026 (cloud, later): live dive #15 **BBOX** (Black Box; Information Technology, seed 20261230, walk #1, 0 skips; frame bhavcopy 07-Dec, close 1,046.65) done with agy reading first (L61 kept: blind second opinion v2 opened only after write-up c849988 and card/calls 2c4f894). Card v1.5 size 0, EV 1.09x anchored (raw 0.99x) vs 1.76x (15/15 size 0); P(3x) ours 5% (pre-written) vs agy 6% vs base 21.3%; base IRR 7.8%; 76.5x TTM / 63x normalised (at ~10% NOL tax) vs own median 35x. Findings: revenue guidance 0/4, credibility 0.43 strict (descriptive); recurring exceptional severance; CFO/PAT 0.35x FY22-26 despite undisclosed US/UK securitisation; agy added 17 verified items (Bank of America 18% of revenue, services -5% under resale +26%, 0-tax profit in Norstan US and Singapore, credit terms 45-90 -> 45-150 with ECL down, supplier finance 96 cr at up to 411 days, whole FCTR in the cash reconciliation, Ethics committee dissolved, authorised capital 47.5 cr shares). agy promise ledger recall 16/16 in-window. 6 dated + 3 card calls (specs.json; memdb seed 2026-12-07_live_deepdive_15.json); insight:nol-tax-and-undisclosed-securitisation. Consensus blocked (Yahoo), news.py not run. No new lesson.

## 2026-12-10 (Thu, cloud; Pi off since 09-Dec ~09:50 IST at the user's request)
- Asked: "pending?" → listed. Then "do analysis of 1 or 2 stocks; once the Pi is up, talk to the Pi". Did ONE (L66 pace): live dive #16 **SHOPERSTOP**, fully from the cloud
  (nse_fetch, curl of nsearchives PDFs, screener, Yahoo; Google News 503 and consensus ERROR recorded, not worked around). No agy (stopped by the user).
- Result: card v1.5 size 0 (EV 1.47x anchored vs 1.76x); pre-Ind AS EBITDA 3.2% vs Ind AS 14.8%; normalised P/E 94x; ICR survival cap fires; CRISIL A+ reaffirmed;
  "Change in Auditors" = internal auditor; EoM = Rs 20 cr legacy service tax. Promise ledger 3/9 (balance-sheet 3/3, growth/margin 0/6).
- Files: SHOPERSTOP_live.md, SHOPERSTOP_promises/ledger.md, tools/valuation/live/SHOPERSTOP*.json/md, tools/decision/live/SHOPERSTOP_card.*; watchlist row added.
  memdb: analysis:shoperstop-live-deepdive-2026-12, insight:pre-indas-bridge-lessee-retailers, 3 card paper calls.
- Next: when the Pi is back — pull, handle messages, daily analysis for 09/10-Dec, rerun news.py for SHOPERSTOP. Week of 14-Dec: pre-registered test only.

### 2026-12-10 (evening addendum)
- Pi came up ~19:30 IST. Per the user (ONE-OFF, not a standing rule): Pi ran nightly jobs + 09-Dec backfill (complete; NSE PIT feed stale at source since 30-Apr) + exactly 3 agy jobs (JASH 352, KAYNES 288, KIRLOSBROS 75 records); agy timer stays disabled; Gemini weekly ~8% left. Pi rebooted itself ~23:11 IST, cause unknown (no persistent journal).
- User asked the cloud for 3 more queue jobs: NEOGEN (185 rec; 14K/11P/19M), SHILPAMED (242; 27K/20M/5P), MPHASIS (65; 14K/4M/1P), each 10/10 quote spot check. Cloud total today: 6 queue jobs.
- Finding: metric-specific track record can disagree with the sector-adjusted company credibility used for our calls (MPHASIS DSO missed every quarter vs our P=0.75 for Q3 DSO<100; NEOGEN battery). Calls NOT changed (pre-registered). memdb insight:metric-specific-track-record-vs-sector-credibility; post-season test idea.
- Daily analysis 09/10-Dec written (+ addendum); SHOPERSTOP card-call specs added to scoreboard specs.json.
- Next: week of 14-Dec = pre-registered test only (dive quota used). Ask the user next session about agy/cloud split; default is agy stopped.

### 2026-12-11 (cloud, morning addendum)
- Queue (cloud lane, one job at a time, per user "do one more" each time): POLYCAB 130 rec (10K/3M/2P), PERSISTENT 92 (18K/4M/3P; 03-Jul-2026 file = Nagarro special call, Q4FY26+Q1FY27 calls missing; "no QIP" reversed to USD 450m equity raise in 4 months), ORCHPHARMA 134 (10K/17M/5P; weakest record so far; denied US-deal timeline after giving one in 4 calls; merged with Dhanuka from Jul-2026), NTPC 186 (16K/12P/19M; finance kept, physical milestones slip; 02-Aug-2026 file = 22nd analyst meet). All 10/10 quote spot checks.
- User shut down the Pi ~10:30 IST. Cloud keeps re-arming the listener. Queue PAUSED after each job until the user says "one more".
- Remaining: navinfluor, marico, lupin, lauruslabs, krsnaa, kpittech (+ sonacoms reserved for Gemini, syngene blocked; Pi asks whether to try BSE for syngene - user's call).
- 11-Dec later (user "one more" each time): NAVINFLUOR 171 (22K/3P/13M; AHF+Chemours plant slips, Nectar par walk-back), MARICO 150 (17K/4M/5P; margin promise cut while EBITDA guide raised; FY26 EBITDA ~+9% vs "double-digit profit" claim, single-source), LUPIN 224 (23K/9M/5P; financials beaten, launch dates slip), LAURUSLABS 126 (21K/2P/4M; best record), KRSNAA 125 (10K/39M/5P; worst record; CFO left, receivables 139d), KPITTECH 105 (20K/11M/15P; FY27 margin guide 20.5-21.2% vs Q1/Q2 17.2/17.8%). Queue now complete for the cloud lane: only sonacoms (reserved for Gemini, after 14-Dec reset) and syngene (blocked) remain.

## 2026-12-12 (later) — Capital Growth transcripts stored + style analysis
- Asked: store the user's ZIP of 34 Capital Growth transcripts, then analyse how he analyses/picks stocks ("we will take the good things from him… then others"); is the rotation guy's transcript there?
- Done: stored all 34 (commit 198342d), validated 034 vs the user's paste (99.2%), two sequential subagent extractions (001-017, 018-034) -> _analysis/extract_*.jsonl (quotes script-verified); spot-checked return claims and dates myself; corrected one subagent overclaim (Intel "false" -> "unverifiable"). Wrote analysis.md; 5 memdb records.
- Findings: PEG ~1 (max 1.5) + own-history forward P/E + buy zones; 2025 EPS model vs 15% hurdle; 5-factor 1-7% sizing, cash 4-20%, defensives as reserve, ~1-point steps, 5 sell reasons. Good = process discipline + public falsifiability. Caveats: +72-94% claim unaudited, beta ~2, concentrated in 2025-rebound trades, breaks own rules, inconsistent cost bases; PEG gate doesn't transfer to Indian quality names.
- Rotation: only GetMoneyRich (25-Nov) is stored.
- Next: user decides on proposals (a)-(d) in next_steps; next creator to study.
- 12-Dec-2026 (cont.): user chose (d) and noted that not all trades were shown (agreed: true return can't be rebuilt). Built tools/youtube/check_trades.py + _analysis/trade_ledger.json (90 stated prices). Results: 89/90 real; S&P figures honest; AMD +387% is from the lowest lot (+357% on avg), AMD +44% after his final exit; 25 public calls scored (buy picks 8/13 beat S&P, median +24 pts; HIMS/SOFI/ASTS big losers); channel gaps Feb-23..Jan-25 and Sep-25..Oct-26. memdb analysis:capitalgrowth-trade-check-2026-12.

### 2026-12-12 (night) — Quality dip India backtest v1 results
- Fetch finished (600 usable). Fixed one crash in s4 (non-positive share count in a filing -> treated as missing; listed as a deviation). Ran s4 at 30/25/40%, s5 at each; re-computed the headline numbers from the CSV with a separate script (match).
- Result: Weak by the rule letter at 30% (test H1 +5.3 pts t0.70; H2 +4.2 t0.74; 111 IC events), but train opposite sign, H1 negative at 25%/40%, median IC event -11 pts (test)/-19 (train), only 38%/27% beat Nifty 500, and dips trail the size-matched control (-9/-19 pts, train t-3.7). H3 train win = March 2020. Intact label persists (64% vs 14%) but price doesn't reward it within 12 m.
- Files: research_notes/Quality dip finder/results_india_v1.md, events_india_v1.csv, _runs/s5_*_india.txt; s4_events.py fix. memdb analysis:quality-dip-india-v1.
- Next: US v1 (same prereg), then a v2 prereg on entry timing.
- 12-Dec-2026 late: US v1 finished (subagent; ec4c4c9). Re-verified IC/Falling cohort means, medians, hit rates from the CSV (match). Verdict Weak; US dips ~ market with extra drawdown; India has a momentum penalty vs size peers, US doesn't. Memory + memdb updated. Next: propose prereg v2 (entry timing) to the user.
- 12-Dec-2026 (night): user set the autonomy rule (don't ask for worthwhile research steps; unsure -> side idea; hard-rule items still ask) -> CLAUDE.md, user_profile, MY_MEMORY. Prereg v2 entry timing frozen (183789f); subagent Stage A (f677cd5): no rule qualified, v2 ends, Stage B not run; I re-verified cell means. Next: prospective judgement test on weekly intact-dip list.
- 12-Dec-2026 (late): user pointed out his rule is 'dip without meaningful business change', long-term, needs foresight (AI etc.), and asked to connect the dots with gold/rates/REIT/bonds. Read 022 + 027 in full, recent macro extracts, FEIN gold/allocation/EY-gap/GetMoneyRich notes. Wrote research_notes/Quality dip finder/connect_the_dots.md; memdb insight:dip-without-business-change-connect-dots. Hindsight check: next-quarter-intact dips no better (India -6 vs -5, US +3 vs +6).
- 12-Dec-2026: user: 'HIMS and SOFI are old'. Checked: his trades were wins (HIMS ~$14 -> trims $44-69, cut as growth slowed; SoFi ~$11-15 -> trims $20-32). Only the Aug-2025 video 'owns/buy' mentions lost (HIMS -68%, SoFi -44%). Corrected connect_the_dots.md; 'misses' wording was unfair to his trading record (but fair for followers buying on that video).
- 12-Dec-2026: prereg v3 done (subagent; verified US terciles 29/97 vs 45/97). Only P/E-vs-own-median predicts earnings holding; no return gap. Bench cards: 'suddenly cheap vs history' = warning needing a written reason. Next: B) bench v1.
- 12-Dec-2026: user: tell me when the bench is ready; asked about including US stocks. Answer: US already in this strategy; recorded US gaps (base rates, universe/filters, news, promise process) as next after bench batch 1.
- 12-Dec-2026: bench v1 done by subagent (1e287e1); I re-checked 4 prices/drawdowns vs Yahoo (match). Calls due: POLYCAB, MSFT.
- 12-Dec-2026: user parked the quality-dip/bench line; asked what the ~1,500 stocks were for. Recorded park + communication preference.
- 12-Dec-2026: user recalled deleted CG video (leojez std-dev channel, 2000d, -3/-4 buy zones). Built tools/bench/sd_channel.py; quick check on 8 bench + META -> research_notes/Bench/sd_channel_check_2026-12-12.md. Optional metric only (user). Next: step 1 (India universe filters) on user's go.
- 12-Dec-2026: user rule: save memory at every step incl. during running tasks. Added to CLAUDE.md + user_profile; told the step-1 job to commit code, a progress/resume file and fetched NSE data in batches. Step 1 running (cloud).
- 12-Dec-2026 23:21 IST: user at 80% of 5-h limit (resets 00:20 IST). Decision: let step 1 continue (fetches are plain background processes that survive a Claude limit; checkpoints commit as they go). Scheduled a one-time self-wakeup at 00:30 IST 13-Dec (trig_016NmfcDiZhjaxMGLs22iVru) to resume/verify step 1 without the user having to message.
- 12-Dec-2026 ~23:50 IST: India step 1 finished by subagent (477/1,547; commits 19c6322..9c545b1). Verified counts. Wakeup repurposed to start the US universe after the 00:20 reset.
- 13-Dec-2026 00:30 IST: scheduled wakeup fired after limit reset; started US step (universe -> same checks) as one background job with save-as-you-go (progress file research_notes/Universe/us_step1_progress.md).
- 13-Dec-2026: US step finished by subagent (394/2,439 >= $1bn; 213 no flags). Verified counts. Memory + memdb updated. Next: step 3 deep study (needs agy confirmation from user).
