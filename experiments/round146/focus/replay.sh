#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 bandwidth.py > bandwidth.json
for test in explore verify strict timing held centroid predict; do
 "./$test.sh"
done
python3 checks.py
