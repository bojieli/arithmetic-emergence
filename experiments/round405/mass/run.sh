#!/bin/bash
set -eu
g++ -O3 -march=native mass.cpp -o mass
for l in 1 2;do for a in 1 1.2;do for s in 0 1;do
 if [ "$s" = 0 ] && [ "$a" = 1.2 ];then continue;fi
 for h in .5 .25;do
 dt=.1; if [ "$h" = .25 ];then dt=.05;fi
 ./mass $l $a $s $h $dt source$l/profile20.bin >r${l}_${a}_${s}_$h.dat &
 done
done; done;done
wait
wc -l *.dat
