set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
"$py" experiment.py >short.txt
"$py" extend.py >long.txt
"$py" longedit.py >cycles.txt
"$py" checkother.py >other.txt
"$py" profiles.py >profiles.txt
"$py" limits.py >limits.txt
