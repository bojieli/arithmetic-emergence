export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
../../round408/clocks/.venv/bin/python test.py >results.txt
../../round408/clocks/.venv/bin/python hist.py >>results.txt
