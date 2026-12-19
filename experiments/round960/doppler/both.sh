set -e
clang++ -std=c++17 -O3 -ffast-math calc.cpp -o multipole
for d in ${4:-240 300}; do
 for p in wm mm pm wp mp pp; do
 OPENBLAS_NUM_THREADS=1 ../../round408/clocks/.venv/bin/python run.py "$1" "$2" "$d" "$p" "$3" ${5:-} ${6:-} &
 done
 wait
done
