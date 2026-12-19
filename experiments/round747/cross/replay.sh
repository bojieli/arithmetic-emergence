set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" infer.py
"$PY" score.py >results.txt
"$PY" transfer.py >transfer.txt
