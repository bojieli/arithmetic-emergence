set -eu
py=${PYTHON:-../../../round408/clocks/.venv/bin/python3}
"$py" extract.py
clang++ -mcpu=native -std=c++17 -O3 -ffast-math energy.cpp -o energy
src=../../../round654/formation/gaussian_1e-05.bin
./energy 1 .05 4000 30000 0 0 <"$src" >original.txt 2>original.f64 & first=$!
./energy 1 .05 4000 30000 0 1 <"$src" >linear.txt 2>linear.f64
wait "$first"
