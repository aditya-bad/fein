"""Promise-credibility split-half test, exactly as pre-registered in
research_notes/Backtests/promise_credibility_prereg.md (commit 6a747e1).
Run from repo root: python3 -I research_notes/Backtests/promise_credibility_outputs/promise_credibility.py
"""
import csv, datetime as dt, glob, json, math, os, random, re, sys, urllib.request, urllib.parse
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = os.path.dirname(os.path.abspath(__file__))
RESOLVED = {'delivered', 'partly', 'missed', 'moved-goalpost', 'withdrawn', 'silently-dropped'}
SPEAKER_BUG = {'INTELLECT', 'RATEGAIN', 'SFL'}
GROUP = {'revenue_growth': 'revenue', 'order_inflow': 'revenue', 'order_book': 'revenue', 'deal_wins': 'revenue',
         'margin': 'margin', 'capacity_commissioning': 'dates', 'capex': 'dates', 'new_product': 'dates',
         'approval_regulatory': 'dates', 'm&a': 'dates', 'customer_win': 'dates',
         'debt_reduction': 'balance_sheet', 'working_capital': 'balance_sheet'}
JKP_GROUP = {'debt': 'balance_sheet', 'capital_allocation': 'balance_sheet', 'margins': 'margin', 'costs': 'margin',
             'earnings': 'margin', 'revenue': 'revenue', 'volume': 'revenue', 'packaging_business': 'revenue',
             'capacity': 'dates', 'capex': 'dates', 'pulp_integration': 'dates', 'acquisition_integration': 'dates'}
SEED = 20261204
FIVE = {'revenue', 'margin', 'dates', 'balance_sheet', 'other'}


def norm_group(g):
    # DEVIATION 1 (see test.md): memdb category_group holds raw categories for KEC/KPIL/US-AOS; map them into the five groups.
    if g in FIVE:
        return g
    if g == 'capacity':
        return 'dates'
    return GROUP.get(g, 'other')
B = 10000


def iso(s):
    if s and re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(s).strip()):
        return dt.date.fromisoformat(str(s).strip())
    return None


def load_rows():
    rows = []
    # memdb promise records: merge versions per id in file order
    recs = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'memory', 'store', 'promise', '*.jsonl'))):
        for line in open(f):
            r = json.loads(line)
            cur = recs.setdefault(r['id'], {'data': {}})
            d = r.get('data') or {}
            cur.update({k: v for k, v in r.items() if k != 'data'})
            cur['data'].update(d)
    for rid, r in recs.items():
        d = r['data']
        sym = (r.get('tickers') or [None])[0]
        rows.append(dict(src='memdb', sym=sym, id=rid, said_on=iso(d.get('said_on')), deadline_raw=d.get('deadline'),
                         status=(d.get('status') or '').strip(), group=norm_group(d.get('category_group') or d.get('category')),
                         quote=d.get('quote', ''), evidence=d.get('evidence', ''), target=d.get('target', '')))
    for p in json.load(open(os.path.join(ROOT, 'research_notes', 'Promise tracker pilot', 'forward_test_2026-11-c2', 'past_c2.json'))):
        rows.append(dict(src='cohort2', sym=p['sym'], id=p['id'], said_on=iso(p['said_on']), deadline_raw=p.get('deadline'),
                         status=p['status'], group=GROUP.get(p['category'], 'other'), quote=p.get('title', ''),
                         evidence=p.get('evidence', ''), target=p.get('target', '')))
    for p in csv.DictReader(open(os.path.join(ROOT, 'research_notes', 'Deep dives', 'JKPAPER_promises', 'promises.csv'))):
        rows.append(dict(src='jkpaper_hand', sym='JKPAPER', id=p['id'], said_on=iso(p['date']), deadline_raw=p['deadline'],
                         status=p['score'].strip(), group=JKP_GROUP.get(p['category'], 'other'), quote=p['quote'],
                         evidence=p['outcome'], target=p['target']))
    out = []
    for r in rows:
        if r['status'] not in RESOLVED or r['said_on'] is None or not r['sym']:
            continue
        dl = iso(r['deadline_raw'])
        r['deadline_rt'] = dl if dl else r['said_on'] + dt.timedelta(days=365)
        r['y'] = 1.0 if r['status'] == 'delivered' else 0.0
        r['y_half'] = 1.0 if r['status'] == 'delivered' else (0.5 if r['status'] == 'partly' else 0.0)
        out.append(r)
    return out


def split(rows_sym):
    rows_sym = sorted(rows_sym, key=lambda r: r['said_on'])
    n = len(rows_sym)
    need = max(10, math.ceil(n / 2))
    for d in sorted({r['said_on'] for r in rows_sym}):
        if sum(r['said_on'] <= d for r in rows_sym) >= need:
            cred = [r for r in rows_sym if r['said_on'] <= d]
            test = [r for r in rows_sym if r['said_on'] > d]
            return d, cred, test
    return None, rows_sym, []


def rankdata(a):
    a = np.asarray(a, dtype=float); order = np.argsort(a, kind='mergesort'); r = np.empty(len(a))
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and a[order[j + 1]] == a[order[i]]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
    return r


def spearman(x, y):
    rx, ry = rankdata(x), rankdata(y)
    if np.std(rx) == 0 or np.std(ry) == 0:
        return None
    return float(np.corrcoef(rx, ry)[0, 1])


def boot_rho(x, y, rng):
    x, y = np.asarray(x), np.asarray(y)
    n = len(x); vals = []; skipped = 0
    for _ in range(B):
        i = rng.integers(0, n, n)
        v = spearman(x[i], y[i])
        if v is None or np.isnan(v):
            skipped += 1; continue
        vals.append(v)
    return (float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5)), skipped)


def terciles(comp, key):
    k = len(comp) // 3
    order = sorted(comp, key=lambda c: (-c[key], -c['n_cred'], c['sym']))
    return order[:k], order[-k:] if k else []


def tercile_diff(top, bot, okey, rng):
    t = np.array([c[okey] for c in top]); b = np.array([c[okey] for c in bot])
    diff = float(t.mean() - b.mean())
    ds = [t[rng.integers(0, len(t), len(t))].mean() - b[rng.integers(0, len(b), len(b))].mean() for _ in range(B)]
    return diff, float(np.percentile(ds, 2.5)), float(np.percentile(ds, 97.5))


def analyse(comp, xkey, okey, label, rng):
    comp = [c for c in comp if c.get(okey) is not None and c.get(xkey) is not None]
    if len(comp) < 3:
        return dict(label=label, n=len(comp), note='too few')
    x = [c[xkey] for c in comp]; y = [c[okey] for c in comp]
    rho = spearman(x, y); lo, hi, sk = boot_rho(x, y, rng)
    top, bot = terciles(comp, xkey)
    d, dlo, dhi = tercile_diff(top, bot, okey, rng)
    return dict(label=label, n=len(comp), rho=rho, rho_ci=[lo, hi], boot_skipped=sk, top=[c['sym'] for c in top],
                bottom=[c['sym'] for c in bot], tercile_diff=d, tercile_ci=[dlo, dhi])


def yahoo(sym, start, end):
    p1 = int(dt.datetime.combine(start, dt.time()).timestamp()); p2 = int(dt.datetime.combine(end, dt.time()).timestamp()) + 86400
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(sym)}?period1={p1}&period2={p2}&interval=1d&events=div%7Csplit"
    d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}), timeout=30))
    res = d['chart']['result'][0]
    ts = [(dt.datetime.fromtimestamp(t, dt.timezone.utc) + dt.timedelta(hours=5, minutes=30)).date() for t in res['timestamp']]
    adj = (res['indicators'].get('adjclose') or [{}])[0].get('adjclose') or res['indicators']['quote'][0]['close']
    return [(a, b) for a, b in zip(ts, adj) if b is not None]


def ret(series, start_after, end_on):
    s = [v for d, v in series if d > start_after]
    e = [(d, v) for d, v in series if d <= end_on]
    if not s or not e:
        return None
    first = next((d, v) for d, v in series if d > start_after)
    return e[-1][1] / first[1] - 1, first[0], e[-1][0]


def main():
    rows = load_rows()
    syms = sorted({r['sym'] for r in rows})
    comps = []
    for s in syms:
        rs = [r for r in rows if r['sym'] == s]
        c_date, cred, test = split(rs)
        comps.append(dict(sym=s, src=rs[0]['src'], N=len(rs), cutoff=c_date, cred_rows=cred, test_rows=test,
                          n_cred=len(cred), n_test=len(test),
                          include=(len(cred) >= 10 and len(test) >= 5), speaker_bug=s in SPEAKER_BUG))
    def rate(rs, k='y'):
        return sum(r[k] for r in rs) / len(rs) if rs else None
    for c in comps:
        c['cred'] = rate(c['cred_rows']); c['test'] = rate(c['test_rows'])
        c['cred_half'] = rate(c['cred_rows'], 'y_half'); c['test_half'] = rate(c['test_rows'], 'y_half')
        fin = [r for r in c['test_rows'] if r['group'] in ('revenue', 'margin')]
        c['n_test_fin'] = len(fin); c['test_fin'] = rate(fin) if len(fin) >= 3 else None
        rt = [r for r in c['cred_rows'] if r['deadline_rt'] <= c['cutoff']] if c['cutoff'] else []
        c['n_cred_rt'] = len(rt); c['cred_rt'] = rate(rt) if len(rt) >= 8 else None
    primary = [c for c in comps if c['include'] and not c['speaker_bug']]
    with_bug = [c for c in comps if c['include']]
    # mix adjustment: leave-one-company-out group rates from credibility sets of the primary sample
    for c in with_bug:
        others = [r for o in primary if o['sym'] != c['sym'] for r in o['cred_rows']]
        g = {}
        for grp in {r['group'] for r in others}:
            rr = [r['y'] for r in others if r['group'] == grp]; g[grp] = sum(rr) / len(rr)
        allrate = sum(r['y'] for r in others) / len(others)
        exp = lambda r: g.get(r['group'], allrate)
        c['cred_mix'] = sum(r['y'] - exp(r) for r in c['cred_rows']) / c['n_cred']
        c['test_mix'] = sum(r['y'] - exp(r) for r in c['test_rows']) / c['n_test']
    # returns (b), India only
    bench_cache = None
    for c in primary:
        c['xret'] = None
        if c['sym'].startswith('US-') or c['cred_rt'] is None:
            continue
        end = c['cutoff'] + dt.timedelta(days=365)
        if end > dt.date(2026, 12, 3):
            c['ret_note'] = 'window ends after 2026-12-03'; continue
        try:
            st = yahoo(c['sym'] + '.NS', c['cutoff'] - dt.timedelta(days=10), end + dt.timedelta(days=5))
            bn = yahoo('^CRSLDX', c['cutoff'] - dt.timedelta(days=10), end + dt.timedelta(days=5))
            rs_, d0, d1 = ret(st, c['cutoff'], end); rb, b0, b1 = ret(bn, c['cutoff'], end)
            c['ret'] = rs_; c['bench'] = rb; c['xret'] = rs_ - rb; c['ret_window'] = f'{d0}..{d1}'
        except Exception as e:  # noqa
            c['ret_note'] = f'price fetch failed: {e}'
    rng = np.random.default_rng(SEED)
    res = {
        'primary_a_strict': analyse(primary, 'cred', 'test', '(a) next-period delivery, strict', rng),
        'a_partly_half': analyse(primary, 'cred_half', 'test_half', '(a) partly=0.5', rng),
        'a1_financial': analyse(primary, 'cred', 'test_fin', "(a') revenue+margin test promises", rng),
        'a2_mix_adjusted': analyse(primary, 'cred_mix', 'test_mix', "(a'') mix-adjusted", rng),
        'b_excess_return': analyse(primary, 'cred_rt', 'xret', '(b) 12m excess return vs Nifty 500 (real-time cred)', rng),
        'sens_with_speaker_bug': analyse(with_bug, 'cred', 'test', '(a) strict incl. INTELLECT/RATEGAIN/SFL', rng),
    }
    top, bot = terciles(primary, 'cred')
    pool = lambda cs: (sum(r['y'] for c in cs for r in c['test_rows']), sum(c['n_test'] for c in cs))
    res['pooled_test_top'] = pool(top); res['pooled_test_bottom'] = pool(bot)
    a = res['primary_a_strict']
    res['verdict'] = 'ADOPT' if (a.get('rho') is not None and a['rho'] >= 0.30 and a['rho_ci'][0] > 0 and a['tercile_diff'] > 0) else 'NOT ADOPTED'
    # outputs
    cols = ['sym', 'src', 'N', 'cutoff', 'n_cred', 'n_test', 'include', 'speaker_bug', 'cred', 'test', 'cred_half', 'test_half',
            'n_test_fin', 'test_fin', 'cred_mix', 'test_mix', 'n_cred_rt', 'cred_rt', 'ret', 'bench', 'xret', 'ret_window', 'ret_note']
    with open(os.path.join(OUT, 'companies.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader()
        for c in comps:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in c.items() if k in cols})
    with open(os.path.join(OUT, 'promises_used.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['sym', 'src', 'id', 'said_on', 'deadline_raw', 'status', 'y', 'group', 'set'])
        for c in with_bug:
            for side, rs in (('cred', c['cred_rows']), ('test', c['test_rows'])):
                for r in rs:
                    w.writerow([c['sym'], r['src'], r['id'], r['said_on'], r['deadline_raw'], r['status'], r['y'], r['group'], side])
    # hand-check sample (prereg s5)
    pooled = sorted([r for c in primary for r in c['cred_rows'] + c['test_rows']], key=lambda r: (r['sym'], r['id']))
    samp = random.Random(SEED).sample(pooled, 10)
    with open(os.path.join(OUT, 'handcheck_sample.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['sym', 'id', 'said_on', 'status', 'quote', 'target', 'evidence'])
        for r in samp:
            w.writerow([r['sym'], r['id'], r['said_on'], r['status'], r['quote'], r['target'], r['evidence']])
    res['n_companies_primary'] = len(primary); res['n_promises_primary'] = sum(c['N'] for c in primary)
    res['n_cred_promises'] = sum(c['n_cred'] for c in primary); res['n_test_promises'] = sum(c['n_test'] for c in primary)
    json.dump(res, open(os.path.join(OUT, 'results.json'), 'w'), indent=1, default=str)
    print(json.dumps(res, indent=1, default=str))
    for c in comps:
        if c['include']:
            print(c['sym'], c['cutoff'], c['n_cred'], c['n_test'], round(c['cred'], 3), round(c['test'], 3), c.get('xret'), c.get('ret_note'))


if __name__ == '__main__':
    main()
