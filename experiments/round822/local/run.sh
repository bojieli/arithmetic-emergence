set -eu
sed "/^int main()/,\$d" ../../round819/relax/path.cpp >path.hpp
clang++ -O3 -ffast-math -std=c++17 -mcpu=native dynamics.cpp -o dynamics
./dynamics 32 10 0 1 4 16 64 100004 100016 200004 200016 300000 400000 <../../round819/relax/init.bin >traces.txt
