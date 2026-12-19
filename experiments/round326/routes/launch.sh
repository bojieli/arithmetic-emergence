#!/bin/bash
set -euo pipefail
cd /tmp/arith306/energy/routes
limit=1797229080
/usr/local/cuda/bin/nvcc -arch=sm_90 -O3 -std=c++17 routes.cu -o trial -lcufft
while [[ ! -f ../cancel/device6.done ]]; do
    [[ $(date -u +%s) -lt $limit ]] || exit 9
    sleep 5
done
export CUDA_VISIBLE_DEVICES=6
date -u
for k in 0 1 2 3;do
    if [[ -f "raw$k.txt" ]]; then continue;fi
    [[ $(date -u +%s) -lt $limit ]] || exit 9
    sed -n "$((20*k+1)),$((20*k+20))p" inputs.txt | ./trial "$limit" > "raw$k.part"
    mv "raw$k.part" "raw$k.txt"
    echo "completed $k $(date -u)"
done
touch done
