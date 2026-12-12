# Runbook: YouTube transcript downloader

Paste a YouTube channel (or playlist, or single video) link, see every video, tick the ones you
want, and download their **English transcripts** as Markdown files, then make one ZIP to hand to
Claude. No video or audio is downloaded. Everything runs on your own computer.

There are two ways to use it, sharing the same code:
- **Website** (`app.py`): opens in your browser at `http://localhost:8501`.
- **Terminal** (`cli.py`): same features as commands.

---

## 1. What you get

```
transcripts/
  Capital Growth/                       <- one folder per channel
    index.md                            <- all videos: number, upload date, title, original link, status
    001 - Is GOOG A Buy For 2023 Google Stock Analysis/
      transcript.md                     <- header + text with [m:ss] marks
      meta.json                         <- small metadata summary
    002 - ...
transcripts/Capital Growth.zip          <- the file you send to Claude
```

- Numbering is **oldest video first** (001 = the first video the channel uploaded).
- Each `transcript.md` starts with `Source: https://www.youtube.com/watch?v=<id>`, then title,
  channel, URL, upload date, which subtitles were used, and length.
- Creator-uploaded English subtitles are used when they exist; otherwise YouTube's
  auto-generated English captions (these have little or no punctuation).
- Running it again **skips videos already saved**, so you can stop and resume any time.

---

## 2. One-time setup

### 2.1 Install Python 3.10 or newer
- **Windows:** https://www.python.org/downloads/ (tick "Add python.exe to PATH" in the installer).
- **macOS:** `brew install python` or the installer from python.org.
- **Linux / Raspberry Pi:** usually already installed (`python3 --version`).

### 2.2 Install a JavaScript runtime (recommended by yt-dlp for YouTube)
yt-dlp needs one to solve YouTube's player challenges. Install **Deno** (or Node.js):
- Windows (PowerShell): `irm https://deno.land/install.ps1 | iex`
- macOS / Linux: `curl -fsSL https://deno.land/install.sh | sh`

If you already have Node.js 20+ that also works.

### 2.3 Get the tool folder
Copy the folder `tools/youtube/transcripts/` (from the repo or the ZIP Claude sent) anywhere,
for example `Documents/yt-transcripts`. Open a terminal in that folder.

### 2.4 Create a virtual environment and install the two packages

macOS / Linux:
```bash
python3 -m venv .venv
```
```bash
source .venv/bin/activate
```
```bash
pip install -r requirements.txt
```

Windows (PowerShell):
```powershell
py -m venv .venv
```
```powershell
.venv\Scripts\Activate.ps1
```
```powershell
pip install -r requirements.txt
```
(If PowerShell refuses to run the activate script: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then try again.)

Next time you only need the `activate` line, then step 3 or 5.

Keep yt-dlp current; YouTube changes often and old versions break:
```bash
pip install -U yt-dlp
```

---

## 3. Use the website

```bash
streamlit run app.py
```
Your browser opens `http://localhost:8501`. Then:
1. **Paste the link**, e.g. `https://www.youtube.com/@capitalgrowthjt` (the `?si=...` part is fine).
2. Click **List videos**. All videos appear, oldest first, with their links.
3. Tick/untick videos (**Select all** / **Select none** buttons help).
4. Click **3. Download transcripts**. A progress bar and live log show each video.
5. When done, click **Download ZIP of all transcripts**, and send that ZIP to Claude.

Left sidebar: output folder, the pause between videos (20 s default; raise it if you see
HTTP 429), and the **cookie** options (section 4). Stop the website with `Ctrl+C` in the terminal.

---

## 4. Cookies (only if YouTube blocks you)

You only need this if you see **"Sign in to confirm you're not a bot"**. Cookies let yt-dlp make
requests as your logged-in YouTube account.

> **Safety first.** A cookies file is your logged-in session: anyone who has it can use your
> Google account. Never paste it into a chat (including Claude), email it, or commit it to git.
> The tool keeps it only in a private temp file and deletes it after each run. Using a
> spare Google account is safest: heavy downloading can get an account rate-limited.

### Why not copy cookies from the browser console?
`document.cookie` in DevTools **cannot see YouTube's login cookies** (they are marked
*HttpOnly*), so a console copy will not work. Use method A or B.

### Method A: let yt-dlp read your browser (easiest)
1. Log in to youtube.com in the browser.
2. **Close that browser completely** (Chrome and Edge lock their cookie database).
3. Website: Cookies → **Read from my browser** → pick the browser.
   Terminal: `python cli.py --url "<link>" --cookies-from-browser firefox`

**Firefox works best.** Chrome/Edge on Windows encrypt cookies in a way yt-dlp often cannot read
("Failed to decrypt with DPAPI" / "could not copy cookie database"). If that happens, use Firefox
or method B.

### Method B: export a cookies.txt file
1. Install a cookies.txt exporter extension, e.g. **"Get cookies.txt LOCALLY"**
   (Chrome/Edge/Brave) or **"cookies.txt"** (Firefox). Choose one that exports locally and is
   open source.
2. Open a **private/incognito window** (allow the extension in incognito in its settings).
3. Log in to YouTube in that window.
4. In the same tab go to `https://www.youtube.com/robots.txt`
   (this keeps YouTube from rotating the cookies while you export).
5. Click the extension → export for **youtube.com** in **Netscape** format → save as `cookies.txt`.
6. **Close the private window** right away (do not keep browsing with it).
7. Use the file:
   - Website: Cookies → **Upload cookies.txt**, or open the file in a text editor, copy
     everything and use **Paste cookies.txt text**.
   - Terminal: `python cli.py --url "<link>" --cookies cookies.txt`

A correct file starts with `# Netscape HTTP Cookie File` and has TAB-separated lines such as
`.youtube.com  TRUE  /  TRUE  1790000000  SID  ...`. If it starts with `[` or `{` it is JSON:
export again in Netscape format. The tool checks this and tells you.

Cookies stop working when you log out of that browser session, or after a while. If the bot
message comes back, export fresh cookies.

---

## 5. Use the terminal instead

Interactive (asks for the link, cookies, which videos, and whether to zip):
```bash
python cli.py
```

Just list the videos (numbers are oldest first):
```bash
python cli.py --url "https://www.youtube.com/@capitalgrowthjt" --list
```

Download everything and zip it:
```bash
python cli.py --url "https://www.youtube.com/@capitalgrowthjt" --zip
```

Download only some videos, by number from `--list`:
```bash
python cli.py --url "https://www.youtube.com/@capitalgrowthjt" --only 3-10,15 --zip
```

With cookies:
```bash
python cli.py --url "https://www.youtube.com/@capitalgrowthjt" --cookies cookies.txt --zip
```
```bash
python cli.py --url "https://www.youtube.com/@capitalgrowthjt" --cookies-from-browser firefox --zip
```

Other options: `--out <folder>` (default `./transcripts`), `--pause <seconds>` (default 20).
Progress looks like `[003/34] Processing: Top 4 Stocks To Buy In 2023 ...`.
Press `Ctrl+C` to stop; run the same command again to continue.

---

## 6. Hand the transcripts to Claude
1. Find the ZIP: `transcripts/<Channel name>.zip` (the website also offers a download button).
2. Upload the ZIP in the Claude chat. Claude stores it under
   `research_notes/YouTube/<Channel>/` with the same numbering and `index.md`.
3. Check the ZIP does **not** contain `cookies.txt` (the tool never puts it there, but double-check
   if you moved files around).

---

## 7. Troubleshooting

| Message | What it means | Fix |
|---|---|---|
| `Sign in to confirm you're not a bot` | YouTube wants a logged-in session | Section 4 (cookies). The run stops at the first such video; saved ones are kept. |
| `HTTP Error 429: Too Many Requests` | Too many requests too fast | Wait 15–30 min, raise the pause to 40–60 s, run again (it resumes). |
| `no English subtitles - skipped` | The video has no English captions at all | Nothing to do; it is listed as skipped in `index.md`. |
| `Private video` / `Members-only` | Not public | Skipped. Members-only works only with cookies of a member account. |
| `Could not copy Chrome cookie database` / `Failed to decrypt` | Browser still open, or Windows Chrome encryption | Close the browser fully; or use Firefox; or method B. |
| `Requested format is not available` / `n challenge` / `JS runtime` warnings | yt-dlp is old or has no JS runtime | `pip install -U yt-dlp` and install Deno (2.2). |
| `streamlit: command not found` | venv not active | Run the `activate` line from 2.4 again. |
| `ModuleNotFoundError: No module named 'yt_dlp'` | packages not installed in this venv | `pip install -r requirements.txt` |
| Only a few videos listed | You pasted a link to a tab such as Shorts | Paste the plain channel link; the tool adds `/videos` itself. |
| Text has no punctuation | Auto-generated captions (the channel uploaded none) | Normal; the header says "auto-generated by YouTube". |
