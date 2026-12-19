set -eu
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 initial.py >initial.txt
for dim in 1:1200 1:2400 5:600;do
 g++ -O3 -ffast-math -march=native -DSIDE=${dim%:*} -DLEN=${dim#*:} evolve.cpp -o e${dim%:*}_${dim#*:}
done
for m in mass cw;do
 ./e1_1200 $m orig .25 .05 0 1200 150 > ${m}25.txt &
 ./e1_1200 $m rev .25 .05 0 1200 150 > ${m}25rev.txt &
 ./e5_600 $m orig .25 .05 1e-6 200 110 > ${m}625.txt &
done
wait
for m in mass cw;do
 ./e1_1200 $m orig .25 .025 0 1200 150 > ${m}dt.txt &
 ./e1_2400 $m orig .125 .025 0 1200 150 > ${m}fine.txt &
 ./e5_600 $m rev .25 .05 1e-6 200 110 > ${m}625rev.txt &
done
wait
