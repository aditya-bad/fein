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

# --- lanes (29-Nov-2026, user's rules) -------------------------------------------------------------------------------
# gemini   : the main worker (Neon High). Runs only while the Gemini pool has room. Picks jobs RESERVED for it first
#            (a job interrupted by the Gemini limit, "E"), then the queue in order.
# fallback : Claude Opus 5.5 High, only while Gemini is exhausted, never takes a reserved job, one job at a time
#            (F, G, H ...), and is used for ONE 5-hour block in total: it stops for good once Gemini is back, once its own
#            pool runs low, or 5 h after it started. Re-enable only by the user (delete or edit FALLBACK_STATE).
STATE = os.path.join(WORK, "q", ".state")
FALLBACK_STATE = os.path.expanduser(os.environ.get("AGYQ_FALLBACK_STATE", "~/fein-data/agyq_fallback.json"))
FALLBACK_MODEL = os.environ.get("AGYQ_FALLBACK_MODEL", "claude-opus-5-5-high")
FALLBACK_HOURS = 5

def _alive(pid):
    try: os.kill(int(pid), 0); return True
    except Exception: return False

def claimed(jid):
    f = os.path.join(STATE, jid + ".claim")
    if not os.path.exists(f): return False
    try: c = json.load(open(f))
    except Exception: return False
    return _alive(c.get("pid", 0))

def claim(jid, lane):
    os.makedirs(STATE, exist_ok=True)
    json.dump({"lane": lane, "pid": os.getpid(), "at": dt.datetime.now().isoformat(timespec="seconds")},
              open(os.path.join(STATE, jid + ".claim"), "w"))

def unclaim(jid):
    try: os.remove(os.path.join(STATE, jid + ".claim"))
    except FileNotFoundError: pass

def reserved(jid): return os.path.exists(os.path.join(STATE, jid + ".reserved_gemini"))

def reserve_for_gemini(jid):
    os.makedirs(STATE, exist_ok=True); open(os.path.join(STATE, jid + ".reserved_gemini"), "w").write(dt.datetime.now().isoformat())

def unreserve(jid):
    try: os.remove(os.path.join(STATE, jid + ".reserved_gemini"))
    except FileNotFoundError: pass

def reserved_fb(jid): return os.path.exists(os.path.join(STATE, jid + ".reserved_fallback"))

def reserve_for_fallback(jid):
    """H: a job the fallback was running when ITS pool ran out. Gemini skips it; only the fallback finishes it later."""
    os.makedirs(STATE, exist_ok=True); open(os.path.join(STATE, jid + ".reserved_fallback"), "w").write(dt.datetime.now().isoformat())

def unreserve_fb(jid):
    try: os.remove(os.path.join(STATE, jid + ".reserved_fallback"))
    except FileNotFoundError: pass

def fb_state():
    try: return json.load(open(FALLBACK_STATE))
    except Exception: return {"status": "unused"}

def fb_set(**k):
    st = fb_state(); st.update(k); os.makedirs(os.path.dirname(FALLBACK_STATE), exist_ok=True)
    json.dump(st, open(FALLBACK_STATE, "w"), indent=1); return st

def cmd_for(model):
    """AGYQ_CMD with its --model replaced (or added)."""
    parts = shlex.split(AGYQ_CMD)
    if "--model" in parts: parts[parts.index("--model") + 1] = model
    else: parts[1:1] = ["--model", model]
    return parts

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
        if os.path.exists(os.path.join(Q, j["id"] + ".done.json")) or claimed(j["id"]):
            continue
        jobs.append(j)
    return sorted(jobs, key=lambda j: (-int(j.get("priority", 50)), j["id"]))

def filing_key(p):
    """Sort key: YYYYMMDDhhmmss from NSE's '_DDMMYYYYhhmmss' stamp; files without one sort first, by mtime."""
    m = re.search(r"_(\d{2})(\d{2})(20\d{2})(\d{6})(?!\d)", os.path.basename(p))
    return (1, m.group(3) + m.group(2) + m.group(1) + m.group(4)) if m else (0, str(os.path.getmtime(p)))

def work_name(jid):
    """Neutral agy folder name, no dates (29-Nov-2026): with '...-2026-11' folders agy merged the folder's date with a doc's
    date ('...-2026-10-07.txt') into a path outside its workspace -> read_file denied (AUTOAXLES v2/v3, UTTAMSUGAR)."""
    import hashlib
    return "j" + hashlib.sha1(jid.encode()).hexdigest()[:10]

OCR_MIN_WORDS = 20      # a page with fewer words than this from pdftotext is OCR'd (image-only pages, 29-Nov-2026)
OCR_MAX_PAGES = 150     # cap per document (~4 s/page on the Pi)

def ocr_fill(pdf, t):
    """Replace near-empty pages of the pdftotext output t with tesseract OCR of that page (marked [OCR]). Returns #pages OCR'd."""
    if not shutil.which("tesseract") or not shutil.which("pdftoppm") or not os.path.exists(t):
        return 0
    import tempfile
    pages = open(t, errors="replace").read().split("\f")
    n = 0
    with tempfile.TemporaryDirectory() as tmp:
        for i, pg in enumerate(pages):
            if n >= OCR_MAX_PAGES or len(pg.split()) >= OCR_MIN_WORDS or i == len(pages) - 1 and not pg.strip():
                continue
            base = os.path.join(tmp, "p")
            subprocess.run(["pdftoppm", "-r", "200", "-f", str(i + 1), "-l", str(i + 1), "-png", pdf, base],
                           capture_output=True, timeout=120)
            pngs = glob.glob(base + "*.png")
            if not pngs:
                continue
            r = subprocess.run(["tesseract", pngs[0], "-"], capture_output=True, text=True, timeout=180)
            for f in pngs: os.remove(f)
            txt = r.stdout.strip()
            if len(txt.split()) > len(pg.split()):
                pages[i] = "[OCR]\n" + txt + "\n"; n += 1
    if n:
        open(t, "w").write("\f".join(pages))
    return n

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
            k = ocr_fill(p, t)
            if k: log("ocr:", os.path.basename(t), k, "page(s)")
            add_page_markers(t)
            out.append("docs/" + os.path.basename(t))
    return out

def qsnap():
    """Remaining % per pool+window right now, e.g. {"Gemini Models | Five Hour": 88}; {} if agy did not answer (03-Dec, cloud)."""
    try:
        import quota
        return {f"{p} | {w}": pct for (p, w), (pct, _r) in quota.usage().items()}
    except Exception:
        return {}


def run_job(j, dry=False, cmd=None, lane="gemini"):
    cmd = cmd or shlex.split(AGYQ_CMD)
    wid = j["id"]; wdir = os.path.join(WORK, "q", work_name(wid)); docs = os.path.join(wdir, "docs")
    started = dt.datetime.now().isoformat(timespec="seconds")
    if dry:
        log("DRY", wid, "lane:", lane, "fetch:", j.get("fetch"), "cmd:", " ".join(cmd)); return
    os.makedirs(docs, exist_ok=True)
    fetched = []
    for s in j.get("fetch", []):
        try:
            fetched += fetch(s, docs)
        except Exception as e:
            log("fetch failed", s, e)
    if not fetched and os.path.isdir(docs):   # pre-placed inputs (no fetch step): list them so agy needn't run ls (29-Nov)
        fetched = sorted("docs/" + f for f in os.listdir(docs) if os.path.isfile(os.path.join(docs, f)))
    pre = sorted(f for f in os.listdir(wdir) if os.path.isfile(os.path.join(wdir, f)) and f != "PROMPT.md")
    prompt = (j["prompt"].strip() + "\n\nThe documents are text files under ./docs (list below; open them with exactly these relative paths). Work only in this folder. "
              "Write your outputs as files in this folder (" + ", ".join(j.get("outputs", ["*.md"])) + "). "
              "Quote page/section for every claim; write 'not in the documents' instead of guessing.\n" + GREP_RULE + "\nFiles:\n- " +
              "\n- ".join(fetched or ["(none fetched)"]) +
              ("\nAlso in this folder (inputs, do not overwrite): " + ", ".join(pre) if pre else ""))
    open(os.path.join(wdir, "PROMPT.md"), "w").write(prompt)
    q_before = qsnap()
    t0 = time.time(); rc = None; err = ""
    try:
        r = subprocess.run(cmd + [prompt], cwd=wdir, capture_output=True, text=True,
                           timeout=60 * int(j.get("timeout_min", 60)))
        rc = r.returncode; open(os.path.join(wdir, "agy_stdout.txt"), "w").write(r.stdout[-200000:] + "\n--stderr--\n" + r.stderr[-20000:])
    except subprocess.TimeoutExpired:
        rc = "timeout"
    except Exception as e:
        rc = "error"; err = str(e)
    q_after = qsnap()
    rdir = os.path.join(RES, wid); os.makedirs(rdir, exist_ok=True)
    copied = []
    for pat in j.get("outputs", ["*.md"]) + ["PROMPT.md", "agy_stdout.txt"]:
        for f in glob.glob(os.path.join(wdir, pat)):
            if os.path.isfile(f) and os.path.getsize(f) <= MAX_OUT_BYTES:
                shutil.copy2(f, rdir); copied.append(os.path.basename(f))
    open(os.path.join(rdir, "docs_list.txt"), "w").write("\n".join(fetched) + "\n")
    # only files written DURING this run count as output (pre-placed inputs like second_opinion.md matched *.md, 29-Nov)
    produced = [c for c in copied if c not in ("PROMPT.md", "agy_stdout.txt")
                and os.path.getmtime(os.path.join(wdir, c)) >= t0 - 1]
    so = open(os.path.join(wdir, "agy_stdout.txt"), errors="replace").read() if os.path.exists(os.path.join(wdir, "agy_stdout.txt")) else ""
    # 11-Dec: also when rc != 0 after partial output (sonacoms wrote 7/8 transcripts, then 429) -> keep it pending
    if (not produced or rc != 0) and re.search(r"quota|rate.?limit|RESOURCE_EXHAUSTED|limit reached|exceeded your", so, re.I):
        log("job", wid, lane, "hit the agy usage limit: left PENDING for a retry"); return "limit"
    status = "done" if rc == 0 and produced else (f"failed:{rc}" if rc != 0 else "failed:no_output")  # 28-Nov: rc 0 + no files = failure
    done = {"id": wid, "status": status, "started": started,
            "finished": dt.datetime.now().isoformat(timespec="seconds"), "minutes": round((time.time() - t0) / 60, 1),
            "lane": lane, "model": cmd[cmd.index("--model") + 1] if "--model" in cmd else "agy default",
            "agy_cmd": " ".join(cmd[:-1] if cmd and cmd[-1] == "-p" else cmd), "docs": len(fetched),
            "files": sorted(set(copied)), "error": err,
            # pool % remaining right before/after the agy call; used = before - after (a window reset in between shows < 0)
            "quota_before": q_before, "quota_after": q_after,
            "quota_used_pct": {k: q_before[k] - q_after[k] for k in q_before if k in q_after}}
    json.dump(done, open(os.path.join(Q, wid + ".done.json"), "w"), indent=1)
    model = done["model"]; effort = model.rsplit("-", 1)[-1] if model.split("-")[-1] in ("low", "medium", "high", "xhigh") else "n/a"
    open(os.path.join(rdir, "MODEL.txt"), "w").write(  # 29-Nov: model + effort in every result folder (cloud review)
        f"model: {model}\neffort: {effort}\nlane: {lane}\nstatus: {status}\nminutes: {done['minutes']}\nagy_cmd: {done['agy_cmd']}\n")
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
    assert re.fullmatch(r"j[0-9a-f]{10}", work_name("second-opinion-uttamsugar-2026-11"))
    c = cmd_for("claude-opus-5-5-high")
    assert c[c.index("--model") + 1] == "claude-opus-5-5-high" and c.count("--model") == 1, c
    global STATE
    keep = STATE; STATE = tempfile.mkdtemp()
    claim("job-a", "gemini"); assert claimed("job-a"); unclaim("job-a"); assert not claimed("job-a")
    reserve_for_gemini("job-e"); assert reserved("job-e"); unreserve("job-e"); assert not reserved("job-e")
    reserve_for_fallback("job-h"); assert reserved_fb("job-h") and not reserved("job-h"); unreserve_fb("job-h"); assert not reserved_fb("job-h")
    json.dump({"pid": 999999999}, open(os.path.join(STATE, "job-dead.claim"), "w")); assert not claimed("job-dead")
    shutil.rmtree(STATE); STATE = keep
    tdir = tempfile.mkdtemp()
    try:  # page split/replace logic (no PDF needed)
        txtf = os.path.join(tdir, "a.txt"); open(txtf, "w").write("plenty of words here " * 10 + "\f" + "" + "\f")
        pages = open(txtf).read().split("\f")
        assert len(pages[0].split()) >= OCR_MIN_WORDS and len(pages[1].split()) < OCR_MIN_WORDS
        assert ocr_fill("/nonexistent.pdf", txtf) == 0          # no PDF -> nothing replaced, no crash
    finally:
        shutil.rmtree(tdir)
    print("selftest ok")

if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a: selftest(); sys.exit(0)
    if "--list" in a:
        for j in pending(): print(j.get("priority", 50), j["id"], "-", j.get("title", ""))
        sys.exit(0)
    lane = a[a.index("--lane") + 1] if "--lane" in a else "gemini"
    assert lane in ("gemini", "fallback"), lane
    dry = "--dry-run" in a
    sync_pull()
    jobs = pending()
    if not jobs: log("queue empty"); sys.exit(0)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import quota
    u = {} if (dry or "--ignore-quota" in a) else quota.usage()
    g_st, g_pct, g_reset = quota.gemini_state(u) if u else ("ok", None, None)
    if lane == "gemini":
        if g_st == "low":
            log(f"quota: Gemini {g_pct}% left, resets {quota.fmt(g_reset)}; {len(jobs)} job(s) pending"); sys.exit(0)
        jobs = [j for j in jobs if not reserved_fb(j["id"])]                                     # H waits for the fallback
        if not jobs: log("only a job reserved for the fallback (H) is left"); sys.exit(0)
        jobs.sort(key=lambda j: (not reserved(j["id"]), -int(j.get("priority", 50)), j["id"]))   # the interrupted job E first
        cmd = shlex.split(AGYQ_CMD)
    else:
        st = fb_state()
        owed = [j for j in jobs if reserved_fb(j["id"])]
        if st.get("status") == "spent":
            if not owed:
                log("fallback: already used its one 5-hour block; waiting for Gemini only"); sys.exit(0)
            c_st, c_pct, c_reset = quota.pool_state(u, "claude") if u else ("unknown", None, None)
            if c_st != "ok":
                log(f"fallback: owes {owed[0]['id']} but the Claude pool is {c_st} (resets {quota.fmt(c_reset)})"); sys.exit(0)
            j = owed[0]; cmd = cmd_for(FALLBACK_MODEL)                     # finish ONLY H, then cool down for good
            log(f"fallback: Claude pool back -> finishing only {j['id']}")
            if dry:
                run_job(j, dry=True, cmd=cmd, lane=lane); sys.exit(0)
            claim(j["id"], lane)
            try: d = run_job(j, cmd=cmd, lane=lane)
            finally: unclaim(j["id"])
            if d != "limit":
                unreserve_fb(j["id"])
                if d: sync_push(f"agy queue (fallback, owed job): {j['id']} {d['status']}")
            sys.exit(0)
        if g_st == "unknown":
            log("fallback: agy /usage did not answer; doing nothing this tick"); sys.exit(0)
        if g_st != "low":
            if st.get("status") == "active":
                fb_set(status="spent", ended=dt.datetime.now().isoformat(timespec="seconds"), why="Gemini back")
                log("fallback: Gemini is back -> fallback block ended for good")
            sys.exit(0)
        c_st, c_pct, c_reset = quota.pool_state(u, "claude") if u else ("ok", None, None)
        if st.get("status") == "active":
            age_h = (dt.datetime.now() - dt.datetime.fromisoformat(st["started"])).total_seconds() / 3600
            if age_h >= FALLBACK_HOURS or c_st == "low":
                fb_set(status="spent", ended=dt.datetime.now().isoformat(timespec="seconds"),
                       why=f"{'5 h used' if age_h >= FALLBACK_HOURS else 'Claude pool low'}")
                log("fallback: block finished; stopping until Gemini is back (and not using fallback again)"); sys.exit(0)
        elif c_st == "low":
            log("fallback: Claude pool already low; not starting"); sys.exit(0)
        jobs = [j for j in jobs if not reserved(j["id"]) and not reserved_fb(j["id"])]          # never take E
        if not jobs: log("fallback: only jobs reserved for Gemini are left"); sys.exit(0)
        if st.get("status") != "active" and not dry:
            fb_set(status="active", started=dt.datetime.now().isoformat(timespec="seconds"), model=FALLBACK_MODEL)
            log(f"fallback: starting the one 5-hour block on {FALLBACK_MODEL} (Gemini resets {quota.fmt(g_reset)})")
        cmd = cmd_for(FALLBACK_MODEL)
    j = jobs[0]
    if dry:
        run_job(j, dry=True, cmd=cmd, lane=lane); sys.exit(0)
    claim(j["id"], lane)
    try:
        d = run_job(j, cmd=cmd, lane=lane)
    finally:
        unclaim(j["id"])
    if d == "limit":
        if lane == "gemini":
            reserve_for_gemini(j["id"])            # E: only Gemini resumes it
        else:
            reserve_for_fallback(j["id"])          # H: Gemini skips it; only the fallback finishes it when its pool is back
            fb_set(status="spent", ended=dt.datetime.now().isoformat(timespec="seconds"), why="Claude pool hit its limit",
                   owed=j["id"])
        sys.exit(0)
    if lane == "gemini":
        unreserve(j["id"])
    if d: sync_push(f"agy queue ({lane}): {j['id']} {d['status']}")
