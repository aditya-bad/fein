#!/usr/bin/env python3
"""Terminal version of the YouTube transcript downloader.

Examples:
  python cli.py                                   # asks for the link and cookie choice
  python cli.py --url "https://www.youtube.com/@capitalgrowthjt"
  python cli.py --url "<channel>" --list          # only show the video list
  python cli.py --url "<channel>" --only 3-10,15  # download some videos (numbers from --list)
  python cli.py --url "<channel>" --cookies-from-browser firefox
  python cli.py --url "<channel>" --cookies cookies.txt --zip
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core  # noqa: E402


def parse_only(spec, vids):
    want = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            want.update(range(int(a), int(b) + 1))
        elif part:
            want.add(int(part))
    return {v["id"] for v in vids if v["n"] in want}


def ask_cookies():
    print("\nCookies (only needed if YouTube says 'Sign in to confirm you're not a bot'):")
    print("  1) none   2) read from my browser   3) cookies.txt file   4) paste cookies.txt text")
    c = input("Choose 1-4 [1]: ").strip() or "1"
    if c == "2":
        b = input(f"Browser {core.BROWSERS} [chrome]: ").strip() or "chrome"
        return core.Cookies("browser", browser=b)
    if c == "3":
        return core.Cookies("file", path=input("Path to cookies.txt: ").strip().strip('"'))
    if c == "4":
        print("Paste the whole cookies.txt, then type END on its own line:")
        buf = []
        for line in sys.stdin:
            if line.strip() == "END":
                break
            buf.append(line.rstrip("\n"))
        text = "\n".join(buf)
        err = core.check_cookie_text(text)
        if err:
            sys.exit("Cookie problem: " + err)
        return core.Cookies("paste", text=text)
    return core.Cookies()


def main():
    ap = argparse.ArgumentParser(description="Download English YouTube transcripts to Markdown.")
    ap.add_argument("--url", help="channel, playlist or video link")
    ap.add_argument("--out", default="transcripts", help="output folder (default: ./transcripts)")
    ap.add_argument("--list", action="store_true", help="only list the videos, download nothing")
    ap.add_argument("--only", help="video numbers to download, e.g. 1-5,9 (default: all)")
    ap.add_argument("--pause", type=int, default=20, help="seconds between videos (default 20)")
    ap.add_argument("--cookies", help="path to a Netscape cookies.txt file")
    ap.add_argument("--cookies-from-browser", choices=core.BROWSERS,
                    help="read cookies from this browser (close it first)")
    ap.add_argument("--zip", action="store_true", help="make a .zip of the results at the end")
    a = ap.parse_args()

    url = a.url or input("Paste the YouTube channel / playlist / video link: ").strip()
    if a.cookies:
        cookies = core.Cookies("file", path=a.cookies)
    elif a.cookies_from_browser:
        cookies = core.Cookies("browser", browser=a.cookies_from_browser)
    elif a.url:
        cookies = core.Cookies()
    else:
        cookies = ask_cookies()

    try:
        print("Listing videos ...")
        channel, vids = core.list_videos(url, cookies)
        print(f"\n{channel}: {len(vids)} videos (oldest first)\n")
        for v in vids:
            print(f"  {v['n']:03d}  {v['title']}  {v['url']}")
        if a.list:
            return
        only = a.only
        if only is None and not a.url:
            only = input("\nDownload which? 'all' or numbers like 1-5,9 [all]: ").strip()
        select = None if not only or only.lower() == "all" else parse_only(only, vids)
        out, results = core.run(url, a.out, cookies, select_ids=select, pause=a.pause)
        if a.zip or (not a.url and input("Make a zip? [Y/n]: ").strip().lower() != "n"):
            print("ZIP:", core.make_zip(out))
    except KeyboardInterrupt:
        print("\nStopped. Run the same command again to continue - saved videos are skipped.")
    except Exception as ex:  # noqa: BLE001
        sys.exit("ERROR: " + core.explain(ex))
    finally:
        cookies.cleanup()


if __name__ == "__main__":
    main()
