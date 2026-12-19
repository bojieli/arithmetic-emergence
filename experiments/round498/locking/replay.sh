set -eu
cd "$(dirname "$0")"
python3 -B check.py >check.txt
python3 -B event.py >event.txt
python3 -B history.py >history.txt
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 ../../round408/clocks/.venv/bin/python -B uniform.py >uniform.txt
python3 -B patch.py >patch.txt
