#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c freeze.sha256
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
for file in dispersion direct generic resonance;do
 "$py" -B "$file.py" >"$file.log"
 tail -3 "$file.log"
done
"$py" -B summary.py >summary.log
cat summary.log
