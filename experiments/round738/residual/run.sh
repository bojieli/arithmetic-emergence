set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
clang++ -std=c++17 -O3 -march=native -ffast-math feedback.cpp -o feedback
"$PY" shift.py
"$PY" feedback.py
"$PY" summary.py > summary.txt
