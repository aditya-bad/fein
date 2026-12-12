#!/usr/bin/env python3
"""Compare a yt-dlp transcript.md with a manual paste from YouTube's 'Show transcript' panel.
Usage: python3 compare.py <transcript.md> <manual.md>"""
import difflib
import re
import sys

NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def body(path, manual):
    t = open(path, encoding="utf-8").read()
    t = t.split("\n---\n", 1)[1] if manual and "\n---\n" in t else t.split("## Transcript", 1)[-1]
    lines = []
    for l in t.splitlines():
        if manual:
            if l.startswith("Chapter ") or l.strip() == "Sync to video time":
                continue
            # "1:081 minute, 8 seconds" / "0:1010 seconds" / "10:0110 minutes, 1 second" prefixes
            l = re.sub(r"^\d+:\d{2}(?:\d+ (?:minutes?|seconds?|hours?)(?:, \d+ (?:minutes?|seconds?))*)", "", l)
        else:
            l = re.sub(r"^\[\d+:\d{2}(?::\d{2})?\]\s*", "", l)
        lines.append(l)
    return " ".join(lines)


def words(t):
    t = re.sub(r"\[(?:music|applause|laughter)\]", " ", t.lower())
    t = t.replace("&", " and ")
    t = re.sub(r"(?<=\d),(?=\d)", "", t)
    t = re.sub(r"[^\w%$.'\s]|(?<!\d)\.|\.(?!\d)", " ", t)
    return t.split()


a, b = words(body(sys.argv[1], False)), words(body(sys.argv[2], True))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
same = sum(bl.size for bl in sm.get_matching_blocks())
print(f"yt-dlp words: {len(a)}   manual words: {len(b)}   matching: {same}")
print(f"match vs manual: {same / len(b):.2%}   match vs yt-dlp: {same / len(a):.2%}")
na, nb = NUM.findall(" ".join(a)), NUM.findall(" ".join(b))
print(f"numbers: yt-dlp {len(na)}, manual {len(nb)}, identical sequence: {na == nb}")
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != "equal":
        print(f"  {op:8s} yt-dlp: {' '.join(a[i1:i2])[:90]!r}  |  manual: {' '.join(b[j1:j2])[:90]!r}")
