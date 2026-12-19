set -eu
cp ../r466/fine_0.394591845_4.npz .
OPENBLAS_NUM_THREADS=1 PYTHONPATH=../r466 python3 bg.py
g++ -O3 -ffast-math -march=native floquet.cpp -o floquet
./floquet 320 1 0 0 > fl_base.dat &
./floquet 320 1 0 2 > fl_skip.dat &
./floquet 640 1 0 0 > fl_dt.dat &
wait
./floquet 320 0 1 0 > fl_w.dat &
./floquet 320 2 0 0 > fl_y2.dat &
wait
