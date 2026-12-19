export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
for mode in mass cw;do
 for h in .25 .125 .0625;do
 python3 near.py $mode 1 200 $h > near$mode$h.txt 2>&1 &
 done
done
wait
