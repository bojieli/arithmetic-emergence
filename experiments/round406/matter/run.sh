#!/bin/bash
set -eu
g++ -march=native -O3 matter.cpp -o matter
for l in 1 2;do for a in 1 1.2;do
 s=1; if [ "$a" = 1.2 ];then s=1.44;fi
 for step in .5:.1 .5:.05 .25:.05;do
 h=${step%:*};dt=${step#*:};out=r${l}_${a}_${h}_${dt}
 ./matter $l $a $s $h $dt source$l/profile20.bin $out.bin >$out.tmp && mv $out.tmp $out.dat &
 done
done;done
wait
wc -l *.dat
