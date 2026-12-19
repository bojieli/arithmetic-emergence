#!/bin/bash
set -euo pipefail
cd /tmp/arith306/energy/cancel
export PATH=/usr/local/cuda/bin:$PATH
limit=1797229080
/usr/local/cuda/bin/nvcc -arch=sm_90 -O3 -std=c++17 triad.cu -o trial -lcufft
launch_device() {
  local d=$1
  local n=$2
  while [[ ! -f ../pairs/device$d.done ]]; do
    [[ $(date -u +%s) -lt $limit ]] || exit 9
    sleep 5
  done
  for j in 0 1 2 3; do
    [[ $(date -u +%s) -lt $limit ]] || break
    local name=n${n}_${j}
    if [[ -f $name.txt ]]; then continue;fi
    echo "$name starting $(date -u)"
    sed -n "$((1+j))p" inputs$n.txt | CUDA_VISIBLE_DEVICES=$d ./trial $limit > "$name.part"
    mv "$name.part" "$name.txt"
    echo "$name finished $(date -u)"
  done
  touch device$d.done
}
launch_device 6 48 &
p6=$!
launch_device 7 60 &
p7=$!
wait $p6
wait $p7
