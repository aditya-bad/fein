#!/usr/bin/env python3
"""Antigravity job queue runner for the Pi (no Claude usage). One job per run; a systemd user timer runs it every 15 min.

Queue:   comms/agy_queue/<id>.json   (written by the cloud or Pi Claude, pushed to GitHub)
Done:    comms/agy_queue/<id>.done.json  (status, timings, model, files)
Results: research_notes/Antigravity/queue/<id>/   (agy outputs + the prompt + fetched-docs list)

Job file:
{"id": "...", "title": "...", "priority": 50,
 "fetch": [{"source": "nse", "what": "transcripts" | "annual_reports", "symbol": "SYM", "keep": 4}],
 "prompt": "instructions for agy (it only sees the files in its folder)",
 "outputs": ["*.md", "*.csv", "*.jsonl"], "timeout_min": 60}

Safety: fetch steps are a fixed whitelist (our own tools/nse_fetch.py only); the prompt runs inside agy's sandbox in a fresh
folder under $AGY_WORK/q/<id>; nothing from a job is ever executed as a shell command. Outputs copied back are size-capped.
agy command comes from env AGYQ_CMD (default: 'agy --sandbox --model gemini-4-neon-high -p'). Never put secrets in jobs.
  python3 tools/agyq/run_queue.py            # run the next pending job (by priority, then id)
  python3 tools/agyq/run_queue.py --list     # show queue
  python3 tools/agyq/run_queue.py --dry-run  # fetch nothing, run nothing, show what would happen
  python3 tools/agyq/run_queue.py --selftest
"""
import datetime as dt, fnmatch, glob, json, os, re, shlex, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Q = os.path.join(ROOT, "comms", "agy_queue")
RES = os.path.join(ROOT, "research_notes", "Antigravity", "queue")
WORK = os.path.expanduser(os.environ.get("AGY_WORK", "~/Desktop/money/agy-work"))
AGYQ_CMD = os.environ.get("AGYQ_CMD", "agy --sandbox --model gemini-4-neon-high -p")
BRANCH = os.environ.get("FEIN_BRANCH", "claude/focused-brahmagupta-g3hraq")
MAX_OUT_BYTES = 2_000_000
ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{2,80}$")
WHAT = {"transcripts", "annual_reports"}

def log(*a): print(dt.datetime.now().isoformat(timespec="seconds"), *a, flush=True)

def git(*a, check=False):
    return subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, check=check)

def sync_pull():
    git("fetch", "-q", "--no-write-fetch-head", "origin", f"+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}")
    git("rebase", "-q", "--autostash", f"origin/{BRANCH}")

def sync_push(msg):
    git("add", "comms/agy_queue", "research_notes/Antigravity/queue")
    if git("diff", "--cached", "--quiet").returncode == 0:
        return
    git("commit", "-q", "-m", msg + "\n\nCo-Authored-By: Antigravity (Gemini) via FEIN agy queue <noreply@google.com>")
    for i in range(4):
        sync_pull()
        if git("push", "-q", "origin", f"HEAD:{BRANCH}").returncode == 0:
            log("pushed"); return
        time.sleep(2 ** (i + 1))
    log("ERROR: push failed")

def pending():
    jobs = []
    for f in glob.glob(os.path.join(Q, "*.json")):
        if f.endswith(".done.json"):
            continue
        try:
            j = json.load(open(f))
        except Exception as e:
            log("bad job file", f, e); continue
        if not ID_RE.match(j.get("id", "")) or os.path.basename(f) != j["id"] + ".json":
            log("skip: id/filename mismatch", f); continue
        if os.path.exists(os.path.join(Q, j["id"] + ".done.json")):
            continue
        jobs.append(j)
    return sorted(jobs, key=lambda j: (-int(j.get("priority", 50)), j["id"]))

def filing_key(p):
    """Sort key: YYYYMMDDhhmmss from NSE's '_DDMMYYYYhhmmss' stamp; files without one sort first, by mtime."""
    m = re.search(r"_(\d{2})(\d{2})(20\d{2})(\d{6})(?!\d)", os.path.basename(p))
    return (1, m.group(3) + m.group(2) + m.group(1) + m.group(4)) if m else (0, str(os.path.getmtime(p)))

def add_page_markers(t):
    """'=== PAGE n ===' at each form feed (prompts ask for page citations) and squeeze layout padding (Pi, 28-Nov-2026)."""
    pages = open(t, errors="replace").read().split("\f")
    txt = "".join(f"\n=== PAGE {i + 1} ===\n" + pg for i, pg in enumerate(pages) if pg.strip())
    txt = re.sub(r"[ \t]{3,}", "   ", txt); txt = re.sub(r"\n{3,}", "\n\n", txt)
    open(t, "w").write(txt)

GREP_RULE = ("Page breaks are marked '=== PAGE n ==='. To search large files you may run grep, but only as ONE plain command "
             "with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 40 'related party' "
             "docs/FILE.txt (agy print mode denies anything else). Otherwise use your file-reading tool. Do not access the internet.")

def fetch(step, docs):
    if step.get("source") != "nse" or step.get("what") not in WHAT or not re.match(r"^[A-Z0-9&-]{1,20}$", step.get("symbol", "")):
        raise ValueError(f"fetch step not allowed: {step}")
    d = os.path.join(docs, f"{step['symbol']}_{step['what']}")
    os.makedirs(d, exist_ok=True)
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "nse_fetch.py"), step["what"], step["symbol"], "--download", d],
                   capture_output=True, text=True, timeout=1800)
    pdfs = sorted(glob.glob(os.path.join(d, "*.pdf")), key=os.path.getmtime)
    keep = int(step.get("keep", 4))
    # keep the newest `keep` by the NSE filing stamp in the name (_DDMMYYYYhhmmss_), else by mtime.
    # (Fixed 28-Nov-2026: sorting the raw DDMMYYYY string picked a 2022 cover letter and an FY25 AR as "latest".)
    pdfs = sorted(pdfs, key=filing_key)[-keep:]
    out = []
    tag = "AR" if step["what"] == "annual_reports" else "TR"
    for p in pdfs:
        # Short flat names in docs/ (28-Nov-2026): with long nested names agy mangled a path to outside its folder -> read denied.
        k = filing_key(p)
        stamp = f"{k[1][:4]}-{k[1][4:6]}-{k[1][6:8]}" if k[0] else str(len(out) + 1)
        t = os.path.join(docs, f"{step['symbol']}_{tag}_{stamp}.txt")
        subprocess.run(["pdftotext", "-layout", p, t], capture_output=True, timeout=300)
        if os.path.exists(t):
            add_page_markers(t)
            out.append("docs/" + os.path.basename(t))
    return out

def run_job(j, dry=False):
    wid = j["id"]; wdir = os.path.join(WORK, "q", wid); docs = os.path.join(wdir, "docs")
    started = dt.datetime.now().isoformat(timespec="seconds")
    if dry:
        log("DRY", wid, "fetch:", j.get("fetch"), "cmd:", AGYQ_CMD); return
    os.makedirs(docs, exist_ok=True)
    fetched = []
    for s in j.get("fetch", []):
        try:
            fetched += fetch(s, docs)
        except Exception as e:
            log("fetch failed", s, e)
    prompt = (j["prompt"].strip() + "\n\nThe documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. "
              "Write your outputs as files in this folder (" + ", ".join(j.get("outputs", ["*.md"])) + "). "
              "Quote page/section for every claim; write 'not in the documents' instead of guessing.\n" + GREP_RULE + "\nFiles:\n- " +
              "\n- ".join(fetched or ["(none fetched)"]))
    open(os.path.join(wdir, "PROMPT.md"), "w").write(prompt)
    t0 = time.time(); rc = None; err = ""
    try:
        r = subprocess.run(shlex.split(AGYQ_CMD) + [prompt], cwd=wdir, capture_output=True, text=True,
                           timeout=60 * int(j.get("timeout_min", 60)))
        rc = r.returncode; open(os.path.join(wdir, "agy_stdout.txt"), "w").write(r.stdout[-200000:] + "\n--stderr--\n" + r.stderr[-20000:])
    except subprocess.TimeoutExpired:
        rc = "timeout"
    except Exception as e:
        rc = "error"; err = str(e)
    rdir = os.path.join(RES, wid); os.makedirs(rdir, exist_ok=True)
    copied = []
    for pat in j.get("outputs", ["*.md"]) + ["PROMPT.md", "agy_stdout.txt"]:
        for f in glob.glob(os.path.join(wdir, pat)):
            if os.path.isfile(f) and os.path.getsize(f) <= MAX_OUT_BYTES:
                shutil.copy2(f, rdir); copied.append(os.path.basename(f))
    open(os.path.join(rdir, "docs_list.txt"), "w").write("\n".join(fetched) + "\n")
    produced = [c for c in copied if c not in ("PROMPT.md", "agy_stdout.txt")]
    so = open(os.path.join(wdir, "agy_stdout.txt"), errors="replace").read() if os.path.exists(os.path.join(wdir, "agy_stdout.txt")) else ""
    if not produced and re.search(r"quota|rate.?limit|RESOURCE_EXHAUSTED|limit reached|exceeded your", so, re.I):
        log("job", wid, "hit the agy usage limit: left PENDING for a retry after the reset"); return None
    status = "done" if rc == 0 and produced else (f"failed:{rc}" if rc != 0 else "failed:no_output")  # 28-Nov: rc 0 + no files = failure
    done = {"id": wid, "status": status, "started": started,
            "finished": dt.datetime.now().isoformat(timespec="seconds"), "minutes": round((time.time() - t0) / 60, 1),
            "agy_cmd": AGYQ_CMD.split(" -p")[0], "docs": len(fetched), "files": sorted(set(copied)), "error": err}
    json.dump(done, open(os.path.join(Q, wid + ".done.json"), "w"), indent=1)
    log("job", wid, done["status"], done["minutes"], "min")
    return done

def selftest():
    j = {"id": "x-1", "fetch": [{"source": "nse", "what": "transcripts", "symbol": "ABC", "keep": 2}], "prompt": "p"}
    assert ID_RE.match(j["id"]) and not ID_RE.match("../etc")
    names = ["X_22052026182736_Q4.pdf", "X_23052022182150_Cover.pdf", "X_24052025215606_Q4.pdf", "X_31052024180816_Q4.pdf",
             "AR_27028_X_2024_2025_A_18072025200747.pdf"]
    order = [n.split("_")[1] if n.startswith("X") else "AR" for n in sorted(names, key=lambda n: filing_key(n))]
    assert order == ["23052022182150", "31052024180816", "24052025215606", "AR", "22052026182736"], order
    import tempfile
    tf = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False); tf.write("p1 a      b\fp2"); tf.close()
    add_page_markers(tf.name); txt = open(tf.name).read(); os.unlink(tf.name)
    assert "=== PAGE 1 ===" in txt and "=== PAGE 2 ===" in txt and "      " not in txt
    for bad in ({"source": "nse", "what": "rm -rf", "symbol": "A"}, {"source": "web", "what": "transcripts", "symbol": "A"},
                {"source": "nse", "what": "transcripts", "symbol": "a;b"}):
        try: fetch(bad, "/tmp"); raise AssertionError("should refuse")
        except ValueError: pass
    print("selftest ok")

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: selftest(); sys.exit(0)
    if "--list" in a:
        for j in pending(): print(j.get("priority", 50), j["id"], "-", j.get("title", ""))
        sys.exit(0)
    sync_pull()
    jobs = pending()
    if not jobs: log("queue empty"); sys.exit(0)
    if "--dry-run" not in a and "--ignore-quota" not in a:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import quota  # 28-Nov-2026: don't start (and burn) a job while the Gemini limit is used up
        st, pct, reset = quota.gemini_state(quota.usage())
        if st == "low":
            log(f"quota: Gemini {pct}% left, resets {quota.fmt(reset)}; {len(jobs)} job(s) left pending"); sys.exit(0)
    d = run_job(jobs[0], dry="--dry-run" in a)
    if d: sync_push(f"agy queue: {jobs[0]['id']} {d['status']}")
