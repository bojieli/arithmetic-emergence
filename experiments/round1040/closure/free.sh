set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
for s in 1 -1;do
  "$py" setup.py 998 960 "$s" 1430 | ../../round996/neutral/solve 25 960 0 4 2>free"$s".log | "$py" reduce.py "$s"
done
