set -eu
export OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round417/relational/.venv/bin/python}
"$py" rad.py >rad.log
"$py" score.py >rest.txt
"$py" ax.py >ax.log
"$py" axscore.py >moving.txt
