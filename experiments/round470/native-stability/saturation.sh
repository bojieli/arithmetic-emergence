set -eu
OPENBLAS_NUM_THREADS=1 python3 project.py
g++ -march=native -ffast-math -O3 project.cpp -o project
p=native_0.394591845_4.bin
./project $p y orig 1e-6 .05 1 35000 200 0 > sat_base.dat &
./project $p y orig 5e-7 .05 1 35000 200 0 > sat_half.dat &
./project $p y orig 1e-6 .05 .5 23000 200 0 > sat_fine.dat &
./project $p y orig 1e-6 .025 1 23000 200 0 > sat_dt.dat &
./project s0.3882.bin y orig 1e-6 .05 1 23000 200 0 > sat_strong.dat &
./project native_0.407_4.bin y orig 1e-6 .05 1 35000 200 0 > sat_weak.dat &
wait
