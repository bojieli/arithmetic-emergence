#!/bin/bash
set -euo pipefail
cd /tmp/arith306/energy/alias
limit=1797229080
/usr/local/cuda/bin/nvcc -arch=sm_90 -O3 -std=c++17 alias.cu -o trial -lcufft
while [[ ! -f ../transfer/done ]]; do
    [[ $(date -u +%s) -lt $limit ]] || exit 9
    sleep 5
done
export CUDA_VISIBLE_DEVICES=7
date -u
for k in 0 1 2 3 4 5 6 7;do
    if [[ -f "raw$k.txt" ]]; then continue;fi
    [[ $(date -u +%s) -lt $limit ]] || exit 9
    sed -n "$((8*k+1)),$((8*k+8))p" inputs.txt | ./trial "$limit" > "raw$k.part"
    mv "raw$k.part" "raw$k.txt"
    echo "completed $k $(date -u)"
done
touch done
