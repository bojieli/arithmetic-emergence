#!/bin/bash
set -eu
cd "$(dirname "$0")"
host=${1:-cloudml4}
while true;do
 date
 mier-connect ssh "$host" -- 'cd /public-tools/r714;cat pids;ls -l *.raw;tail -2 runner.log' >now.log 2>&1 || true
 cat now.log
 if [ "$(grep -c '118400000 .*\.raw' now.log || true)" -eq 3 ];then
  bash fetch.sh "$host"
  bash replay.sh
  exit
 fi
 sleep 30
done
