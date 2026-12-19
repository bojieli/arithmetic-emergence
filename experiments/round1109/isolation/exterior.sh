set -eu
clang++ -mcpu=native -std=c++17 -ffast-math -O3 exterior.cpp -o exterior
mkdir -p scalar
for h in 8 4;do
 for tag in 0 1 2;do
  for mode in 0 1 2 3;do
    ./exterior "$h" "$mode" "$tag" >"scalar/${h}_${mode}_${tag}.txt" &
  done
  wait
 done
done
