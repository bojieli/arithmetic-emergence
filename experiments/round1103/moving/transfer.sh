#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
shasum -a 256 transfer.md transfer.cu more lane3.sh >transfer.sha256
COPYFILE_DISABLE=1 tar cf - transfer.md transfer.cu more lane3.sh transfer.sha256 | mier-connect ssh cloudml2 -- 'set -eu;cd /tmp/r1103;tar xf -;sha256sum -c transfer.sha256;test ! -e more.pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 transfer.cu -o transfer;while read gpu tag args;do nohup bash lane3.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>more.pids;done <more;cat more.pids'
