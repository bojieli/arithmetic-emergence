set -eu
clang++ -O3 -ffast-math -march=native -std=c++17 transfer.cpp -o transfer
for D in 100 180 280;do
 ./transfer "$D" .1 > data/n_${D}_.1.txt
done
