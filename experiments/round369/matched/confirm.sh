#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=7
limit=1797229080
[[ -f pilot.done ]] || exit 7
/usr/local/cuda/bin/nvcc -O3 -arch=sm_90 -std=c++17 diag.cu -o confirm
while read -r job args;do
 if [[ -f "$job.dat" ]];then continue;fi
 sec=$((limit-$(date +%s)))
 if ((sec<20));then exit 9;fi
 echo "start $job $(date -u)"
 timeout "$sec" ./confirm $args 1 "$job.bin" > "$job.part" </dev/null
 mv "$job.part" "$job.dat"
 echo "end $job $(date -u)"
done < confirm_jobs.txt
touch confirm.done
