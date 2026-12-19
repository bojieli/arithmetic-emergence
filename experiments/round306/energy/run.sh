#!/bin/bash
set -euo pipefail
cd /tmp/arith306/energy
export PATH=/usr/local/cuda/bin:$PATH
limit=1797229080
while [[ ! -f ../long/g6.done || ! -f ../long/g7.done ]]; do
  [[ $(date -u +%s) -lt $limit ]] || exit 9
  sleep 2
done
date -u
/usr/local/cuda/bin/nvcc -arch=sm_90 -O3 -std=c++17 triad.cu -o trial -lcufft
launch_device() {
  local d=$1
  for j in 0 1 2 3; do
    [[ $(date -u +%s) -lt $limit ]] || break
    local name=g${d}_${j}
    if [[ -f $name.txt ]]; then continue;fi
    echo "$name starting $(date -u)"
    sed -n "$((1+j))p" inputs$d.txt | CUDA_VISIBLE_DEVICES=$d ./trial $limit > "$name.part"
    mv "$name.part" "$name.txt"
    echo "$name finished $(date -u)"
  done
  touch device$d.done
}
launch_device 6 &
p6=$!
launch_device 7 &
p7=$!
wait $p6
wait $p7
