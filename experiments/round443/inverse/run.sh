set -eu
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 ${PYTHON:-../../round408/clocks/.venv/bin/python} run.py > classification.txt
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 ${PYTHON:-../../round408/clocks/.venv/bin/python} codes.py > decoding.txt
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 ${PYTHON:-../../round408/clocks/.venv/bin/python} prime.py > prime.txt
