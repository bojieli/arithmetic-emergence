set -eu
python3 derive.py
clang++ -O3 -ffast-math -std=c++17 tangent.cpp -o tangent
for s in 200 600; do
 for k in 1 2;do
 ./tangent 1 0 70 .009208151015845567 1 .05 .001 "$s" "$k" >data/t${k}_$s.bin &
 done
 wait
done
