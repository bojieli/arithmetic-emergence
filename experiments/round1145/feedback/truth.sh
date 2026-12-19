set -eu
clang++ -O3 -ffast-math -std=c++17 ../../round1127/similarity/mix.cpp -o full
for w in 60 80; do
 for u in 0 1; do
 ./full 1 0 "$w" .009208151015845567 1 .05 0 600 "$u" >data/full${w}_$u 2>data/full${w}_$u.energy &
 done
 wait
done
