export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for p in 11 13;do
python3 alternate.py $p 0 .2 160 4 >alt$p.log &
done
wait
