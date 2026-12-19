set -eu
cp ../native_0.414_4.npz .
OPENBLAS_NUM_THREADS=1 python3 init.py native_0.414_4.npz
OPENBLAS_NUM_THREADS=1 python3 weak.py
g++ -O3 -ffast-math -march=native weak.cpp -o weak
p=native_0.414_4.bin
./weak $p 0 111 .05 1 60000 200 > weak_main.txt &
./weak $p 0 111 .05 1 60000 600 > weak_far.txt &
./weak $p 0 111 .025 1 60000 200 > weak_dt.txt &
wait
