set -eu
sed "/^int main()/,\$d" ../../round819/relax/path.cpp >path.hpp
clang++ -O3 -ffast-math -std=c++17 -mcpu=native dynamics.cpp -o dynamics
./dynamics 32 10 500004 500016 500064 300016 400016 <../../round819/relax/init.bin >flanks.txt
./dynamics 8 10 256 1024 <../../round819/relax/init.bin >slow.txt
