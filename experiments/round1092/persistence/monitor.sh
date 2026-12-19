#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="$PWD/../../round408/clocks/.venv/bin:$PATH" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
count=0
while :;do
 date
 if ! mier-connect ssh cloudml2 -- 'cd /public-tools/r1092 && ls -1 *_900_*.npz 2>/dev/null;tail -n 2 gpu*.log;df -h /dev/shm' >status.tmp;then sleep 20;continue;fi
 mv status.tmp now.log
 cat now.log
 next=$(grep -c '900_.*npz$' now.log || true)
 if [ "$next" -gt "$count" ];then
  if bash fetch.sh && python score.py >results.tmp;then mv results.tmp results.log;count=$next;fi
 fi
 if [ "$count" -ge 48 ];then break;fi
 sleep 25
done
