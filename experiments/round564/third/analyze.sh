set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python=${PYTHON:-../../round408/clocks/.venv/bin/python}
"$python" medium.py >medium.txt
"$python" score.py >results.txt
"$python" convergence.py >convergence.txt
cat medium.txt results.txt convergence.txt
"$python" sweep.py > sweep.txt
