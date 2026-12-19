set -eu
clang++ -O3 -std=c++17 pilot.cpp -o /tmp/ae1806-pilot
for h in .25 .125;do
 for s in 1.25 1.5;do
  for e in 0 .02 -.02;do
   /tmp/ae1806-pilot $s $h .0625 2 $e >run-$s-$h-$e.txt 2>phase-$s-$h-$e.txt &
  done
 done
 wait
done
