set -eu
g++ -O3 -ffast-math -march=native thick.cpp -o thick
OPENBLAS_NUM_THREADS=1 python3 thick.py
