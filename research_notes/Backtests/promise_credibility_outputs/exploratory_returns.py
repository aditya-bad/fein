"""EXPLORATORY (not pre-registered; DEVIATION 3 in promise_credibility_test.md). The prereg's (b) left only 2 companies with
>= 8 promises due by the cutoff, so (b) could not run. This prints 12-m excess returns after C_i for all India companies in the
primary sample against the full-hindsight credibility (look-ahead!). No decision weight.
Run: python3 -I research_notes/Backtests/promise_credibility_outputs/exploratory_returns.py"""
import csv, datetime as dt, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from promise_credibility import yahoo, ret, spearman, OUT

rows = [r for r in csv.DictReader(open(os.path.join(OUT, 'companies.csv')))
        if r['include'] == 'True' and r['speaker_bug'] == 'False' and not r['sym'].startswith('US-')]
out = []
for r in rows:
    c = dt.date.fromisoformat(r['cutoff']); end = c + dt.timedelta(days=365)
    st = yahoo(r['sym'] + '.NS', c - dt.timedelta(days=10), end + dt.timedelta(days=5))
    bn = yahoo('^CRSLDX', c - dt.timedelta(days=10), end + dt.timedelta(days=5))
    a, d0, d1 = ret(st, c, end); b, _, _ = ret(bn, c, end)
    out.append(dict(sym=r['sym'], cutoff=r['cutoff'], cred=float(r['cred']), test=float(r['test']), ret=round(a, 4),
                    nifty500=round(b, 4), xret=round(a - b, 4), window=f'{d0}..{d1}'))
with open(os.path.join(OUT, 'exploratory_returns.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
for o in out:
    print(o)
print('spearman(cred, xret) =', round(spearman([o['cred'] for o in out], [o['xret'] for o in out]), 3), 'n =', len(out))
print('spearman(test delivery, xret) =', round(spearman([o['test'] for o in out], [o['xret'] for o in out]), 3))
