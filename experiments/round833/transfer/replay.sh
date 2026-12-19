set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
sh transport.sh
sh delay.sh
sh lock.sh
sh bounds.sh
"$py" check.py >results.txt
