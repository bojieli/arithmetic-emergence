set -eu
py=../../round408/clocks/.venv/bin/python
"$py" cart.py
cp sel.bin init.bin
clang++ -std=c++17 -O3 -march=native -ffast-math cart.cpp -o cart
./cart 21 10 .25 80 1.15 180 .06 1 > h10.csv &
./cart 26 8 .25 80 1.15 180 .06 1 > h8.csv &
./cart 32 6.25 .25 80 1.15 180 .06 1 > h625.csv &
./cart 40 5 .25 80 1.15 180 .06 1 > h5.csv &
./cart 26 8 .125 80 1.15 180 .06 1 > h8b.csv &
wait
