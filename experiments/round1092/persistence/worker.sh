#!/bin/bash
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$1
while :;do
 free=$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)
 if [ "$free" -gt 16000 ];then break;fi
 sleep 10
done
for spec in "A 20 1.25 .05" "A 900 1.25 .05" "C 900 1.25 .05" "B 900 1.25 .05" "D 900 1.25 .05" "E 900 1.25 .05" "A 900 1 .05" "C 900 1 .05" "A 900 1.25 .025";do
 date
 echo "$2 $3 $spec"
 python3 -u run.py "$2" "$3" $spec
done
echo DONE
