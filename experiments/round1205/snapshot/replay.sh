set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256
../../round408/clocks/.venv/bin/python -uB snapshot.py > repeat.log
diff -u results.log repeat.log
../../round408/clocks/.venv/bin/python -B leading.py > leading.repeat
diff -u leading.log leading.repeat
