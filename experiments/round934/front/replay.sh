set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for p in more moments tail acoustic symmetry edge checks massive impact
do
 ../../round408/clocks/.venv/bin/python "$p.py" >"$p.txt"
done
