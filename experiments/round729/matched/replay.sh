set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" jobs.py
"$PY" pairs.py >results.txt
"$PY" differential.py
