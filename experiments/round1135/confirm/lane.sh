#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES=$1 OPENBLAS_NUM_THREADS=1
tag=$2
shift 2
test ! -e "$tag.bin"
test "$(df -Pk . | awk 'END{print $4}')" -gt 3000000
test "$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 15000
date
prog=transfer; if test "$tag" = tilt3;then prog=tilt;fi;./$prog "$@" > "$tag.tmp"
mv "$tag.tmp" "$tag.bin"
grep " $tag " plan > "$tag.plan"
python3 -B reduce.py "$tag.plan"
date
