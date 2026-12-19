#!/bin/bash
set -eu
clang++ -std=c++17 -O3 -mcpu=native -ffast-math radial.cpp -o radial
./radial .025 .5 >radial.bin & a=$!
./radial .05 .5 >radial05.bin & b=$!
./radial .025 1 >radial1.bin & c=$!
wait "$a";wait "$b";wait "$c"
