#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
while true;do
 if bash status.sh >status.now && [[ $(wc -l <status.now) = *1 ]];then
  cat status.now|tee -a monitor.log
  if grep -q 'failed' status.now;then exit 1;fi
  while read -r epoch host tag t state size mem utilization;do
   if [[ $state == done && $size == 630315296 && ! -e $tag.archive ]];then
    bash fetch.sh "$host" "$tag"
   fi
  done <status.now
  if [[ $(grep -c 'done 630315296' status.now) -eq 1 ]];then break;fi
 fi
 sleep 120
done
