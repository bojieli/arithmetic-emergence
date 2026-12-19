set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
$py check.py >check.txt
$py exponential.py >exponential.txt
