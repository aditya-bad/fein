#!/bin/bash
# Model test (cloud-20261202-2250-5, approved by the user 03-Dec-2026): Hydrogen XHigh on the same inputs + prompts as the
# Neon High runs in ../promises-2026-11/run_all.sh (T1) and ../lenders-2026-11/run_lenders.sh (T2). Only --model differs.
# One agy run at a time; Gemini pool % (5-h, weekly) read with tools/agyq/quota.py right before and after each run.
# Work copies live in agy-work/model-test-hydrogen (agy sees only the one input file); outputs are copied back here.
set -u
MODEL="gemini-4-hydrogen-xhigh"
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"; OUT="$(cd "$(dirname "$0")" && pwd)"
WORK="$REPO/../agy-work/model-test-hydrogen"; LOG="$OUT/runs.tsv"
mkdir -p "$WORK/promises" "$WORK/lenders" "$OUT/promises" "$OUT/lenders"
[ -s "$LOG" ] || printf 'test\tjob\tmodel\tstart\tminutes\trc\tg5h_before\tg5h_after\tgwk_before\tgwk_after\tlines_or_parse\n' >"$LOG"

q() {  # prints "<5h%> <weekly%>" (remaining) for the Gemini pool
  timeout 120 python3 "$REPO/tools/agyq/quota.py" 2>/dev/null | awk '/^Gemini/ && /Five Hour/{f=$5} /^Gemini/ && /Weekly/{w=$4} END{gsub("%","",f);gsub("%","",w);print f" "w}'
}

run() {  # run <test> <job> <dir> <outfile> <prompt> <extra agy args...>
  local test=$1 job=$2 dir=$3 out=$4 P=$5; shift 5
  grep -q "^$test	$job	" "$LOG" && { echo "skip $job (done)"; return; }
  read -r f0 w0 < <(q); local t0; t0=$(date +%s); local st; st=$(date -Iseconds)
  ( cd "$dir" && timeout 1800 agy --sandbox --model "$MODEL" "$@" -p "$P" >"$out" 2>"${out%.*}.err" ); local rc=$?
  local mins; mins=$(awk -v s=$(( $(date +%s)-t0 )) 'BEGIN{printf "%.1f", s/60}')
  sleep 20; read -r f1 w1 < <(q)
  local res; if [ "$test" = T1 ]; then res="lines=$(grep -c '^{' "$out")"; else res=$(python3 -I -c "
import json,re,sys
t=open(sys.argv[1]).read(); m=re.search(r'\{.*\}',t,re.S)
try: j=json.loads(m.group(0)); open(sys.argv[2],'w').write(json.dumps(j,indent=1)); print('parse=ok')
except Exception as e: print('parse=FAIL')
" "$out" "${out%.raw.txt}.json"); fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$test" "$job" "$MODEL" "$st" "$mins" "$rc" "$f0" "$f1" "$w0" "$w1" "$res" | tee -a "$LOG"
}

# ---- T1: promises, 9 transcripts, prompt identical to ../promises-2026-11/run_all.sh
declare -A NAME=([INTELLECT]="Intellect Design Arena Ltd" [GREENLAM]="Greenlam Industries Ltd" [SUPRAJIT]="Suprajit Engineering Ltd")
for s in INTELLECT GREENLAM SUPRAJIT; do
  for src in "$OUT"/../promises-2026-11/$s/${s}_*.txt; do
    t=$(basename "$src"); d=$(echo "$t" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
    wd="$WORK/promises/${t%.txt}"; mkdir -p "$wd"; cp -p "$src" "$wd/"
    P="Read the file $t in this folder. It is the public transcript of ${NAME[$s]}'s earnings call held on $d.
List every forward-looking promise or target that MANAGEMENT made that is dated and measurable (a number, range or concrete milestone, plus a deadline or period). Skip analyst questions, generic hopes and history.
Output one JSON object per line (JSON Lines), nothing else, with keys: speaker, quote (exact words from the transcript, max 40 words), metric, target, deadline, specificity (precise|range|vague).
Do not modify any files. Do not access the internet."
    mkdir -p "$OUT/promises/$s"
    run T1 "${t%.txt}" "$wd" "$OUT/promises/$s/${t%.txt}.agy.jsonl" "$P"
  done
done

# ---- T2: lenders FY2016, 5 lenders, prompt identical to ../lenders-2026-11/run_lenders.sh
ALLOW='{"permissions":{"allow":["command(grep)"]}}'
for n in 500106_IFCI 532209_JKBANK 532652_KTKBANK 533519_LTFH 539874_UJJIVAN; do
  src=$(ls "$REPO"/../agy-work/lenders/$n/*_AnnualReport_FY2016.txt | head -1); fn=$(basename "$src")
  wd="$WORK/lenders/$n"; mkdir -p "$wd"; cp -p "$src" "$wd/"
  P="The file $fn in this folder is a public FY2015-16 (year ending 31-Mar-2016) annual report of an Indian lender ($n). Page breaks are marked '=== PAGE n ==='.
Extract these values AS AT 31 March 2016 (standalone unless only consolidated is given), each with the PAGE number and a short verbatim snippet:
gnpa_pct (gross NPA % of gross advances), nnpa_pct (net NPA %), crar_pct (capital adequacy ratio), tier1_pct (Tier-1 %, or CET1 % if given; say which), credit_cost_pct (provisions for NPAs/loan losses as % of average or closing advances; give the raw provision and advances numbers you used), alm_liab_lt1y (borrowings + deposits maturing within 1 year, from the maturity pattern / ALM table, with unit), alm_liquid_lt1y (cash + liquid investments + advances maturing within 1 year if that is what the table gives; say what you used), cp_share_pct (commercial paper as % of total borrowings; give CP and total borrowings), top20_conc_pct (top-20 borrowers' exposure % or top-20 depositors' % of deposits; say which), restructured_pct (standard restructured advances % of advances).
If a value is not in the document write \"not in document\". Do not compute anything the document does not support; show the numbers for every computed ratio.
To search you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs, e.g. grep -n -i -m 30 'restructured' $fn. Otherwise use your file-reading tool.
Do not access the internet. Do not modify files. Output ONLY one JSON object: {\"lender\": \"$n\", \"fields\": {<name>: {\"value\": ..., \"unit\": ..., \"page\": n, \"snippet\": \"...\", \"note\": \"...\"}}, \"notes\": \"...\"}."
  run T2 "$n" "$wd" "$OUT/lenders/$n.raw.txt" "$P" --print-timeout 28m --settings "$ALLOW"
done
echo MODEL_TEST_DONE
