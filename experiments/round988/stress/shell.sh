set -eu
clang++ -std=c++17 -mcpu=native -O3 -ffast-math -Wno-return-type ../../round983/energy/charge.cpp -o charge
for mesh in '.5 .02' '.2 .02';do
 for q in weak mixed pure;do
  ../../round408/clocks/.venv/bin/python ../../round983/energy/charge.py "$q" $mesh &
 done
 wait
done
