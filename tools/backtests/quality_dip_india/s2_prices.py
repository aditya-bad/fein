#!/usr/bin/env python3
"""Quality-dip India, step 2: Yahoo v8 daily prices (split-adjusted close + split events) for every symbol in
sample.txt and ^CRSLDX (Nifty 500). Reuses the PEAD v1 cache (same Yahoo query, 2015-01 onward) where present,
else fetches 2015-01-01 -> now. >= 1.1 s between Yahoo calls. UA 'Mozilla/5.0', no cookies.
Usage: python3 s2_prices.py WORKDIR PEAD_V1_PRICES_DIR"""
import json, os, shutil, sys, time, urllib.error, urllib.parse, urllib.request
W, V1 = sys.argv[1], sys.argv[2]
P = os.path.join(W, "prices"); os.makedirs(P, exist_ok=True)
syms = open(os.path.join(W, "sample.txt")).read().split()
def fetch(t):
    u = ("https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(t) +
         "?period1=1420070400&period2=1795000000&interval=1d&events=split")
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code == 404: return {"missing": True}
            time.sleep(5 * 2 ** i)
        except Exception:
            time.sleep(5 * 2 ** i)
    return None
n_reuse = n_fetch = 0
for s in ["^CRSLDX"] + syms:
    fn = os.path.join(P, s + ".json")
    if os.path.exists(fn): continue
    src = os.path.join(V1, s + ".json")
    if os.path.exists(src):
        shutil.copy(src, fn); n_reuse += 1; continue
    t0 = time.time()
    j = fetch(s if s.startswith("^") else s + ".NS")
    if j is not None: json.dump(j, open(fn, "w")); n_fetch += 1
    time.sleep(max(0, 1.1 - (time.time() - t0)))
print("done; reused", n_reuse, "fetched", n_fetch, flush=True)
