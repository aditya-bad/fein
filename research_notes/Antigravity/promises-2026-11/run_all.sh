#!/bin/bash
# Runs agy once per transcript; same instruction as the SKIPPER test (research_notes/Promise tracker pilot/antigravity_test_2026-11-28/agy_prompt.txt)
W="$(cd "$(dirname "$0")" && pwd)"
declare -A NAME=([INTELLECT]="Intellect Design Arena Ltd" [GREENLAM]="Greenlam Industries Ltd" [SUPRAJIT]="Suprajit Engineering Ltd")
for s in INTELLECT GREENLAM SUPRAJIT; do
  cd "$W/$s" || continue
  for t in ${s}_*.txt; do
    [ -s "${t%.txt}.agy.jsonl" ] && continue
    d=$(echo "$t" | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
    P="Read the file $t in this folder. It is the public transcript of ${NAME[$s]}'s earnings call held on $d.
List every forward-looking promise or target that MANAGEMENT made that is dated and measurable (a number, range or concrete milestone, plus a deadline or period). Skip analyst questions, generic hopes and history.
Output one JSON object per line (JSON Lines), nothing else, with keys: speaker, quote (exact words from the transcript, max 40 words), metric, target, deadline, specificity (precise|range|vague).
Do not modify any files. Do not access the internet."
    t0=$(date +%s)
    timeout 900 agy --sandbox -p "$P" > "${t%.txt}.agy.jsonl" 2> "${t%.txt}.agy.err"
    echo "$s $t rc=$? $(( $(date +%s)-t0 ))s lines=$(grep -c '^{' "${t%.txt}.agy.jsonl")"
  done
done
echo ALL_DONE
