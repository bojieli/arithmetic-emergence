#!/bin/bash
set -eu
g++ -O3 -march=native pulse.cpp -o mass
for l in 1 2;do for a in 1 1.2;do for s in 0 1 .5 1.5 -.5;do
 if [ "$s" != 1 ] && [ "$a" = 1.2 ];then continue;fi
 for h in .25 .125;do
 dt=.05; if [ "$h" = .125 ];then dt=.025;fi
 ./mass $l $a $s $h $dt source$l/profile20.bin >r${l}_${a}_${s}_$h.dat &
 done
done; done;done
wait
wc -l *.dat
