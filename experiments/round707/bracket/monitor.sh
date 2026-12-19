#!/bin/bash
set -eu
while true;do
 t=$(date '+%F %T')
 echo "$t"
 bash status.sh >now.log 2>&1
 cat now.log
 if [ "$(grep -c '118400000 .*\.raw' now.log || true)" -eq 8 ];then
  bash fetch.sh 2>fetch.log && python compact.py | tee results.txt
  exit
 fi
 sleep 45
done
