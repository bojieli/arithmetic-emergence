#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=$1 OPENBLAS_NUM_THREADS=1
mode=$2;dr=$3;dt=$4
while :;do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 5
done
out=${mode}_${dr}_$dt
python3 init.py tour "$mode" .04 "$dr" 240 1|./move .04 "$dr" "$dt" 240 2>"$out.log"|python3 reduce.py .04 240 >"$out.tmp"
test "$(wc -l <"$out.tmp")" = 241
mv "$out.tmp" "$out.txt"
echo DONE
