set -eu
clang++ -O3 -mcpu=native -ffast-math -std=c++17 axial.cpp -o axproxy
for h in 8 4;do
 for mode in 0 2;do
   ./axproxy "$h" "$mode" 3 >"scalar/${h}_${mode}_3.txt" &
 done
 wait
done
