#!/usr/bin/env python3
"""Quality-dip v2: independent re-check of Stage A (shares no code with entries.py / stats.py).
Recomputes cohort means and t per rule x cell from the entries CSVs, and re-derives E2 / E4 entry dates from raw Yahoo files
for every 25th entered event.  Usage: python3 verify_stageA.py A_india.csv A_us.csv INDIA_WORKDIR US_WORKDIR"""
import csv, json, datetime as dt, statistics as st, math, sys
from collections import defaultdict
FN = {'india': sys.argv[1], 'us': sys.argv[2]}
W = {'india': sys.argv[3], 'us': sys.argv[4]}; SPL = {'india': '2022-01-01', 'us': '2019-01-01'}
for m in ('india', 'us'):
    rows = list(csv.DictReader(open(FN[m])))
    for per in ('train', 'test'):
        for rule in ('E0','E1','E2','E3','E4','E5'):
            g = defaultdict(list)
            for r in rows:
                if r['rule'] != rule or r['ex12'] == '': continue
                if (r['event_date'] < SPL[m]) != (per == 'train'): continue
                g[r['entry_date'][:7]].append(float(r['ex12']))
            mm = [sum(v)/len(v) for v in g.values()]
            mu = st.mean(mm); t = mu / (st.stdev(mm)/math.sqrt(len(mm)))
            print(m, per, rule, f'{mu:+.4f} t={t:+.2f} n_ev={sum(map(len,g.values()))} months={len(mm)}')
    # raw re-derivation of E2 / E4 trigger dates on 15 events
    def px(sym):
        r = json.load(open(f'{W[m]}/prices/{sym}.json'))['chart']['result'][0]
        out = []
        for ts, c in zip(r['timestamp'], r['indicators']['quote'][0]['close']):
            if c and c > 0:
                d = dt.date.fromtimestamp(ts)
                if not out or d > out[-1][0]: out.append((d, c))
        return out
    bad = 0; chk = 0
    for r in [r for r in rows if r['rule'] in ('E2', 'E4') and r['entered'] == 'True'][::25]:
        p = px(r['symbol']); ds = [x[0] for x in p]; cs = [x[1] for x in p]
        t = ds.index(dt.date.fromisoformat(r['event_date']))
        if r['rule'] == 'E2':
            k = next(j for j in range(t+1, t+253) if cs[j] > st.mean(cs[j-99:j+1]))
        else:
            k = next(j for j in range(t+1, t+253) if cs[j] >= 1.15*min(cs[t:j+1]))
        chk += 1; bad += str(ds[k+1]) != r['entry_date']
    print(m, 'E2/E4 entry dates re-derived', chk, 'mismatches', bad)
