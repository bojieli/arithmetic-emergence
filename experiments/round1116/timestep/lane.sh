#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES="$1"
tag=$2
shift 2
test ! -e "$tag.bin"
test "$(df -Pk . | awk 'END{print $4}')" -gt 5000000
test "$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.free --format=csv,noheader,nounits)" -gt 10000
date
echo "GPU $CUDA_VISIBLE_DEVICES" "$@"
./harmonic "$@" > "$tag.tmp"
mv "$tag.tmp" "$tag.bin"
date
