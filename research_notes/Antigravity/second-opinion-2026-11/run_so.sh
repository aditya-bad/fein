#!/bin/bash
# Waits for the promise job to finish, then gives agy ONLY the files in each company folder.
ALLOW='{"permissions":{"allow":["command(grep)"]}}'
W="$(cd "$(dirname "$0")" && pwd)"; WAITFILE="$1"
while ! grep -q ALL_DONE "$WAITFILE" 2>/dev/null; do sleep 30; done
declare -A NAME=([HARSHA]="Harsha Engineers International Ltd" [SHK]="S H Kelkar and Company Ltd")
for s in HARSHA SHK; do
  cd "$W/$s" || continue
  [ -s second_opinion.md ] && continue
  P="The files in this folder are ${NAME[$s]}'s FY26 annual report (${s}_AnnualReport_FY26.txt) and its last 4 earnings-call transcripts (${s}_concall_*.txt), all public documents from NSE. Page breaks are marked '=== PAGE n ==='.
Acting as a skeptical long-term investor, read these documents and write: (1) the 5 most important facts about this business, (2) the 3 biggest risks, including anything management avoids saying, (3) what would have to be true for the stock to triple in 5 years, and how likely that is (a probability), (4) red flags in governance, related parties or accounting. Quote the page/section for every claim (file name + PAGE number). Say \"not in the documents\" rather than guessing.
Use only these files. Do not access the internet. To search the large annual report you may run grep, but only as ONE plain command with no pipes (|), no redirects (>), no && or ;, and no other programs: e.g. grep -n -i -m 40 'related party' ${s}_AnnualReport_FY26.txt. Otherwise use your file-reading tool. Write your answer to second_opinion.md in this folder; change no other file."
  t0=$(date +%s)
  timeout 2400 agy --sandbox --model gemini-4-neon-high --mode accept-edits --print-timeout 38m --settings "$ALLOW" -p "$P" > agy_stdout.md 2> agy_stderr.txt
  echo "$s rc=$? $(( $(date +%s)-t0 ))s answer=$(wc -w < second_opinion.md 2>/dev/null || echo 0)w"
done
echo SO_DONE
