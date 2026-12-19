set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
g++ -O3 -ffast-math -march=native weak.cpp -o weak
python3 prep.py >prep.log
python3 run.py
