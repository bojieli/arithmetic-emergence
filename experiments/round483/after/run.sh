set -eu
python3 make.py
g++ -O3 -march=native -ffast-math clock.cpp -o clock
p=../r470/native_0.394591845_4.bin
./clock $p y orig 1e-6 .05 1 35000 200 0 >base.bin &
./clock $p y orig 5e-7 .05 1 35000 200 0 >half.bin &
./clock $p y orig 1e-6 .025 1 35000 200 0 >dt.bin &
./clock $p y orig 0 .05 1 35000 200 0 >zero.bin &
wait
