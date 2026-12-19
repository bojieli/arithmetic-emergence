set -eu
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
"$py" bands.py > results.txt
"$py" certify.py >> results.txt
"$py" timeprobe.py >> results.txt
