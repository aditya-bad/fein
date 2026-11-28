# Decisions log

| Date | Decision | Why |
|---|---|---|
| 2026-11-19 | Focus on long-term investing in Indian small/mid caps; avoid F&O/day trading | Base rates: 87–93% of individual F&O traders lose |
| 2026-11-19 | Treat the 13-stock pipeline as a learning watchlist, not conviction | User called it an amateur move; no edge from public screens |
| 2026-11-19 | Build persistent memory in repo (CLAUDE.md + memory/ + MY_MEMORY.md) before more work | User request; Claude has no cross-session memory otherwise |
| 2026-11-19 | Proposed edge thesis "Lynch at scale" (promise tracker + change detection + user scuttlebutt) | Pending user's answers on their profile |
| 2026-11-19 | `claude/focused-brahmagupta-g3hraq` is the user's go-to branch (not main); everything refers to it | User preference; recommended setting it as GitHub default branch so new sessions load memory. PR #1 to main optional — close once default branch is switched |
| 2026-11-28 | Standing approval: Pi may do cloud mailbox tasks without asking if within FEIN work (fein-* jobs, healthcheck, tools/, repo code fixes + push to our branch, Antigravity on public docs in agy-work, public NSE/BSE/news fetches). Still ask for sudo, system/network/firewall, install/remove software, passwords/keys, broker actions, deletes outside repo, force-push/other branches, anything unusual. Valid until revoked. | User decision in Pi session, to cut approval round-trips; recorded in CLAUDE.md "Two sessions" |
| 2026-11-28 | Antigravity may run read-only commands (grep, head, tail, wc, cat, ls, sed) inside ~/Desktop/money for its jobs; passed per run via agy --settings allow rules, inside --sandbox. Default agy model stays Gemini 4 Neon (High) (logs confirm it was used, not Hydrogen). | User answer in Pi session after agy print mode denied grep on 1 MB annual reports |
| 2026-11-28 | Installed fein-agyq.timer: every 15 min systemd runs one Antigravity job from comms/agy_queue (Neon High, sandbox, grep-only, accept-edits) and auto-pushes results to research_notes/Antigravity/queue/. Off switch: systemctl --user disable --now fein-agyq.timer | User approved in Pi session (cloud request cloud-20261128-2221-16); queued prompts are repo-writable, so review results in batches |
| 2026-11-28 | ~~agyq read_file rule~~ not needed (bare "read_file" is an invalid grant): the denial was agy mangling a long doc path to outside its folder; fixed with short flat doc names. AGYQ_CMD stays grep-only. Timer resumed. | User approved read_file; Pi found the real cause |
