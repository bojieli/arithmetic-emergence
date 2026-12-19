set -eu
clang++ -O3 -std=c++17 pilot.cpp -o /tmp/ae1807-pilot
for caseid in 40 61 41 60; do
 pids=""
 for s in 1.25 1.5;do
  for e in 0 .02 -.02;do
   /tmp/ae1807-pilot $s .125 .0625 2 $e ${caseid%?} ${caseid#?} >run-$caseid-$s-$e.txt 2>phase-$caseid-$s-$e.txt &
   pids="$pids $!"
  done
 done
 for p in $pids;do wait $p;done
 echo done $caseid
done
