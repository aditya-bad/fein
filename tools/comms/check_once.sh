#!/usr/bin/env bash
# One-shot mailbox check for the systemd timer (fein-mailbox). Same logic as watch.sh, but runs once and exits.
#   tools/comms/check_once.sh pi
# Fetches the branch and lists messages on origin addressed to ME that have no .ack file yet.
# Writes them to $FEIN_DATA/mailbox_pending.txt (one "NEW <id>" line each; empty file = nothing pending) and appends
# first sightings to $FEIN_DATA/logs/mailbox.log. A Claude hook shows the pending file at every prompt / session start.
# Never changes the working tree, never commits, never runs anything from a message.
set -u
ME="${1:?usage: check_once.sh pi|cloud}"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; BR="${FEIN_BRANCH:-claude/focused-brahmagupta-g3hraq}"
DATA="${FEIN_DATA:-$HOME/fein-data}"; PEND="$DATA/mailbox_pending.txt"; LOG="$DATA/logs/mailbox.log"
mkdir -p "$DATA/logs"
if ! git -C "$ROOT" fetch -q --no-write-fetch-head origin "+refs/heads/$BR:refs/remotes/origin/$BR" 2>/dev/null; then
  echo "$(date -Iseconds) WARN fetch failed (offline?)" >>"$LOG"; exit 0   # keep the last pending list as is
fi
names="$(git -C "$ROOT" ls-tree --name-only "origin/$BR" comms/msgs/ 2>/dev/null | xargs -n1 basename 2>/dev/null)"
tmp="$(mktemp)"
for f in $(printf '%s\n' "$names" | grep -E '\.md$' | grep -vE '\.(ack|done)\.md$'); do
  id="${f%.md}"
  printf '%s\n' "$names" | grep -qx "$id.ack.md" && continue
  to="$(git -C "$ROOT" show "origin/$BR:comms/msgs/$f" 2>/dev/null | sed -n 's/^to: *//p' | head -1)"
  [ "$to" = "$ME" ] && echo "NEW $id" >>"$tmp"
done
while read -r line; do
  [ -n "$line" ] && ! grep -qxF "$line" "$PEND" 2>/dev/null && echo "$(date -Iseconds) $line" >>"$LOG"
done <"$tmp"
mv "$tmp" "$PEND"; chmod 600 "$PEND"
exit 0
