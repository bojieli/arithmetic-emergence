set -eu
mkdir -p data
python3 build.py
g++ -march=native -ffast-math -O3 test.cpp -o test
OPENBLAS_NUM_THREADS=1 python3 run.py
