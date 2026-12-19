set -eu
clang++ -std=c++17 -O3 -ffast-math -mcpu=native closed.cpp -o closed
./closed 16 16 6 0 .5 .9 1 -1 <../../round819/relax/init.bin >primary.txt
