#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=7
limit=1797229080
for exe in single double;do
 flags=
 if [[ "$exe" == double ]];then flags=-DFP64;fi
 /usr/local/cuda/bin/nvcc -std=c++17 -arch=sm_90 -O3 $flags motion.cu -o "$exe"
done
while read -r job exe args;do
 if [[ -f "$job.dat" ]];then continue;fi
 sec=$((limit-$(date +%s)))
 if ((sec<20));then exit 9;fi
 echo "start $job $(date -u)"
 timeout "$sec" "./$exe" $args > "$job.part" </dev/null
 mv "$job.part" "$job.dat"
 echo "end $job $(date -u)"
done < jobs.txt
touch done
