#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c followup.sha256
tmp=$(mktemp -d)
c++ -O3 -std=c++17 spatial.cpp -o "$tmp/spatial"
c++ -O3 -std=c++17 spectral.cpp -o "$tmp/spectral"
python3 offsets.py "$tmp/spatial" > offsets.txt
python3 mechanism.py "$tmp/spectral" > mechanism.txt
unlink "$tmp/spatial";unlink "$tmp/spectral";rmdir "$tmp"
