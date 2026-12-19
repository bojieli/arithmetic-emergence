set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for item in experiment invisible transitive verify; do
  ${PYTHON:-../../round408/clocks/.venv/bin/python} "$item.py" >"$item.txt"
done
