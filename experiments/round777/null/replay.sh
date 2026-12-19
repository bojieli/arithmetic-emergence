set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for s in neutral cell bloch rays; do
  ../../round408/clocks/.venv/bin/python "$s.py" >"$s.txt"
done
