#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md overtone.cu lane.sh plan frozen.sha256 | mier-connect ssh cloudml2 -- 'set -eu;mkdir /dev/shm/r1140;cd /dev/shm/r1140;export TMPDIR=/dev/shm/r1140;tar xf -;sha256sum -c frozen.sha256;test ! -e pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 overtone.cu -o overtone;for g in 1 2 3;do test -z "$(nvidia-smi -i "$g" --query-compute-apps=pid --format=csv,noheader)"; test "$(nvidia-smi -i "$g" --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 100;done;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>pids;done <plan;cat pids'
