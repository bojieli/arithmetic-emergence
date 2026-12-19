set -eu
cd "$(dirname "$0")"
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1
clang++ -O3 -std=c++17 -dynamiclib solver.cpp -o solver.dylib
../../round408/clocks/.venv/bin/python run.py > run.txt
