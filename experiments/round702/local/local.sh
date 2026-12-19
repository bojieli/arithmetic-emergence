set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
shasum -a 256 -c drive.sha256
"$PY" drive.py
clang++ -std=c++17 -march=native -O3 -ffast-math drive.cpp -o drive
"$PY" local.py > local.txt
