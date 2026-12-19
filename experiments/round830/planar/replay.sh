set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
"$py" grid.py 8 16 10 > paths8.txt
sh extended.sh
"$py" summary.py 6 8 10 > summary.txt
(cd long && ../../../round408/clocks/.venv/bin/python ../summary.py 8 >summary.txt)
"$py" checks.py >checks.txt
"$py" optimum.py >optimum.txt
