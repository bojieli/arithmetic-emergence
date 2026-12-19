set -eu
c++ -O3 -std=c++17 -march=native scatter.cpp -o scatter
for d in 240 300;do
for mode in -1 1;do
 for pair in mm pp mp pm;do
  ../../round408/clocks/.venv/bin/python run.py 1 .125 $d $mode $pair &
 done
 wait
done
done
