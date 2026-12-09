# Pi resume log (read this first after a restart, power cut or new session)

Keep this file current; push it after every state change. Newest entry on top of "Log".

## Standing setup (29-Nov-2026)
- Repo: ~/Desktop/money/fein, branch claude/focused-brahmagupta-g3hraq. Pi pushes with the deploy key.
- Timers (systemd --user, `systemctl --user list-timers 'fein-*'`): nightly FEIN jobs + **fein-agyq** (Gemini queue, every 15 min).
  **08-Dec-2026: fein-agyq.timer STOPPED + disabled per the user (agy no longer used on the Pi). Do not re-enable without the user.**
  **fein-agyq-fb is DISABLED** (Opus fallback skipped by the user). Do not re-enable without the user.
- agy queue: `comms/agy_queue/*.json` (pending), `*.done.json` (finished: lane, model, status). Results:
  `research_notes/Antigravity/queue/<id>/`. Runner: `tools/agyq/run_queue.py` (skips jobs while Gemini is exhausted; a
  limit hit leaves the job pending). Quota: `python3 tools/agyq/quota.py`.
- Mailbox (USER: session only, NO systemd): a session Monitor runs `tools/comms/watch.sh pi 120` under Monitor; on NEW: pull, ack, do, reply, done, sync (comms/README.md).
- After a restart: (1) `git pull`; (2) `systemctl --user list-timers 'fein-*'` (re-run `deploy/pi/install.sh --no-sudo` if
  timers are missing; that re-creates fein-agyq-fb too, so disable it again: `systemctl --user disable --now fein-agyq-fb.timer`);
  (3) `python3 tools/comms/comms.py inbox --me pi`; (4) `python3 tools/agyq/run_queue.py --list`; (5) read the Log below.

~~**USER RULE (03-Dec): never stop/pause fein-agyq.timer**~~ (superseded 08-Dec: user stopped agy). **Still: never stop/pause the mailbox listener.**

## Open items
- **Lender FULL run (cloud-20261129-1358-5, blind):** 107 lender-years from comms/agy_queue/lender_ar_full_list.txt. `python3 tools/agyq/lenders_full.py` fetches BSE ARs (+OCR) and queues one job each (lenders-full-<code>-fy20xx, priority 45); re-run it after a restart (resumable). `--status` for progress; when all are done run `--combine` -> research_notes/Antigravity/lenders-full-2026-11/ (CSV + raw + _coverage.txt), add a README, push, reply to cloud. Runs over the next days (weekly Gemini limit ~18%, resets Thu 03-Dec 19:03).
- Monday 30-Nov after 18:00 IST: NSE pledge-feed re-check (cloud-20261128-1730-4): pull, healthcheck, corporate-pledgedata
  with/without symbol; report.
- Morning report delivered 29-Nov 05:5x: Gemini 15 done / 3 failed (path bugs, fixed); Opus 0 done / 1 failed.
- UTTAMSUGAR second opinion re-queued as -v3 (Gemini).

## Log
- 2026-12-09 07:0x IST: SHP #22 bulk run DONE + retry; shp_run.csv committed (e664507), reported pi-20261209-0704-3. 1,544/1,547 names (FLEXITUFF no date; LAL, MAHSCOOTER empty NSE list). Nothing running in the background now except the session listener.
- 2026-12-08 21:3x IST: SHP #22 plan (cloud-20261208-2132-7): when the main pass ends, re-run `shp.py run` ONCE to retry FLEXITUFF/PFC (FLEXITUFF may still fail: no date -> leave it out, report it). Then copy ~/fein-data/shp_run.csv to research_notes/Backtests/mf_selling_outputs/, commit, and reply with names/quarters/ok/ERR counts.
- 2026-12-08 10:0x IST: **USER: do not use agy any more.** fein-agyq.timer STOPPED + DISABLED by the user's instruction (supersedes the 03-Dec 'never stop the queue' rule for agy). Pending jobs left in comms/agy_queue. Do not re-enable without the user. Mailbox listener stays on (session Monitor); SHP bulk run continues.
- 2026-12-08 00:2x IST: git stash@{0} (autostash) holds the Pi's 07-Dec scoreboard/alerts outputs (calendar.ics conflicted with the cloud's copy; took the cloud's). TODO after tonight's 22:00 scoreboard run has rewritten + pushed: run `git stash list`, tell the cloud what is there; do NOT apply it (cloud-20261208-0016-2). RULE: no git stash; commit the Pi's own outputs before pulling.
- 2026-12-07 22:0x IST: cloud-20261207-2157-4: bulk SHP fetch (backlog #22) STARTED: `FEIN_DATA=~/fein-data nohup nice -n 10 python3 research_notes/Backtests/mf_selling_outputs/shp.py run > ~/fein-data/shp_run.log 2>&1 &` (~20-24 h, resumable - IF THE PI RESTARTS, re-run the same command). Output ~/fein-data/shp_run.csv; when done copy to research_notes/Backtests/mf_selling_outputs/shp_run.csv, commit, reply (names, quarters, ok, ERR lines). On NSE 401/403: stop + report. Also done today: pi-20261207-2156-2 (JKPAPER 3/3 match + CARO-vs-Note36 flag; MF hand-check 10/10).
- 2026-12-07 21:1x IST: Pi back after ~3 days down. cloud-20261207-2052-1 acked. Timers OK (fein-agyq ON, running a job; fein-agyq-fb DISABLED). Healthcheck: 4 FAIL = stale (solvency/agyq last-run age from downtime) + git-sync boot race (ref lock vs watch.sh fetch; transient). Boot catch-up of fein-solvency STOPPED by me (cloud ran it 06-Dec, 66 red; don't redo). Gemini 5-h 94% / weekly 99% (resets Mon 14-Dec 20:49). Backfill: collect default window is only 1 day -> ran `collect.py --from 2026-12-05 --to 2026-12-06` + `detect.py --from 2026-12-04` (20 new alerts). Queue: JKPAPER second-opinion (65) + promises (64) marked NON-blind; NEW minority-dissent-scancheck-2026-12 (63, inputs pre-placed by research_notes/Backtests/minority_dissent_outputs/agy_check_prep.py, blind, 13 resolutions); NEW second-opinion-pgil-2026-12 (62, blind). ORIENTPPR: BSE filing 03-Dec has only the one-line reason, no rationale link -> skipped (cloud already read it). Listener: session Monitor only (user re-confirmed 07-Dec: never systemd).
- 2026-12-03 02:5x IST: per user, mailbox listener is SESSION ONLY: fein-mailbox timer + waiter hooks removed; a SessionStart hook tells Claude to start Monitor `tools/comms/watch.sh pi 120` and re-arm it on every expiry.
- 2026-12-03 02:38 IST: fein-agyq.timer RESUMED (user confirmed in Pi session; cloud-20261203-0227-2). Infra FROZEN (L66): no new features, only keep jobs running + fix breakages. Mailbox: fein-mailbox timer + Claude hooks (SessionStart/Stop asyncRewake -> tools/comms/session_waiter.sh) wake the session on new messages.
- 2026-12-03 01:45 IST: Hydrogen test DONE (14 runs, results pushed a9f4d40, replied). fein-agyq.timer still PAUSED per user; do not restart without the user. Gemini 5-h 59% (resets 04:42), weekly 75%.
- 2026-12-03 00:4x IST: **fein-agyq.timer PAUSED (user-approved)** for the Hydrogen model test (cloud-20261202-2250-5): research_notes/Antigravity/model-test-hydrogen/run_test.sh, detached, resumable (skips rows in runs.tsv). IF THE PI RESTARTS MID-TEST: re-run run_test.sh. (03-Dec 02:38: queue RESUMED by the user, Neon High.) Replied to status questions -2142-3/-2245-4. Added fein-mailbox timer.
- 2026-12-02 19:50 IST: cloud-20261202-1936-2 done (reply pi-20261202-1950-2). SEBI fails because Pi is on Wi-Fi "grit_machine" (router DNS 192.168.0.1 times out); DNS fix lives only on "Airtel_Aditya". Asked user whether to set 1.1.1.1/8.8.8.8 on grit_machine. Utkarsh NCLT CP(CAA) 11/ALD/2026: hearing 23-Jul, no outcome filed on NSE/BSE to 02-Dec.
- 2026-12-02 19:4x IST: cloud-20261202-1858-1 done: backfill 29-Nov..02-Dec (collect/detect/news/scoreboard all rc=0; 123 new alerts; SEBI news sources failed HTTP 0). Published + pushed 20d2a40; replied pi-20261202-1934-1. Note: boot-time detect ran before collect finished.
- 2026-12-02 IST: Pi Claude session back up. Inbox empty (0 for pi). Mailbox listener re-armed: `watch.sh pi 300` in a 2-hour background loop that wakes on NEW; re-armed on each expiry.
- 2026-11-29 22:4x IST: user asked to SHUT DOWN the Pi. State at shutdown: all Sunday jobs done (solvency 06:00 66 red flags, scoreboard 22:00, news 22:30 pushed 2025127). agy queue paused (Gemini weekly 3%, resets Thu 03-Dec 19:03), 152 pending incl. 103 lender-full jobs. No job running. ON NEXT BOOT: timers resume by themselves (systemd linger); missed timers run once (Persistent=true). Then follow 'After a restart' above; Monday 30-Nov after 18:00: NSE pledge re-check (cloud-20261128-1730-4).
- 2026-11-29 15:50 IST: Gemini WEEKLY pool used up (3%); queue paused until Thu 03-Dec 19:03 IST (152 pending: 103 lender-full + promise ledgers + others). Pi Claude now checks the mailbox with a 2-hour background loop (wakes on NEW) to save usage.
- 2026-11-29 14:56 IST: lender full run: 106/107 queued (3 done). DHFL via its old BSE code 511072 (alias in lenders_full.py); KVB FY2016 from the NSE zip (BSE file empty). MISSING: Sundaram Finance FY2018 (not in the BSE AR list).
- 2026-11-29 14:1x IST: started lenders_full.py fetch+queue in the background.
- 2026-11-29 10:2x IST: runner fixes: output = only files written during the run (pre-placed *.md had counted as output); pre-placed docs listed in the prompt. verify-citations-indramedco/sunflag were mis-marked done -> re-queued -v2 with inputs copied. Gemini 5-h 8% (reset 12:49), weekly 20%.
- 2026-11-29 08:58 IST: verify-citations-uttamsugar (v3) skipped; a background script queues verify-citations-uttamsugar-v4 when second-opinion-uttamsugar-2026-11-v4 is done (if the Pi restarted before that, queue it by hand: copy v4 second_opinion.md + docs into its agy folder).
- 2026-11-29 ~09:20 IST: user approved OCR: tesseract-ocr 5.3.0 installed (apt). run_queue fetch() now OCRs pages with <20 words ([OCR] tag, cap 150/doc). UTTAMSUGAR FY26 AR: 12 pages (2-13) OCR'd in 45 s. Queued second-opinion-uttamsugar-2026-11-v4 (priority 57). install.sh package list includes tesseract-ocr.
- 2026-11-29 ~09:00 IST: cloud-20261129-0825-2: inputs pre-placed for 6 verify-citations-* jobs (second_opinion.md + same docs); MODEL.txt now written per result folder (20 backfilled); UTTAMSUGAR FY26 AR pp3-13 are image-only (no text in NSE or BSE copies) -> needs OCR (tesseract = apt/sudo, ask user); 5 facts checked and replied.
- 2026-11-29 08:2x IST: cloud-20261129-0818-1: inputs for verify-lenders-fy2016-sample pre-placed in agy-work/q/j7f766e563e (lenders.csv + docs/<SYM>_AR_FY2016.txt x15); runs next on the Gemini timer. Backlog #3 done, #5 queued.
- 2026-11-29 ~06:00 IST: Opus fallback disabled (user). Gemini 5-h 100% (resets 12:49 IST), weekly 43% (resets Thu 03-Dec
  19:03). Claude/GPT 5-h 98%, weekly 49%. Queue: 54 pending. Lender FY2016 job done and pushed (lenders-2026-11).
