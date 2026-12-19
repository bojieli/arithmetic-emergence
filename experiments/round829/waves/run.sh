set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
clang++ -O3 -std=c++17 -mcpu=native wave.cpp -o wave
for h in 8 16; do
 ./wave 32 1250 $h .25 0 1 2 3 <../../round819/relax/init.bin > t$h.txt
done
./wave 32 125 64 .25 0 1 2 3 <../../round819/relax/init.bin > t64.txt
../../round408/clocks/.venv/bin/python score.py >results.txt
../../round408/clocks/.venv/bin/python early.py >early.txt
