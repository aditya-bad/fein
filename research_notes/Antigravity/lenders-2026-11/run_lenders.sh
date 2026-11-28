#!/bin/bash
# One agy run per lender folder; agy sees only that lender's FY2016 annual report text. Blind: no outcomes given.
W="$(cd "$(dirname "$0")" && pwd)"
ALLOW='{"permissions":{"allow":["command(grep)"]}}'
for d in "$W"/*/; do
  d=${d%/}; n=$(basename "$d"); f=$(ls "$d"/*_AnnualReport_FY2016.txt 2>/dev/null | head -1); [ -f "$f" ] || continue
  [ -s "$d/extract2.json" ] && continue
  cd "$d" || continue
  fn=$(basename "$f")
  P="The file $fn in this folder is a public FY2015-16 (year ending 31-Mar-2016) annual report of an Indian lender ($n). Page breaks are marked '=== PAGE n ==='.
Extract these values AS AT 31 March 2016 (standalone unless only consolidated is given), each with the PAGE number and a short verbatim snippet:
gnpa_pct (gross NPA % of gross advances), nnpa_pct (net NPA %), crar_pct (capital adequacy ratio), tier1_pct (Tier-1 %, or CET1 % if given; say which), credit_cost_pct (provisions for NPAs/loan losses as % of average or closing advances; give the raw provision and advances numbers you used), alm_liab_lt1y (borrowings + deposits maturing within 1 year, from the maturity pattern / ALM table, with unit), alm_liquid_lt1y (cash + liquid investments + advances maturing within 1 year if that is what the table gives; say what you used), cp_share_pct (commercial paper as % of total borrowings; give CP and total borrowings), top20_conc_pct (top-20 borrowers' exposure % or top-20 depositors' % of deposits; say which), restructured_pct (standard restructured advances % of advances).
If a value is not in the document write \"not in document\". Do not compute anything the document does not support; show the numbers for every computed ratio.
To search you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 30 'restructured' $fn. Otherwise use your file-reading tool.
Do not access the internet. Do not modify files. Output ONLY one JSON object: {\"lender\": \"$n\", \"fields\": {<name>: {\"value\": ..., \"unit\": ..., \"page\": n, \"snippet\": \"...\", \"note\": \"...\"}}, \"notes\": \"...\"}."
  t0=$(date +%s)
  timeout 1800 agy --sandbox --model gemini-4-neon-high --print-timeout 28m --settings "$ALLOW" -p "$P" > "$d/extract2.raw.txt" 2> "$d/agy_stderr2.txt"
  python3 -I -c "
import json,re,sys
t=open(sys.argv[1]).read(); m=re.search(r'\{.*\}',t,re.S)
try: j=json.loads(m.group(0)); open(sys.argv[2],'w').write(json.dumps(j,indent=1)); print('ok')
except Exception as e: print('PARSE_FAIL',e)
" "$d/extract2.raw.txt" "$d/extract2.json" | sed "s#^#$n rc=$? $(( $(date +%s)-t0 ))s #"
done
echo AGY_LENDERS_DONE
