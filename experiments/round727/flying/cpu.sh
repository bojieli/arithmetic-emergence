set -eu
mkdir -p cpu_data
clang++ -x c++ -DCPU -O3 -march=native -ffast-math -std=c++17 fly.cu -o cpu
for h in .064 .032;do
 for k in 1 2;do
  for m in 2 0 1;do
    echo "$m $k $h"
    ./cpu "$h" .8 10 <"${m}_${k}.bin" >"cpu_data/${m}_${k}_${h}_.8_10.dat"
  done
 done
done
