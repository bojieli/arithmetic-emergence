set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
if [ "${1:-}" = full ]; then
 bash poletest.sh
 "$py" overtone.py 2 1 0 180 >overtone.txt
 "$py" odd.py >odd.txt
fi
for task in series reduced coupling;do "$py" "$task.py" > "$task.txt";done
