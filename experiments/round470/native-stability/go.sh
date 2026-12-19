set -eu
cp ../r466/native_*.npz .
OPENBLAS_NUM_THREADS=1 python3 prep.py
g++ -O3 -march=native -ffast-math test.cpp -o test
for w in 0.394591845 0.407 0.4089 0.412 0.414;do
 for d in y w;do
 ./test native_${w}_4.bin $d orig 1e-6 .05 1 1600 200 0 > n${w}$d.txt &
 ./test native_${w}_1.bin $d orig 1e-6 .05 1 1600 200 0 > q${w}$d.txt &
 ./test native_${w}_1.bin $d rev 1e-6 .05 1 1600 200 0 > r${w}$d.txt &
 done
 wait
done
