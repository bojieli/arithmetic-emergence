#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - protocol.md overtone.cu lane.sh plan preflight.sh frozen.sha256 | mier-connect ssh cloudml -- 'set -eu;mkdir /dev/shm/r1165;cd /dev/shm/r1165;export TMPDIR=$PWD;tar xf -;bash preflight.sh 0;bash preflight.sh 1;sha256sum -c frozen.sha256;test ! -e pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 overtone.cu -o overtone;while read gpu tag args;do nohup bash lane.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>pids;done <plan;cat pids'
