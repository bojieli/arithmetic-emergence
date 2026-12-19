#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
shasum -a 256 -c protocol.sha256
tmp=$(mktemp -d)
c++ -O3 -std=c++17 spatial.cpp -o "$tmp/spatial"
python3 acquire.py "$tmp/spatial" > direct.txt
unlink "$tmp/spatial"
c++ -O3 -std=c++17 spectral.cpp -o "$tmp/spectral"
python3 basis.py > "$tmp/basis"
"$tmp/spectral" < "$tmp/basis" > bank.txt
unlink "$tmp/basis";unlink "$tmp/spectral";rmdir "$tmp"
python3 infer.py > predictions.jsonl
python3 quality.py > quality.txt
python3 operational.py > operational.txt
python3 aperture.py > aperture.txt
./more.sh
python3 checks.py
