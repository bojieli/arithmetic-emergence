set -eu
clang++ -std=c++17 -O3 -ffast-math -mcpu=native long.cpp -o longrun
./longrun 8 16 6 .9 1 <../../round819/relax/init.bin >long.txt
