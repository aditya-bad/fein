"""Local website for the YouTube transcript downloader.

Start it with:   streamlit run app.py
It opens in your browser at http://localhost:8501 and only runs on your computer.
"""
import os
import sys

import streamlit as st

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402

st.set_page_config(page_title="YouTube transcripts", page_icon="📝", layout="wide")
st.title("YouTube transcript downloader")
st.caption("English subtitles only. No video or audio is downloaded. Everything stays on this computer.")

# ---------------------------------------------------------------- sidebar: settings
with st.sidebar:
    st.header("Settings")
    out_root = st.text_input("Save transcripts in folder", value=os.path.abspath("transcripts"))
    pause = st.slider("Pause between videos (seconds)", 5, 120, 20,
                      help="Longer pauses make YouTube rate limits (HTTP 429) less likely.")
    st.header("Cookies")
    st.caption("Only needed if YouTube says “Sign in to confirm you’re not a bot”. See RUNBOOK section 4.")
    mode = st.radio("Cookie source",
                    ["None", "Read from my browser", "Upload cookies.txt", "Paste cookies.txt text"])
    cookies, cookie_error = core.Cookies(), None
    if mode == "Read from my browser":
        b = st.selectbox("Browser", core.BROWSERS)
        st.caption("Close that browser completely first (Chrome/Edge lock their cookie file).")
        cookies = core.Cookies("browser", browser=b)
    elif mode == "Upload cookies.txt":
        up = st.file_uploader("cookies.txt (Netscape format)", type=["txt"])
        if up:
            text = up.getvalue().decode("utf-8", "replace")
            cookie_error = core.check_cookie_text(text)
            cookies = core.Cookies("paste", text=text)
        else:
            cookie_error = "Upload a cookies.txt file."
    elif mode == "Paste cookies.txt text":
        text = st.text_area("Paste the whole cookies.txt here", height=160)
        cookie_error = core.check_cookie_text(text) if text.strip() else "Paste the cookies.txt text."
        cookies = core.Cookies("paste", text=text)
    if mode != "None":
        if cookie_error:
            st.warning(cookie_error)
        else:
            st.success("Cookies ready. They are kept in memory / a private temp file and deleted after each run.")

# ---------------------------------------------------------------- step 1: list
url = st.text_input("1. Paste a YouTube channel, playlist or video link",
                    placeholder="https://www.youtube.com/@capitalgrowthjt")
if st.button("List videos", type="primary", disabled=not url.strip()):
    if mode != "None" and cookie_error:
        st.error("Fix the cookie settings first: " + cookie_error)
    else:
        with st.spinner("Asking YouTube for the video list ..."):
            try:
                channel, vids = core.list_videos(url, cookies)
                st.session_state.update(channel=channel, vids=vids, url=url, zip=None)
            except Exception as ex:  # noqa: BLE001
                st.error(core.explain(ex))
            finally:
                cookies.cleanup()

# ---------------------------------------------------------------- step 2: choose and download
vids = st.session_state.get("vids")
if vids:
    st.subheader(f"2. {st.session_state['channel']} – {len(vids)} videos (oldest first)")
    c1, c2 = st.columns(2)
    if c1.button("Select all"):
        st.session_state["pick"] = True
    if c2.button("Select none"):
        st.session_state["pick"] = False
    pick = st.session_state.get("pick", True)
    table = st.data_editor(
        [{"Download": pick, "#": v["n"], "Title": v["title"], "Link": v["url"]} for v in vids],
        column_config={"Download": st.column_config.CheckboxColumn(),
                       "Link": st.column_config.LinkColumn()},
        disabled=["#", "Title", "Link"], hide_index=True, use_container_width=True,
        key=f"table_{pick}")
    chosen = {vids[i]["id"] for i, row in enumerate(table) if row["Download"]}
    st.write(f"{len(chosen)} selected. About {len(chosen) * (pause + 5) // 60 + 1} minutes.")

    if st.button("3. Download transcripts", type="primary", disabled=not chosen):
        bar = st.progress(0.0, text="Starting ...")
        log_box = st.empty()
        lines = []

        def log(msg):
            lines.append(msg)
            log_box.code("\n".join(lines[-25:]))

        def progress(done, total, title):
            bar.progress(done / max(total, 1), text=f"{done}/{total} – {title}")

        try:
            out, results = core.run(st.session_state["url"], out_root, cookies, select_ids=chosen,
                                    pause=pause, log=log, progress=progress)
            st.session_state["zip"] = core.make_zip(out)
            st.session_state["out"] = out
        except Exception as ex:  # noqa: BLE001
            st.error(core.explain(ex))
        finally:
            cookies.cleanup()

# ---------------------------------------------------------------- step 4: zip
if st.session_state.get("zip"):
    st.subheader("4. Results")
    st.write(f"Folder: `{st.session_state['out']}`")
    with open(st.session_state["zip"], "rb") as fh:
        st.download_button("Download ZIP of all transcripts", fh,
                           file_name=os.path.basename(st.session_state["zip"]), mime="application/zip")
    st.caption("Running again skips videos that are already saved, so you can resume after an error.")
