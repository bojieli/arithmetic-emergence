#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while true;do
 if bash status.sh >status.now && [[ $(wc -l <status.now) = *2 ]];then
  cat status.now|tee -a monitor.log
  if grep -q 'failed' status.now;then exit 1;fi
  if [[ $(grep -c 'done 914856416' status.now) -eq 2 ]];then break;fi
 fi
 sleep 60
done
bash fetch.sh
bash replay.sh
