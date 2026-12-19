set -eu
c++ -std=c++17 -O3 -ffast-math -march=native -DSCALAR cube.cpp -o scalar
for bc in 0 1;do
 for drag in 0 .06; do
  ./scalar 32 10 .5 3000 1 220 $drag $bc > scalar_${bc}_${drag}.txt
 done
done
./scalar 40 8 .5 3000 1 220 .06 1 >scalar_fine.txt
./scalar 40 10 .5 3000 1 300 .06 1 >scalar_wide.txt
