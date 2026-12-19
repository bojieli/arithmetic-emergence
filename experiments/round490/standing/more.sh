set -eu
export OPENBLAS_NUM_THREADS=1
python3 build.py
g++ -O3 -march=native -ffast-math test.cpp -o test
python3 extra.py >extra.log
python3 refine.py >refine.log
