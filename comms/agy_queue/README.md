# Antigravity job queue (no Claude usage to run)
Jobs (`<id>.json`) are run one at a time on the Pi by `tools/agyq/run_queue.py` (systemd user timer, every 15 min), with
Gemini 4 Neon High. Results land in `research_notes/Antigravity/queue/<id>/`; `<id>.done.json` records status, minutes, model.
Claude (cloud or Pi) only adds jobs and reviews results in batches. Fetch steps are whitelisted (our nse_fetch only).

## Models and limits (user decision, 29-Nov-2026) — full rule in CLAUDE.md "agy queue model & limit process"
- Gemini 4 Neon High does the work. Only while the Gemini pool is exhausted does the fallback lane (Claude Opus 5.5 High) run,
  one job at a time, for ONE 5-hour block ever (`~/fein-data/agyq_fallback.json`).
- The job Gemini was on when its limit hit ("E") is reserved for Gemini; the job Opus was on when Opus's limit hit ("H") is
  reserved for Opus. Each worker skips the other's reserved job. Reservations live in `agy-work/q/.state/`.
- Every `<id>.done.json` records `lane` and `model`. Writers of jobs: optional `"priority"`; do not set models per job.
