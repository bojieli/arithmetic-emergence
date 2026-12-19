#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=7
limit=1797229080
/usr/local/cuda/bin/nvcc -std=c++17 -arch=sm_90 -O3 diag.cu -o diag
while [[ ! -f ../motion/audit.done ]]; do
 (( $(date +%s)<limit )) || exit 9
 sleep 2
done
while read -r job args;do
 if [[ -f "$job.dat" ]];then continue;fi
 sec=$((limit-$(date +%s)))
 if ((sec<20));then exit 9;fi
 echo "start $job $(date -u)"
 timeout "$sec" ./diag $args "$job.bin" > "$job.part" </dev/null
 mv "$job.part" "$job.dat"
 echo "end $job $(date -u)"
done < jobs.txt
touch done
