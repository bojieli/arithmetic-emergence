export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
for mode in mass cw;do
 for grid in 200_.25 200_.125 400_.25;do
 python3 scan.py $mode 1 ${grid%_*} ${grid#*_} > ${mode}${grid}.txt 2>&1 &
 done
done
wait
