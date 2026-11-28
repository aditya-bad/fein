# Antigravity job queue (no Claude usage to run)
Jobs (`<id>.json`) are run one at a time on the Pi by `tools/agyq/run_queue.py` (systemd user timer, every 15 min), with
Gemini 4 Neon High. Results land in `research_notes/Antigravity/queue/<id>/`; `<id>.done.json` records status, minutes, model.
Claude (cloud or Pi) only adds jobs and reviews results in batches. Fetch steps are whitelisted (our nse_fetch only).
