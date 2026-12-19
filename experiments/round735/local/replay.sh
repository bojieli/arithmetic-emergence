set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
shasum -a 256 -c freeze.sha256
"$PY" read.py
"$PY" summary.py >results.txt
"$PY" gate_check.py >gate_check.txt
"$PY" single.py >single.txt
