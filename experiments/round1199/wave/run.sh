set -eu
clang++ -O3 -std=c++17 wave.cpp -o wave
for r in .5 .8; do for n in 512 1024 2048 4096 8192; do for ref in 1 2 4; do ./wave "$n" "$ref" "$r";done;done;done > measured.log
