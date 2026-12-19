set -eu
export OPENBLAS_NUM_THREADS=1
PY=../../round408/clocks/.venv/bin/python
"$PY" paired.py >paired.txt
"$PY" model.py >model.txt
"$PY" long.py
"$PY" summary.py >long.txt
"$PY" ordinal.py >ordinal.txt
"$PY" periodic.py >periodic.txt
"$PY" verify.py
