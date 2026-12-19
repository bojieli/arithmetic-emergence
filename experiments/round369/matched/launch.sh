#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=7
limit=1797229080
group=$1
if [[ "$group" == "pilot" ]];then
 /usr/local/cuda/bin/nvcc -O3 -std=c++17 -arch=sm_90 motion.cu -o motion
 while [[ ! -f ../phasebudget/done ]];do
   (( $(date +%s)<limit )) || exit 9
   sleep 3
 done
fi
while read -r job args;do
 if [[ -f "$job.dat" ]];then continue;fi
 sec=$((limit-$(date +%s)))
 if ((sec<20));then exit 9;fi
 echo "start $job $(date -u)"
 timeout "$sec" ./motion $args > "$job.part" </dev/null
 mv "$job.part" "$job.dat"
 echo "end $job $(date -u)"
done < "${group}_jobs.txt"
touch "${group}.done"
