#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while :; do
 out=$(mier-connect ssh cloudml2 -- 'cd /dev/shm/r1194; date; tail -1 axial.log; nvidia-smi -i 0 --query-gpu=index,memory.used,utilization.gpu --format=csv; if test -f axial.bin;then echo complete;else echo active;fi') || { sleep 30;continue; }
 echo "$out" |tee -a monitor.log
 if test "$(echo "$out"|tail -1)" = complete;then bash fetch.sh cloudml2 axial; bash path.sh k1 cloudml2 r1194 axial; bash replay.sh >replay.log; break;fi
 sleep 60
done
