#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=$1 OPENBLAS_NUM_THREADS=1
law=$2;mode=$3;g=$4
while :; do
 used=$(nvidia-smi -i "$1" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 5
done
for h in .04;do
 dt=.02;test "$h" != .02 || dt=.01
 name=${law}_${mode}_${g}_${h}
 python3 init.py "$law" "$mode" "$h" 2 240 1 "$g"|./move "$h" 2 "$dt" 240 2>"$name.log"|python3 reduce.py "$h" 240 "$mode" >"$name.tmp"
 test "$(wc -l <"$name.tmp")" = 241
 mv "$name.tmp" "$name.txt"
done
echo DONE
