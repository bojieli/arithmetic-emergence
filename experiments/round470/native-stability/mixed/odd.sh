set -eu
cp ../../r482/unstable.npz .
OPENBLAS_NUM_THREADS=1 python3 odd.py
g++ -march=native -O3 -ffast-math odd.cpp -o odd
p=m0.394591845_0.5_500.0_4_0.bin
./odd $p 0 111 .05 1 160000 200 > odd_base.txt &
./odd $p 0 111 .025 1 160000 200 > odd_dt.txt &
./odd finite.bin 0 111 .05 1 160000 200 > odd_finite.txt &
wait
