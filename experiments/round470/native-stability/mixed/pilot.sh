set -eu
cp ../../r486/m*_1.0_400.0_3_0.npz .
OPENBLAS_NUM_THREADS=1 python3 init.py m*_1.0_400.0_3_0.npz
for w in 0.394591845 0.407 0.412 0.414;do
 ./tangent m${w}_1.0_400.0_3_0.bin 0 42 .05 1 12000 200 > p$w.txt &
done
wait
