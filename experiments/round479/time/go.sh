set -eu
export OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round417/relational/.venv/bin/python}
"$py" run.py >run.log
"$py" score.py >scores.txt
"$py" longrun.py >long.log
"$py" longscore.py >longscores.txt
"$py" fixed.py >fixed.txt
