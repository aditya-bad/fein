#!/usr/bin/env python3
"""Antigravity quota check (28-Nov-2026). Parses `agy -p /usage` (no model tokens used).

    python3 tools/agyq/quota.py            # print pools: remaining %, reset time (UTC and IST)
    python3 tools/agyq/quota.py --ok       # exit 0 if the Gemini pool has room, 3 if exhausted/low, 2 if unknown
    python3 tools/agyq/quota.py --watch 600  # every N s print one line ONLY when the Gemini state changes (for Monitor)

Used by run_queue.py so a job is not started (and not burned as 'failed') while the Gemini limit is used up.
"""
import datetime as dt, re, subprocess, sys, time

LOW_PCT = 3          # treat <= 3% remaining as exhausted
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))


def usage(timeout=90):
    """{(pool, window): (remaining_pct, reset_datetime_utc or None)}; {} if agy did not answer."""
    try:
        r = subprocess.run(["agy", "--print-timeout", "80s", "-p", "/usage"], capture_output=True, text=True,
                           timeout=timeout, cwd="/tmp")
    except Exception:
        return {}
    out = {}
    for line in r.stdout.splitlines():
        m = re.match(r"^(.+?)\t(Weekly|Five Hour) Limit Remaining\t(\d+)%\t(\S+)", line.strip())
        if m:
            reset = None
            try:
                reset = dt.datetime.fromisoformat(m.group(4).replace("Z", "+00:00"))
                if reset.year < 2000:
                    reset = None
            except ValueError:
                pass
            out[(m.group(1), m.group(2))] = (int(m.group(3)), reset)
    return out


def gemini_state(u):
    """('ok'|'low'|'unknown', remaining_pct_min, reset_utc_of_the_binding_window)."""
    g = [(pct, reset) for (pool, _w), (pct, reset) in u.items() if pool.lower().startswith("gemini")]
    if not g:
        return "unknown", None, None
    pct, reset = min(g, key=lambda x: x[0])
    return ("low" if pct <= LOW_PCT else "ok"), pct, reset


def pool_state(u, prefix):
    """Like gemini_state for any pool whose name starts with prefix (e.g. 'claude' = 'Claude and GPT models')."""
    g = [(pct, reset) for (pool, _w), (pct, reset) in u.items() if pool.lower().startswith(prefix)]
    if not g:
        return "unknown", None, None
    pct, reset = min(g, key=lambda x: x[0])
    return ("low" if pct <= LOW_PCT else "ok"), pct, reset


def fmt(reset):
    return reset.astimezone(IST).strftime("%a %d %b %H:%M IST") if reset else "-"


def main(a):
    if "--watch" in a:
        every = int(a[a.index("--watch") + 1]) if len(a) > a.index("--watch") + 1 else 600
        last = None
        while True:
            st, pct, reset = gemini_state(usage())
            if st != "unknown" and st != last:
                print(f"GEMINI_{st.upper()} remaining={pct}% reset={fmt(reset)}", flush=True)
                last = st
            time.sleep(every)
    u = usage()
    if "--ok" in a:
        st, pct, reset = gemini_state(u)
        print(f"gemini {st} {pct}% reset {fmt(reset)}")
        sys.exit({"ok": 0, "low": 3}.get(st, 2))
    for (pool, w), (pct, reset) in sorted(u.items()):
        print(f"{pool:24s} {w:9s} {pct:3d}% remaining  resets {fmt(reset)}")
    if not u:
        print("agy /usage did not answer")


if __name__ == "__main__":
    main(sys.argv[1:])
