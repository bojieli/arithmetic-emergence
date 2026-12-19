set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
clang++ -O3 -std=c++17 -mcpu=native wave.cpp -o wave
src=../../round819/relax/init.bin
for c in 9 6;do
 COST=1e-$c ./wave 32 1250 16 .25 1 2 < $src > cost$c.txt
done
SIXTH=1 LOG=1 ./wave 32 1250 8 .25 1 2 < $src > sixth.txt 2>events.txt
../../round408/clocks/.venv/bin/python extra.py >extra.txt
