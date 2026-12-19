set -eu
clang++ -O3 -std=c++17 pilot.cpp -o /tmp/ae1813
pids=""
for s in 1.25 1.5;do
 for e in 0 .02 -.02;do
 /tmp/ae1813 $s .125 .0625 2 $e >run-$s-.125-$e.txt 2>phase-$s-.125-$e.txt &
 pids="$pids $!"
 done
done
for p in $pids;do wait $p;done
../../round408/clocks/.venv/bin/python score.py >summary.txt
