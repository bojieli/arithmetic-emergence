#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
pids=''
for channel in query volume local stable;do
 bash "$channel.sh" 2>"$channel.fetch.log" &
 pids="$pids $!"
done
for i in $pids;do wait "$i";done
bash replay.sh >replayed.txt
python verify.py "$@" |tee verified.txt
