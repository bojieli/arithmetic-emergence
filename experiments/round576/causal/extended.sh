set -eu
g++ -std=c++17 -O3 -ffast-math -march=native -pthread long.cpp -o longer
for d in 24 32; do ./longer .025 .0125 .001 4 $d >long$d.bin; done
