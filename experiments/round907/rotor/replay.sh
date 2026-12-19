set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
sh init.sh
for p in aligned bound deep bulk finite verify
do
 ../../round408/clocks/.venv/bin/python "$p.py" > "$p.txt"
done
