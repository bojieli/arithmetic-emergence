set -eu
mkdir -p data
clang++ -O3 -ffast-math -march=native -std=c++17 born.cpp -o born
for h in .1 .2 .05; do
 for D in 100 180 280;do
  ./born "$D" "$h" > "data/b_${D}_${h}.txt"
 done
done
