set -eu
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type wave.cpp -o wave
for s in 2 3;do
 jobs=""
 for q in weak mixed pure;do
  ../../round417/relational/.venv/bin/python wave.py "$q" 1 .0625 "$((528+552*s))" 4 "$s" &
  jobs="$jobs $!"
 done
 for id in $jobs;do wait "$id";done
done
