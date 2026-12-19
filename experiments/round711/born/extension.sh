set -eu
clang++ -O3 -ffast-math -march=native -std=c++17 series.cpp -o series
./series > series.txt
./transfer 280 .05 > data/n_280_.05.txt
