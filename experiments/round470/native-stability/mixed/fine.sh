set -eu
cp ../../r486/m*_0.5_500.0_4_0.npz .
OPENBLAS_NUM_THREADS=1 python3 init.py m*_0.5_500.0_4_0.npz
for w in 0.394591845 0.407;do
 p=m${w}_0.5_500.0_4_0.bin
 for k in 0 1 2;do
 ./tangent $p $k 42 .05 1 30000 200 > f${w}_$k.txt &
 done
 wait
 ./tangent $p 0 42 .025 1 15000 200 > dt${w}.txt &
 ./tangent $p 0 42 .05 .5 15000 200 > space${w}.txt &
 ./tangent $p 0 52 .05 1 30000 200 > seed${w}.txt &
 wait
done
