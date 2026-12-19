set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
py=../../round408/clocks/.venv/bin/python
seq 0 24 | xargs -P 4 -n1 "$py" shift.py
"$py" shift.py choose >choice.log
shasum -a 256 winner.txt choice.log > winner.sha256
"$py" shift.py test > winner.log
