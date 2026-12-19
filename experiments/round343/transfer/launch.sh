#!/bin/bash
set -euo pipefail
cd /tmp/arith306/energy/transfer
limit=1797229080
/usr/local/cuda/bin/nvcc -arch=sm_90 -O3 -std=c++17 transfer.cu -o trial -lcufft
while [[ ! -f ../cancel/device7.done ]]; do
    [[ $(date -u +%s) -lt $limit ]] || exit 9
    sleep 5
done
export CUDA_VISIBLE_DEVICES=7
date -u
for k in 0 1 2 3 4 5 6 7 8 9;do
    if [[ -f "raw$k.txt" ]]; then continue;fi
    [[ $(date -u +%s) -lt $limit ]] || exit 9
    sed -n "$((4*k+1)),$((4*k+4))p" inputs.txt | ./trial "$limit" > "raw$k.part"
    mv "raw$k.part" "raw$k.txt"
    echo "completed $k $(date -u)"
done
touch done
