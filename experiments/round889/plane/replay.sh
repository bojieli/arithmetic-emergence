set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
sh launch.sh
for p in score check certify rational
do
 ../../round408/clocks/.venv/bin/python "$p.py" > "$p.txt"
done
