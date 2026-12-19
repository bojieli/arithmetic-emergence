#!/bin/bash
set -euo pipefail
export CUDA_VISIBLE_DEVICES="$1"
tag=$2
shift 2
test ! -e "$tag.bin"
test ! -e "$tag.tmp"
bash preflight.sh "$CUDA_VISIBLE_DEVICES"
echo "GPU $CUDA_VISIBLE_DEVICES" "$@"
./evolve "$@" > "$tag.tmp"
test "$(stat -c %s "$tag.tmp")" = 630315296
mv "$tag.tmp" "$tag.bin"
date
