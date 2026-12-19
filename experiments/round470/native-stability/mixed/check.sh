set -eu
g++ -O3 -ffast-math -march=native tangent.cpp -o tangent
cp ../native_0.394591845_4.npz .
OPENBLAS_NUM_THREADS=1 python3 init.py native_0.394591845_4.npz
OPENBLAS_NUM_THREADS=1 python3 seeded.py
./tangent native_0.394591845_4.bin 0 0 .05 1 10000 200 > check.txt &
./tangent seed.bin 1 42 .05 1 35000 200 > seeded1.txt &
./tangent seed.bin 2 42 .05 1 35000 200 > seeded2.txt &
./tangent native_0.394591845_4.bin 1 42 .05 1 35000 200 > quiet1.txt &
wait
