"""Shared helpers for the US quality-dip back-test (prereg_v1). Standard library only.
SEC: same approach as tools/sec_fetch.py and solvency_us/common.py (generic UA from env SEC_UA, default
'fein-research admin@example.com'; >= 0.15 s between calls, about 6-7 req/s; back-off on 429/5xx).
Yahoo v8 chart: UA 'Mozilla/5.0', no cookies, >= 1.1 s between calls; a 429 means stop (we never work around blocks)."""
import gzip, json, os, time, urllib.error, urllib.parse, urllib.request

UA = os.environ.get("SEC_UA", "fein-research admin@example.com")
_last = {"sec": 0.0, "yh": 0.0}


class Blocked(Exception):
    pass


def _space(k, gap):
    w = gap - (time.time() - _last[k])
    if w > 0: time.sleep(w)
    _last[k] = time.time()


def sec_get(url, path=None, tries=5):
    """GET JSON from SEC; cache to path if given. None on 404. Raises Blocked on repeated 403/429."""
    if path and os.path.exists(path):
        return json.load(open(path))
    d, n429 = None, 0
    for i in range(tries):
        _space("sec", 0.15)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
                if r.headers.get("Content-Encoding") == "gzip": data = gzip.decompress(data)
            d = json.loads(data); break
        except urllib.error.HTTPError as e:
            if e.code == 404: d = None; break
            if e.code in (403, 429):
                n429 += 1
                if n429 >= 3: raise Blocked(f"SEC {e.code} on {url}")
            if i < tries - 1: time.sleep(2 ** i * 2); continue
            raise
        except Exception:
            if i < tries - 1: time.sleep(2 ** i); continue
            raise
    if path:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        json.dump(d, open(path, "w"))
    return d


P1, P2 = 1136073600, 1797000000   # 2006-01-01 .. late 2026


def yahoo(sym, path):
    """Daily split-adjusted closes + split events. Cached; {'missing': True, 'why': ..} on failure."""
    if os.path.exists(path):
        return json.load(open(path))
    url = ("https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.parse.quote(sym) +
           f"?period1={P1}&period2={P2}&interval=1d&events=split")
    res = {"missing": True, "why": "fail"}
    for i in range(4):
        _space("yh", 1.1)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
                j = json.load(r)
            res = j if (j.get("chart", {}).get("result") or [{}])[0].get("timestamp") else {"missing": True, "why": "no data"}
            break
        except urllib.error.HTTPError as e:
            if e.code == 404: res = {"missing": True, "why": "404"}; break
            if e.code == 429:
                if i >= 1: raise Blocked(f"Yahoo 429 on {sym}")
                time.sleep(60); continue
            res = {"missing": True, "why": f"http {e.code}"}; time.sleep(3)
        except Exception as e:
            res = {"missing": True, "why": str(e)[:80]}; time.sleep(3)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(res, open(path, "w"))
    return res
