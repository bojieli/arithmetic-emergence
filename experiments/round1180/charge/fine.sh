set -eu
for k in 2 4 8;do
 ../../round408/clocks/.venv/bin/python refine.py "$k"
 clang++ -O3 -ffast-math -std=c++17 "fine$k.cpp" -o "fine$k"
 ./"fine$k" <input.bin > "fine$k.log"
done
