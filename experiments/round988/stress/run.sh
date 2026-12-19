set -eu
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type stress.cpp -o stress
for tag in weak mixed pure;do
 ../../round408/clocks/.venv/bin/python run.py $tag "$@" &
done
wait
