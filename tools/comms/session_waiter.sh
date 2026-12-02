#!/usr/bin/env bash
# Claude Code hook (SessionStart + Stop, asyncRewake): waits in the background until the fein-mailbox timer lists a cloud->pi
# message this waiter has not announced yet, then exits 2 so Claude Code wakes the session. Re-armed at every Stop, so a
# session always has one waiter. Only one waiter runs at a time (pidfile). Reads files only: no git, no network, no model calls.
set -u
DATA="${FEIN_DATA:-$HOME/fein-data}"; PEND="$DATA/mailbox_pending.txt"; SEEN="$DATA/mailbox_announced.txt"
PIDF="$DATA/mailbox_waiter.pid"
cat >/dev/null 2>&1 || true                      # drain the hook's JSON on stdin
if [ -f "$PIDF" ] && kill -0 "$(cat "$PIDF" 2>/dev/null)" 2>/dev/null; then exit 0; fi   # one already watching
echo $$ >"$PIDF"; trap 'rm -f "$PIDF"' EXIT
touch "$SEEN"
while true; do
  new=""
  if [ -s "$PEND" ]; then
    while read -r _ id; do
      [ -n "$id" ] && ! grep -qxF "$id" "$SEEN" && new="$new $id"
    done <"$PEND"
  fi
  if [ -n "$new" ]; then
    for id in $new; do echo "$id" >>"$SEEN"; done
    msg="[FEIN mailbox] New cloud->pi message(s):$new. Pull, ack, do, reply, done, sync (tools/comms/comms.py)."
    echo "$msg"; echo "$msg" >&2
    exit 2
  fi
  sleep 20
done
