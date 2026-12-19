set -eu
clang++ -std=c++17 -O3 -mcpu=native -ffast-math radial.cpp -o radial
./radial .1 1 >radial.bin & a=$!
./radial .1 .5 >radialfine.bin & b=$!
./radial .05 1 >radialtime.bin & c=$!
wait "$a";wait "$b";wait "$c"
