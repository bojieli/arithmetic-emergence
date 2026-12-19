set -eu
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type stress.cpp -o stressB
for tag in weak mixed pure;do
 ../../round408/clocks/.venv/bin/python moment_run.py $tag "$@" &
done
wait
