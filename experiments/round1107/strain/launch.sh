#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md strain.cu lane.sh plan extra.sh frozen.sha256 | mier-connect ssh cloudml2 -- 'set -eu;mkdir /tmp/r1107;cd /tmp/r1107;tar xf -;sha256sum -c frozen.sha256;test ! -e pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 strain.cu -o strain;while read gpu tag args;do parent=$(grep "^$gpu " /tmp/r1103/more.pids|cut -d" " -f3);nohup bash extra.sh "$gpu" "$parent" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>pids;done <plan;cat pids'
