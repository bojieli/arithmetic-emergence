set -eu
export OPENBLAS_NUM_THREADS=1
g++ -O3 -march=native -ffast-math clock.cpp -o clock
python3 sweep.py >results.txt
