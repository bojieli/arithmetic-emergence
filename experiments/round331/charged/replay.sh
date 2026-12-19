#!/bin/sh
set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c protocol.sha256
for m in pairs pole positive improve support normalize point;do
 python3 -B "$m.py" > "$m.txt"
done
shasum -a 256 -c outputs.sha256
