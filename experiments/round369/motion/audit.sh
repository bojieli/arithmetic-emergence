#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=7
limit=1797229080
while [[ ! -f done ]];do
 (( $(date +%s)<limit )) || exit 9
 sleep 2
done
for R in 16 20;do
 if [[ "$R" == 16 ]];then N=230;W=20;else N=280;W=25;fi
 sec=$((limit-$(date +%s)))
 if ((sec<10));then exit 9;fi
 timeout "$sec" ./single "$N" "$R" .25 20 2 1 0 1 1 .5 "$W" 0 0 1 > "replay$R.dat"
done
touch audit.done
