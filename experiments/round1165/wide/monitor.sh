#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for n in {1..70};do
 date
 if mier-connect ssh cloudml -- 'cd /dev/shm/r1165;tail -n1 *.log;test -e rest.bin && test -e wide.bin';then
  bash fetch.sh >fetch.log 2>&1
  ../../round408/clocks/.venv/bin/python3 compare.py >results.log
  head -n14 results.log
  exit
 fi
 sleep 120
done
