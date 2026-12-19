set -eu
g++ -O3 -ffast-math -march=native -DSIDE=1 -DLEN=3200 evolve.cpp -o e1_3200
for m in mass cw;do
 ./e1_3200 $m orig .25 .05 0 1200 801 > ${m}free.txt &
 ./e1_2400 $m orig .125 .025 0 4000 150 > ${m}farfine.txt &
done
wait
