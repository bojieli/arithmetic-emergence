set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
"$py" align.py 8 16 320 >paths8.txt
"$py" score.py 8 data8.txt >score8.txt
for s in local barrier exact oblique
do
    "$py" "$s.py" >"$s.txt"
done
