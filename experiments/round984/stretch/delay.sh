set -eu
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type wave.cpp -o delayed
for s in 1 2;do
 jobs=""
 for q in weak mixed pure;do
  ../../round417/relational/.venv/bin/python delay.py "$q" 1 .0625 2184 4 "$s" "$(((3-s)*552))" &
  jobs="$jobs $!"
 done
 for id in $jobs;do wait "$id";done
done
