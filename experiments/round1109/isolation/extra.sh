#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - harmonic.md harmonic.cu lane2.sh more harmonic.sha256 | mier-connect ssh cloudml2 -- 'set -eu;cd /tmp/r1109;tar xf -;sha256sum -c harmonic.sha256;test ! -e extra.pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 harmonic.cu -o harmonic;while read gpu tag args;do nohup bash lane2.sh "$gpu" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>extra.pids;done <more;cat extra.pids'
