set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
sh primary.sh
sh extended.sh
sh long.sh
sh strict.sh
"$py" score.py primary.txt slow.txt wait.txt wide.txt initial.txt >summary.txt
"$py" audit.py >audit.txt
