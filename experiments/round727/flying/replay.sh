set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
"$PY" prep.py
"$PY" jobs.py
sh cpu.sh > cpu.log
"$PY" score.py > results.txt
"$PY" inspect_runs.py > diagnostics.txt
