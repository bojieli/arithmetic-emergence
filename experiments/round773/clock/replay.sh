set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" ledger.py
"$PY" correction.py > correction.txt
"$PY" passive.py > passive.txt
"$PY" summary.py > summary.txt
"$PY" validity.py > validity.txt
