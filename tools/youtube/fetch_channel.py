#!/usr/bin/env python3
"""Thin wrapper kept for old notes. The real tool is tools/youtube/transcripts/ (see its RUNBOOK.md).

Usage: python3 tools/youtube/fetch_channel.py "<channel url>" "<output root folder>" [cookies.txt]
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "transcripts"))
import core  # noqa: E402

if __name__ == "__main__":
    ck = core.Cookies("file", path=sys.argv[3]) if len(sys.argv) > 3 else core.Cookies()
    try:
        core.run(sys.argv[1], sys.argv[2], ck)
    finally:
        ck.cleanup()
