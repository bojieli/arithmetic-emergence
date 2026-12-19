#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md transfer.cu lane.sh plan frozen.sha256 | mier-connect ssh cloudml3 -- 'set -eu;mkdir /dev/shm/r1155;cd /dev/shm/r1155;tar xf -;sha256sum -c frozen.sha256;test ! -e pids;df -h .;nvidia-smi -i 1,6 --query-gpu=index,memory.free --format=csv;TMPDIR=. /usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 transfer.cu -o transfer;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>pids;done <plan;cat pids'
