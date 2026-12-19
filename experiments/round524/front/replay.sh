set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python=../../round408/clocks/.venv/bin/python
"$python" -B front.py
"$python" -B summary.py >summary.txt
"$python" -B control.py >control.txt
"$python" -B continuum.py >continuum.txt
"$python" -B cell.py >cell.txt
"$python" -B edge.py >edge.txt
"$python" -B cross.py >cross.txt
