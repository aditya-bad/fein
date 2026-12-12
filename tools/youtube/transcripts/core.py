"""Shared logic for the YouTube transcript downloader (used by app.py and cli.py).

Downloads English subtitles only (never video/audio), cleans them to plain text with [m:ss]
marks, and writes one Markdown file per video plus a channel index:

  <out>/index.md
  <out>/NNN - <title>/transcript.md     (001 = oldest video)
  <out>/NNN - <title>/meta.json

Manual (creator-uploaded) English subtitles are preferred; YouTube's auto-generated
English captions are the fallback. Videos already saved are skipped on a re-run.
"""
import datetime
import html
import json
import os
import re
import shutil
import tempfile
import time
import zipfile

import yt_dlp

BAD_CHARS = r'[\\/:*?"<>|]'
BROWSERS = ["chrome", "firefox", "edge", "brave", "safari", "chromium", "opera", "vivaldi"]


# ---------------------------------------------------------------- cookies
class Cookies:
    """How yt-dlp should authenticate. mode: 'none' | 'browser' | 'file' | 'paste'."""

    def __init__(self, mode="none", browser=None, path=None, text=None):
        self.mode, self.browser, self.path, self.text = mode, browser, path, text
        self._tmp = None

    def opts(self):
        if self.mode == "browser" and self.browser:
            return {"cookiesfrombrowser": (self.browser,)}
        if self.mode in ("file", "paste"):
            if self._tmp is None:
                # Work on a private temp copy: yt-dlp rewrites the cookie file it is given.
                fd, self._tmp = tempfile.mkstemp(suffix="_cookies.txt")
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    if self.mode == "file":
                        fh.write(open(self.path, encoding="utf-8").read())
                    else:
                        fh.write(self.text if self.text.endswith("\n") else self.text + "\n")
                os.chmod(self._tmp, 0o600)
            return {"cookiefile": self._tmp}
        return {}

    def cleanup(self):
        if self._tmp and os.path.exists(self._tmp):
            os.remove(self._tmp)
        self._tmp = None


def check_cookie_text(text):
    """Return an error message if pasted text is not a Netscape cookies.txt, else None."""
    lines = [l for l in text.strip().splitlines() if l.strip() and not l.startswith("#")]
    if not lines:
        return "The pasted text is empty."
    if text.lstrip().startswith(("[", "{")):
        return ("This looks like JSON. yt-dlp needs the Netscape 'cookies.txt' format "
                "(tab-separated lines). Export again choosing the Netscape/cookies.txt format.")
    if not any(len(l.split("\t")) >= 7 for l in lines):
        return ("No tab-separated cookie lines found. Paste the whole cookies.txt file "
                "exactly as exported (it must keep its TAB characters).")
    if not any("youtube.com" in l for l in lines):
        return "No youtube.com cookies found. Export while on youtube.com and logged in."
    return None


# ---------------------------------------------------------------- helpers
def sanitize(title):
    t = re.sub(BAD_CHARS, "", title or "").strip().rstrip(".")
    return re.sub(r"\s+", " ", t)[:120] or "untitled"


def ts(sec):
    sec = int(sec or 0)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def fmt_date(d):
    return f"{d[:4]}-{d[4:6]}-{d[6:]}" if d and len(d) == 8 else "unknown"


def normalise_channel_url(url):
    """A bare channel URL lists only the home tab; point it at the full uploads list."""
    url = url.strip().split("?si=")[0]
    if re.search(r"youtube\.com/(@[^/]+|channel/[^/]+|c/[^/]+|user/[^/]+)/?$", url):
        return url.rstrip("/") + "/videos"
    return url


def base_opts(cookies):
    o = {"skip_download": True, "quiet": True, "no_warnings": True}
    o.update(cookies.opts())
    return o


# ---------------------------------------------------------------- listing
def list_videos(url, cookies):
    """Return (channel_name, [ {n, id, title, url} ]) numbered oldest first."""
    opts = base_opts(cookies)
    opts["extract_flat"] = True
    with yt_dlp.YoutubeDL(opts) as y:
        info = y.extract_info(normalise_channel_url(url), download=False)
    if info.get("_type") != "playlist":            # a single video URL
        entries = [{"id": info["id"], "title": info.get("title")}]
    else:
        entries = [e for e in (info.get("entries") or []) if e and e.get("id")]
        entries.reverse()                           # channel tabs are newest first
    name = info.get("channel") or info.get("uploader") or info.get("title") or "YouTube"
    vids = [{"n": i, "id": e["id"], "title": e.get("title") or e["id"],
             "url": f"https://www.youtube.com/watch?v={e['id']}"}
            for i, e in enumerate(entries, 1)]
    return name, vids


# ---------------------------------------------------------------- subtitles
def parse_vtt(path):
    """[(start_seconds, text)], tags stripped, rolling auto-caption repeats removed."""
    out, recent, start = [], [], 0.0
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if "-->" in line:
            parts = [float(x) for x in line.split("-->")[0].strip().split(":")]
            start = parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 \
                else parts[0] * 60 + parts[1]
            continue
        if (not line.strip() or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE"))
                or re.fullmatch(r"\d+", line.strip())):
            continue
        text = html.unescape(re.sub(r"<[^>]+>", "", line)).strip()
        if not text or text in recent:
            continue
        out.append((start, text))
        recent = (recent + [text])[-3:]
    return out


def to_paragraphs(cues, every=60):
    paras, cur, mark = [], [], None
    for start, text in cues:
        if mark is None:
            mark = start
        if start - mark >= every and cur:
            paras.append(f"[{ts(mark)}] " + " ".join(cur))
            cur, mark = [], start
        cur.append(text)
    if cur:
        paras.append(f"[{ts(mark)}] " + " ".join(cur))
    return paras


def _english_key(d):
    if not d:
        return None
    if "en" in d:
        return "en"
    keys = [k for k in sorted(d) if k.startswith("en")]
    return keys[0] if keys else None


def fetch_transcript(url, cookies):
    """Return (info, subtitle_type, cues). subtitle_type None means no English subtitles."""
    with yt_dlp.YoutubeDL(base_opts(cookies)) as y:
        info = y.extract_info(url, download=False)
    manual = _english_key(info.get("subtitles"))
    auto = info.get("automatic_captions") or {}
    if manual:
        kind, lang, flag = "manual (creator-uploaded)", manual, "writesubtitles"
    elif "en-orig" in auto or "en" in auto:
        kind, lang, flag = "auto-generated by YouTube", ("en-orig" if "en-orig" in auto else "en"), \
            "writeautomaticsub"
    else:
        return info, None, []
    tmp = tempfile.mkdtemp(prefix="yt_subs_")
    try:
        opts = base_opts(cookies)
        opts.update({flag: True, "subtitleslangs": [lang], "subtitlesformat": "vtt",
                     "outtmpl": os.path.join(tmp, "%(id)s.%(ext)s")})
        with yt_dlp.YoutubeDL(opts) as y:
            y.download([url])
        vtts = [f for f in os.listdir(tmp) if f.endswith(".vtt")]
        cues = parse_vtt(os.path.join(tmp, vtts[0])) if vtts else []
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return info, kind, cues


# ---------------------------------------------------------------- writing
def folder_for(out, v, pad):
    return os.path.join(out, f"{v['n']:0{pad}d} - {sanitize(v['title'])}")


def save_transcript(out, v, pad, total, channel, info, kind, cues):
    folder = folder_for(out, v, pad)
    os.makedirs(folder, exist_ok=True)
    today = datetime.date.today().isoformat()
    words = sum(len(t.split()) for _, t in cues)
    meta = {"n": v["n"], "id": v["id"], "url": v["url"], "title": info.get("title") or v["title"],
            "channel": info.get("channel") or channel, "upload_date": info.get("upload_date"),
            "duration_s": info.get("duration"), "subtitle_type": kind, "words": words,
            "status": "ok", "fetched": today}
    head = [f"# Transcript: \"{meta['title']}\" (raw, fetched with yt-dlp on {today})", "",
            f"Source: {v['url']}", "",
            f"- **Title:** {meta['title']}",
            f"- **Channel:** {meta['channel']}",
            f"- **URL:** {v['url']}",
            f"- **Upload date:** {fmt_date(meta['upload_date'])}",
            f"- **Number in channel (oldest first):** {v['n']:0{pad}d} of {total}",
            f"- **Subtitles used:** English, {kind}",
            f"- **Length:** {ts(meta['duration_s'])} video, ~{words} words",
            f"- **Stored:** {today}, verbatim from YouTube subtitles (timestamps condensed to "
            "[m:ss] about every minute). Claims are the speaker's, not verified.",
            "", "## Transcript", ""]
    with open(os.path.join(folder, "transcript.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(head + to_paragraphs(cues)) + "\n")
    with open(os.path.join(folder, "meta.json"), "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=1)
    return meta


def already_done(out, v, pad):
    m = os.path.join(folder_for(out, v, pad), "meta.json")
    if os.path.exists(m) and os.path.exists(os.path.join(os.path.dirname(m), "transcript.md")):
        return json.load(open(m, encoding="utf-8"))
    return None


def write_index(out, channel, channel_url, vids, results, pad):
    today = datetime.date.today().isoformat()
    ok = sum(1 for r in results.values() if r.get("status") == "ok")
    lines = [f"# YouTube channel: {channel}", "",
             f"- **Channel URL:** {channel_url}",
             f"- **Videos listed:** {len(vids)} (numbered oldest first)",
             f"- **Transcripts saved:** {ok}",
             f"- **Last run:** {today}", "",
             "| # | Upload date | Title | Original video | Subtitles | Status |",
             "|---|---|---|---|---|---|"]
    for v in vids:
        r = results.get(v["id"], {})
        title = (r.get("title") or v["title"]).replace("|", "–")
        subs = (r.get("subtitle_type") or "-").split(" ")[0]
        lines.append(f"| {v['n']:0{pad}d} | {fmt_date(r.get('upload_date'))} | {title} | "
                     f"{v['url']} | {subs} | {r.get('status', 'not selected')} |")
    with open(os.path.join(out, "index.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def make_zip(out):
    """Zip the output folder (transcripts + index). Returns the zip path."""
    zpath = out.rstrip("/\\") + ".zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(out):
            for f in files:
                if f.endswith((".md", ".json")):
                    full = os.path.join(root, f)
                    z.write(full, os.path.join(os.path.basename(out), os.path.relpath(full, out)))
    return zpath


def explain(err):
    """Turn a yt-dlp error into a short, actionable message."""
    s = str(err)
    if "confirm you" in s and "bot" in s:
        return "YouTube bot check: add cookies (see RUNBOOK section 4), then run again."
    if "429" in s:
        return "YouTube rate limit (HTTP 429): wait 10-30 minutes or raise the pause, then run again."
    if "Private video" in s:
        return "Private video: skipped."
    if "members" in s.lower() or "join this channel" in s.lower():
        return "Members-only video: skipped (needs cookies of a member account)."
    if "could not find" in s.lower() and "cookies" in s.lower():
        return "Could not read browser cookies: close the browser fully, or use the cookies.txt method."
    return s.splitlines()[0][:300]


# ---------------------------------------------------------------- run
def run(channel_url, out_root, cookies, select_ids=None, pause=20, retries=3, log=print,
        progress=None):
    """List, download selected (default all) transcripts, write index. Returns (out_dir, results)."""
    channel, vids = list_videos(channel_url, cookies)
    out = os.path.join(out_root, sanitize(channel))
    os.makedirs(out, exist_ok=True)
    pad = max(3, len(str(len(vids))))
    chosen = [v for v in vids if select_ids is None or v["id"] in select_ids]
    results = {}
    for v in vids:                                  # remember earlier runs for the index
        done = already_done(out, v, pad)
        if done:
            results[v["id"]] = done
    log(f"Channel: {channel} - {len(vids)} videos, {len(chosen)} selected. Saving to {out}")
    for k, v in enumerate(chosen, 1):
        tag = f"[{v['n']:0{pad}d}/{len(vids)}]"
        if progress:
            progress(k - 1, len(chosen), v["title"])
        if v["id"] in results and results[v["id"]].get("status") == "ok":
            log(f"{tag} already saved: {v['title']}")
            continue
        log(f"{tag} Processing: {v['title']}")
        for attempt in range(1, retries + 1):
            try:
                info, kind, cues = fetch_transcript(v["url"], cookies)
                if kind and cues:
                    meta = save_transcript(out, v, pad, len(vids), channel, info, kind, cues)
                    results[v["id"]] = meta
                    log(f"    saved ({kind}, ~{meta['words']} words)")
                else:
                    results[v["id"]] = {"status": "no English subtitles", "title": v["title"]}
                    log("    WARNING: no English subtitles - skipped")
                break
            except Exception as ex:                 # noqa: BLE001 - report and continue the batch
                msg = explain(ex)
                log(f"    attempt {attempt} failed: {msg}")
                results[v["id"]] = {"status": "failed: " + msg[:80], "title": v["title"]}
                if "bot check" in msg or "Private" in msg or "Members" in msg:
                    break
                time.sleep(30 * attempt)
        write_index(out, channel, channel_url, vids, results, pad)
        if "bot check" in results[v["id"]].get("status", ""):
            log("STOPPED: YouTube is asking for a sign-in. Add cookies and run again - "
                "videos already saved are skipped.")
            break
        if k < len(chosen):
            time.sleep(pause)
    if progress:
        progress(len(chosen), len(chosen), "done")
    write_index(out, channel, channel_url, vids, results, pad)
    ok = sum(1 for r in results.values() if r.get("status") == "ok")
    log(f"DONE: {ok} of {len(vids)} transcripts saved in {out}")
    return out, results
