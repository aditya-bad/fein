"""Lender blow-ups vs annual-report signals. Pre-registration: research_notes/Backtests/lender_ar_signals_prereg.md (29-Nov-2026).
Run from repo root:  python3 research_notes/Backtests/lender_ar_signals_outputs/lender_ar_signals.py
Inputs: agy extractions (research_notes/Antigravity/queue/lenders-full-*/extract.json, combined by tools/agyq/lenders_full.py),
outcomes + L58 controls (lender_blowup_signals_outputs/flags.csv), permanent outcome (base_rates_lenders_india_outputs/panel.csv).
Model code = L54/L58 (blowup_model.fit_logit L2 prior_var=1, predict clipped 0.02-0.60, auc). Research, not SEBI advice.

Missing-data rule (NOT in the prereg; stated before running, reported as a deviation):
  primary: a signal whose inputs are missing = 0, plus ONE indicator MISS = 1 if any AR signal input is missing for that row;
  banks' CP share is structurally 0 (banks fund via CDs, not CP) and is not counted as missing;
  top-20 concentration uses borrowers' share of advances/exposure only (a depositors'-share value counts as missing);
  sensitivity: complete-case (rows with MISS = 0), no MISS term.
Adoption reading: Brier < 0.271 (prereg class rate) in BOTH held-out cohorts, mean within-cohort AUC >= 0.65, and an AR signal is
adoptable only if its coefficient is > 0 in both leave-one-cohort-out fits; verdict 'adopted' needs >= 1 such signal."""
import csv, json, math, os, random, re, sys
sys.path.insert(0, 'tools/backtests/blowup_model')
import blowup_model as BM

BT = 'research_notes/Backtests/'
OUT = BT + 'lender_ar_signals_outputs/'
Q = 'research_notes/Antigravity/queue/'
FLAGS = BT + 'lender_blowup_signals_outputs/flags.csv'
PANEL = BT + 'base_rates_lenders_india_outputs/panel.csv'
AR = ['GNPA', 'LOWCAP', 'ALMGAP', 'CPHEAVY', 'CONC20']
CTRL = ['THINCAP', 'WHOLESALE']
CLASS_RATE = 0.271
UNIT = [('crore', 1e7), ('cr', 1e7), ('lakh', 1e5), ('lac', 1e5), ('million', 1e6), ('mn', 1e6), ('thousand', 1e3), ('000', 1e3)]


def load_extract(path):
    t = open(path).read()
    try:
        return json.loads(t), ''
    except json.JSONDecodeError:  # one file (GIC HF FY2018) has an invalid backslash escape inside a quoted OCR snippet
        return json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', t)), 'repaired invalid escape'


def num(v):
    if v is None: return None
    if isinstance(v, (int, float)): return float(v)
    s = str(v).replace(',', '')
    if 'not in document' in s.lower(): return None
    m = re.search(r'-?\d+(\.\d+)?', s)
    return float(m.group(0)) if m else None


def scale(u):
    u = (u or '').lower()
    for k, f in UNIT:
        if k in u: return f
    return 1.0


def ar_signals(fl, kind):
    g = lambda k: fl.get(k) or {}
    gn, crar, t1 = num(g('gnpa_pct').get('value')), num(g('crar_pct').get('value')), num(g('tier1_pct').get('value'))
    la, aa = num(g('alm_liab_lt1y').get('value')), num(g('alm_assets_lt1y').get('value'))
    alm = None
    if la is not None and aa is not None and aa > 0:
        alm = (la * scale(g('alm_liab_lt1y').get('unit'))) / (aa * scale(g('alm_assets_lt1y').get('unit') or g('alm_liab_lt1y').get('unit')))
    cp = num(g('cp_share_pct').get('value'))
    if kind == 'bank' and cp is None: cp = 0.0                        # structural: banks do not issue CP
    tc = g('top20_conc_pct'); txt = (str(tc.get('note', '')) + ' ' + str(tc.get('snippet', ''))).lower()
    top = num(tc.get('value'))
    if top is not None and 'borrower' not in txt and 'exposure' not in txt and 'advance' not in txt: top = None  # depositors only
    cap = t1 if kind == 'bank' else crar
    raw = dict(gnpa=gn, cap=cap, alm_ratio=alm, cp=cp, top20=top)
    S = dict(GNPA=gn is not None and gn >= (5 if kind == 'bank' else 4),
             LOWCAP=cap is not None and cap < (9 if kind == 'bank' else 17),
             ALMGAP=alm is not None and alm > 1.3,
             CPHEAVY=cp is not None and cp >= 15,
             CONC20=top is not None and top >= 25)
    known = dict(GNPA=gn is not None, LOWCAP=cap is not None, ALMGAP=alm is not None, CPHEAVY=cp is not None, CONC20=top is not None)
    return {k: int(v) for k, v in S.items()}, raw, known


def brier(p, y): return sum((a - b) ** 2 for a, b in zip(p, y)) / len(y)
def auc(p, y): return BM.auc(p, y, [1.0] * len(y)) if 0 < sum(y) < len(y) else None
def fit(rows, feats): return BM.fit_logit([[1.0] + [r['x'][k] for k in feats] for r in rows], [r['y'] for r in rows], [1.0] * len(rows))
def pred(beta, rows, feats): return BM.predict(beta, [[1.0] + [r['x'][k] for k in feats] for r in rows])


def loco(rows, feats):
    res, pooled = {}, dict(y=[], M=[], Btr=[])
    for c in ('FY2016', 'FY2018'):
        tr = [r for r in rows if r['c'] != c]; te = [r for r in rows if r['c'] == c]
        beta = fit(tr, feats); p = pred(beta, te, feats); y = [r['y'] for r in te]
        btr = sum(r['y'] for r in tr) / len(tr)
        res[c] = dict(n=len(te), events=sum(y), realised=round(sum(y) / len(y), 4),
                      coef_fit_on_other=dict(zip(['const'] + feats, [round(b, 3) for b in beta])),
                      brier_model=round(brier(p, y), 4), brier_class_0271=round(brier([CLASS_RATE] * len(y), y), 4),
                      brier_train_rate=round(brier([btr] * len(y), y), 4), mean_pred=round(sum(p) / len(p), 4),
                      auc_within=(round(auc(p, y), 3) if auc(p, y) is not None else None))
        pooled['y'] += y; pooled['M'] += p; pooled['Btr'] += [btr] * len(y)
    return res, pooled


def boot(rows, feats, draws=1000, seed=20261204):
    rnd = random.Random(seed); comps = sorted({r['comp'] for r in rows}); by = {}
    for r in rows: by.setdefault(r['comp'], []).append(r)
    d = dict(d16=[], d18=[], auc_mean=[])
    for _ in range(draws):
        s = [r for c in (rnd.choice(comps) for _ in comps) for r in by[c]]
        if any(not (0 < sum(r['y'] for r in s if r['c'] == c) < sum(1 for r in s if r['c'] == c)) for c in ('FY2016', 'FY2018')):
            continue
        res, _ = loco(s, feats)
        d['d16'].append(res['FY2016']['brier_model'] - res['FY2016']['brier_class_0271'])
        d['d18'].append(res['FY2018']['brier_model'] - res['FY2018']['brier_class_0271'])
        d['auc_mean'].append((res['FY2016']['auc_within'] + res['FY2018']['auc_within']) / 2)
    ci = lambda v: [round(sorted(v)[int(0.025 * len(v))], 4), round(sorted(v)[int(0.975 * len(v))], 4)]
    return dict(brier_diff_FY2016_ci95=ci(d['d16']), brier_diff_FY2018_ci95=ci(d['d18']), mean_auc_ci95=ci(d['auc_mean']),
                draws_used=len(d['d16']))


def evaluate(rows, feats, label, do_boot=True):
    res, P = loco(rows, feats)
    aucs = [res[c]['auc_within'] for c in res]
    stable = {k: (res['FY2016']['coef_fit_on_other'][k] > 0 and res['FY2018']['coef_fit_on_other'][k] > 0) for k in feats}
    flip = {k: (res['FY2016']['coef_fit_on_other'][k] > 0) != (res['FY2018']['coef_fit_on_other'][k] > 0) for k in feats}
    R = dict(label=label, n=len(rows), events=sum(r['y'] for r in rows), feats=feats, loco=res,
             pooled=dict(brier_model=round(brier(P['M'], P['y']), 4), brier_class_0271=round(brier([CLASS_RATE] * len(P['y']), P['y']), 4),
                         auc_pooled=round(auc(P['M'], P['y']), 3)),
             mean_within_auc=round(sum(aucs) / 2, 3), positive_in_both_fits=stable, sign_flips=flip,
             full_fit=dict(zip(['const'] + feats, [round(b, 3) for b in fit(rows, feats)])))
    a = all(res[c]['brier_model'] < res[c]['brier_class_0271'] for c in res)
    b = R['mean_within_auc'] >= 0.65
    adoptable = [k for k in AR if k in feats and stable[k]]
    R['rule'] = dict(brier_beats_0271_both=a, mean_within_auc_ge_065=b, ar_signals_sign_stable_positive=adoptable,
                     adopted=bool(a and b and adoptable))
    if do_boot: R['bootstrap'] = boot(rows, feats)
    return R


def main():
    perm_of = {}
    for r in csv.DictReader(open(PANEL)):
        r5 = BM.f(r['r5']); perm_of[(r['key'], r['snap'])] = int(r['o_fail'] == '1' and (r5 is None or r5 <= 0.5))
    rows, out = [], []
    for f in csv.DictReader(open(FLAGS)):
        code = f['key'][4:]; jid = 'lenders-full-%s-%s' % (code, f['snap'].lower()); p = Q + jid + '/extract.json'
        status, fl = 'no extract', {}
        if os.path.exists(p):
            j, note = load_extract(p); fl = j.get('fields', {}); status = 'ok' + (' (' + note + ')' if note else '')
        S, raw, known = ar_signals(fl, f['kind'])
        miss = int(not all(known.values()))
        x = dict(S, THINCAP=int(f['THINCAP']), WHOLESALE=int(f['WHOLESALE']), MISS=miss)
        y = int(f['o_fail'] == '1'); perm = perm_of[(f['key'], f['snap'])]
        rows.append(dict(c=f['snap'], y=y, perm=perm, x=x, comp=f['key'], kind=f['kind'], miss=miss, known=known))
        out.append(dict(key=f['key'], name=f['name'], kind=f['kind'], snap=f['snap'], extract=status, o_fail=y, perm=perm,
                        **{k: ('' if v is None else round(v, 4)) for k, v in raw.items()}, **x,
                        missing_fields=';'.join(k for k, v in known.items() if not v)))
    with open(OUT + 'signals.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    R = dict(prereg='research_notes/Backtests/lender_ar_signals_prereg.md', n=len(rows), events=sum(r['y'] for r in rows),
             perm_events=sum(r['perm'] for r in rows))
    R['coverage_signal_known'] = {k: sum(r['known'][k] for r in rows) for k in AR}
    R['rows_complete'] = sum(1 - r['miss'] for r in rows)
    uni = {}
    for k in AR + CTRL + ['MISS']:
        on = [r for r in rows if r['x'][k]]; off = [r for r in rows if not r['x'][k]]
        uni[k] = dict(n_on=len(on), rate_on=round(sum(r['y'] for r in on) / len(on), 3) if on else None,
                      rate_off=round(sum(r['y'] for r in off) / len(off), 3) if off else None,
                      perm_on=round(sum(r['perm'] for r in on) / len(on), 3) if on else None,
                      perm_off=round(sum(r['perm'] for r in off) / len(off), 3) if off else None,
                      by_cohort={c: dict(on=[sum(1 for r in on if r['c'] == c), sum(r['y'] for r in on if r['c'] == c)],
                                         off=[sum(1 for r in off if r['c'] == c), sum(r['y'] for r in off if r['c'] == c)])
                                 for c in ('FY2016', 'FY2018')})
    R['univariate'] = uni
    F = AR + CTRL
    R['primary'] = evaluate(rows, F + ['MISS'], 'primary: 5-yr blow-up, AR+controls+MISS, missing->0')
    cc = [r for r in rows if not r['miss']]
    R['sens_complete_case'] = evaluate(cc, F, 'sensitivity: complete-case, 5-yr blow-up')
    rp = [dict(r, y=r['perm']) for r in rows]
    R['secondary_permanent'] = evaluate(rp, F + ['MISS'], 'secondary: permanent blow-up (r5<=0.5), missing->0')
    R['secondary_permanent_complete_case'] = evaluate([r for r in rp if not r['miss']], F, 'secondary, complete-case', do_boot=False)
    R['reference_controls_only'] = evaluate(rows, CTRL, 'reference: L58 controls only (THINCAP+WHOLESALE)', do_boot=False)
    R['verdict'] = 'adopted as lender card floor' if R['primary']['rule']['adopted'] else 'not adopted'
    json.dump(R, open(OUT + 'results.json', 'w'), indent=1)
    s = []
    for key in ('primary', 'sens_complete_case', 'secondary_permanent', 'secondary_permanent_complete_case', 'reference_controls_only'):
        e = R[key]
        for c in ('FY2016', 'FY2018'):
            l = e['loco'][c]
            s.append(dict(run=key, held_out=c, n=l['n'], events=l['events'], brier_model=l['brier_model'],
                          brier_class_0271=l['brier_class_0271'], brier_train_rate=l['brier_train_rate'], auc_within=l['auc_within'],
                          mean_within_auc=e['mean_within_auc'], adopted_by_rule=e['rule']['adopted']))
    with open(OUT + 'summary.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(s[0])); w.writeheader(); w.writerows(s)
    print(json.dumps({k: R[k] for k in ('n', 'events', 'perm_events', 'coverage_signal_known', 'rows_complete', 'verdict')}, indent=1))
    for x in s: print(x)
    for key in ('primary', 'sens_complete_case', 'secondary_permanent'):
        print(key, R[key]['rule'], R[key].get('bootstrap'), R[key]['sign_flips'])


if __name__ == '__main__':
    main()
