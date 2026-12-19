set -eu
sed "/^int main()/,\$d" ../../round819/relax/path.cpp >path.hpp
clang++ -O3 -ffast-math -std=c++17 -mcpu=native dynamics.cpp -o dynamics2
./dynamics2 32 10 600016 700016 800016 900016 <../../round819/relax/init.bin >margin.txt
./dynamics2 16 10 600064 700064 800064 900064 <../../round819/relax/init.bin >margin64.txt
