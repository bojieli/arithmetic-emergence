set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
for x in flow score check cluster
do
 "$py" "$x.py" > "$x.txt"
done
