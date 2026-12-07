#!/usr/bin/env python3
"""Fill bse_mf_pct/match/note in hand_check_rows.csv from BSE's own SHP filings (Pi, 07-Dec-2026, cloud-20261207-2146-3). Run: python3 -I <this>. Downloads cached in ~/fein-data/shp_check."""
import sys,re,csv,os
sys.path.insert(0,'/home/aditya/Desktop/money/fein/tools'); import bse_fetch as b, nse_fetch as n
S=os.path.expanduser('~/fein-data/shp_check'); os.makedirs(S, exist_ok=True)
CODE={'SUNTV':'532733','CROMPTON':'539876','BBOX':'500463','CUMMINSIND':'500480'}
QN={'03':'March','06':'June','09':'September','12':'December'}
def mfpct(path):
    t=open(path,errors='replace').read()
    m=re.search(r'ShareholdingAsAPercentageOfTotalNumberOfShares contextRef="MutualFunds[^"]*?_ContextI"[^>]*>([\d.]+)',t)
    if not m: m=re.search(r'ShareholdingAsAPercentageOfTotalNumberOfShares contextRef="MutualFunds[^"]*"[^>]*>([\d.]+)',t)
    if m: return m.group(1)
    import html as H
    x=H.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>','|',t))); x=re.sub(r'(\|\s*)+','|',x)
    m=re.search(r'Institutions \(Domestic\)\|\(a\)\|Mutual Funds\|\d+\|\d+\|\d+\|([\d.]+)\|%',x)
    return m.group(1) if m else None
listing={}
p='/home/aditya/Desktop/money/fein/research_notes/Backtests/mf_selling_outputs/hand_check_rows.csv'
rows=list(csv.DictReader(open(p)))
for r in rows:
    y,mo=r['quarter'][:4],r['quarter'][5:7]; q=f"{QN[mo]} {y}"
    if r['sym'] in CODE:
        c=CODE[r['sym']]
        if c not in listing: listing[c]=b.api("SHPQNewFormat/w", scripcode=c, qtrid="", Type="EQ")["Table"]
        fl=[x for x in listing[c] if x['qtr']==q]
        fl.sort(key=lambda x:x['qtrid'])
        f=fl[-1]; url='https://www.bseindia.com'+f['xbrlurl']
        out=os.path.join(S,os.path.basename(url)); b._curl(url,out=out,tries=3)
        v=mfpct(out); src=f"BSE filing {f['status']} {(f.get('filing_date_time') or f.get('revised_date_time') or '?')[:10]} {url} (data behind bseindia.com Table III page, qtrid {f['qtrid']:.2f}); {len(fl)} filing(s) for quarter"
        if len(fl)>1:
            vs=[]
            for g in fl[:-1]:
                u2='https://www.bseindia.com'+g['xbrlurl']; o2=os.path.join(S,os.path.basename(u2)); b._curl(u2,out=o2,tries=3); vs.append(f"{g['status']} {(g.get('filing_date_time') or g.get('revised_date_time') or '?')[:10]}={mfpct(o2)}")
            src+='; other: '+', '.join(vs)
    else:
        out=os.path.join(S,os.path.basename(r['xbrl'])); 
        if not os.path.exists(out): open(out,'wb').write(n._get(r['xbrl'],binary=True))
        v=mfpct(out); src=f"NSE-only listing (no BSE scrip): re-read NSE XBRL {r['xbrl']} directly (same source as ours: parse check only, not independent)"
        if v is None and 'MutualFund' not in open(out,errors='replace').read(): v='0 (no MF row in filing)'
    vv=float(v.split()[0]) if v else None
    r['bse_mf_pct']=v if v else 'not found'
    r['match']=('Y' if vv is not None and abs(vv-float(r['mf_pct_ours']))<=0.05 else 'N') if vv is not None else '?'
    r['note']=src
    print(r['sym'],r['quarter'],r['mf_pct_ours'],r['bse_mf_pct'],r['match'],flush=True)
w=csv.DictWriter(open(p,'w',newline=''),fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
