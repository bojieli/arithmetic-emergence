set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
sh run.sh
sh extension.sh
sh margin.sh
sh timed.sh
"$py" score.py traces.txt flanks.txt slow.txt margin.txt margin64.txt cool.txt >summary.txt
"$py" validate.py >audit.txt
