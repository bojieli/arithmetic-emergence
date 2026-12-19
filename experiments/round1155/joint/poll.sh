#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while :; do
 out=$(mier-connect ssh cloudml3 -- 'cd /dev/shm/r1155; date; for tag in axial rest;do echo "$tag $(tail -1 "$tag.log")";done; nvidia-smi -i 1,6 --query-gpu=index,memory.used,utilization.gpu --format=csv; ls *.bin 2>/dev/null|wc -l') || { sleep 45;continue; }
 echo "$out" |tee -a monitor.log
 if test "$(echo "$out"|tail -1)" = 2;then bash fetch.sh;break;fi
 sleep 90
done
