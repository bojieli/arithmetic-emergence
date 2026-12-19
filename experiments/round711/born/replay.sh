set -eu
sh run.sh
sh transfer.sh
sh extension.sh
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" score.py > null.txt
"$PY" compare.py > checks.txt
