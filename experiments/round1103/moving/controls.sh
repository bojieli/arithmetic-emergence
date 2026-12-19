#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
shasum -a 256 follow.md follow hold.sh control.cu lane2.sh >follow.sha256
COPYFILE_DISABLE=1 tar cf - follow.md follow hold.sh control.cu lane2.sh follow.sha256 | mier-connect ssh cloudml2 -- 'set -eu;cd /tmp/r1103;tar xf -;sha256sum -c follow.sha256;test ! -e follow.pids;df -h .;nvidia-smi --query-gpu=index,memory.free --format=csv;/usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -O3 control.cu -o control;while read gpu tag args;do parent=$(cat pids extra.pids|grep "^$gpu "|tail -1|cut -d" " -f3);nohup bash hold.sh "$gpu" "$parent" "$tag" $args </dev/null >"$tag.log" 2>&1 & echo "$gpu $tag $!" >>follow.pids;done <follow;cat follow.pids'
