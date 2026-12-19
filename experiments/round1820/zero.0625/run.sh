set -eu
clang++ -O3 -std=c++17 pilot.cpp -o /tmp/ae1820zero.0625
pids=""
for s in 1.25 1.5;do
 for e in 0 .08 -.08;do
 /tmp/ae1820zero.0625 $s .0625 .03125 2 $e >run-$s-.0625-$e.txt 2>phase-$s-.0625-$e.txt &
 pids="$pids $!"
 done
done
for p in $pids;do wait $p;done
../../round408/clocks/.venv/bin/python score.py >summary.txt
