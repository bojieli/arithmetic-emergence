set -eu
clang++ -O3 -mcpu=native -ffast-math -std=c++17 three.cpp -o three
for mode in 2 0; do
 for tag in 0 1 2 3; do
  ./three 8 "$mode" "$tag" >"scalar/v3_${mode}_${tag}.txt" &
 done
 wait
done
