#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md transfer.cu lane.sh plan extra.sh frozen.sha256 | mier-connect ssh cloudml2 -- 'set -eu;mkdir /tmp/r1114;cd /tmp/r1114;tar xf -;sha256sum -c frozen.sha256;test ! -e pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 transfer.cu -o transfer;while read gpu tag args;do parent=$(grep -h "^$gpu " /tmp/r1109/pids /tmp/r1109/extra.pids|cut -d" " -f3);nohup bash extra.sh "$gpu" "$parent" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>pids;done <plan;cat pids'
