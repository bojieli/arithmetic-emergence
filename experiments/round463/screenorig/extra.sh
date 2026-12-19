set -eu
g++ -O3 -ffast-math -march=native -DSIDE=5 -DLEN=1200 evolve.cpp -o e5_1200
for m in mass cw;do
 ./e5_1200 $m orig .25 .05 1e-6 1200 150 > ${m}full.txt &
 ./e1_1200 $m orig .25 .05 0 4000 150 > ${m}far.txt &
 ./e1_2400 $m orig .25 .05 0 4000 450 > ${m}big.txt &
done
wait
