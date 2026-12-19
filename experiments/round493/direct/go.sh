set -eu
export OPENBLAS_NUM_THREADS=1
py=${PYTHON:-../../round417/relational/.venv/bin/python}
"$py" rad.py >rad.log
"$py" ax.py >ax.log
"$py" low.py >low.log
"$py" score.py >results.txt
