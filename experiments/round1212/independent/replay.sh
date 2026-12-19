set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
py=../../round408/clocks/.venv/bin/python
"$py" launch.py > run.repeat
"$py" verify.py > verify.repeat
diff -u verify.log verify.repeat
