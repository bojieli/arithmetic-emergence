set -eu
python3 build.py
c++ -O3 -std=c++17 -march=native wave.cpp -o wave
for h in 1 .5 .25;do
 pids=""
 for pair in mm pm mp pp;do
  PAIR=$pair ../../round408/clocks/.venv/bin/python wave.py "$h" .125 240 & pids="$pids $!"
 done
 for pid in $pids; do wait "$pid";done
done
