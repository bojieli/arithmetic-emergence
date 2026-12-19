set -eu
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
clang++ -O3 -std=c++17 -mcpu=native wave.cpp -o wave
for run in '1 1250' '4 312' '8 156'; do
 set -- $run
 ./wave 32 $2 8 $1 0 1 2 < ../../round819/relax/init.bin >c$1.txt
done
../../round408/clocks/.venv/bin/python -c "from score import summary; summary(['c1.txt','c4.txt','c8.txt'])" >cadence.txt
