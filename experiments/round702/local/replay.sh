set -eu
PY=${PYTHON:-../../round417/relational/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
"$PY" proof.py > proof.txt
"$PY" build.py
shasum -a 256 -c freeze.sha256
clang++ -std=c++17 -march=native -O3 -ffast-math pulse.cpp -o pulse
"$PY" run.py > trials.txt
"$PY" summary.py > results.txt
