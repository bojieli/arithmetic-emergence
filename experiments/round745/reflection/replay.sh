set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" run.py
"$PY" summary.py >results.txt
"$PY" stress.py
"$PY" ambiguity.py >ambiguity.txt
