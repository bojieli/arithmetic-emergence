set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
../../round408/clocks/.venv/bin/python -u model.py "$1" "$2" "${3:-5}" >"$1_$2.log"
