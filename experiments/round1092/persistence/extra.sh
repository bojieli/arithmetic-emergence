#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=$1
while [ -e /proc/$2 ] && [ "$(readlink /proc/$2/cwd || true)" = "$(pwd -P)" ];do sleep 8;done
grep -q DONE gpu$1.log
while :;do
 free=$(nvidia-smi -i "$1" --query-gpu=memory.free --format=csv,noheader,nounits)
 if [ "$free" -gt 16000 ];then break;fi
 sleep 10
done
for spec in "D 900 1 .05" "D 900 1.25 .025";do
 date
 echo "$3 $4 $spec"
 python3 -u run.py "$3" "$4" $spec
done
echo DONE
