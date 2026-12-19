set -eu
py=${PYTHON:-../../round408/clocks/.venv/bin/python3}
"$py" polar.py
clang++ -mcpu=native -std=c++17 -ffast-math -O3 angular.cpp -o angular
run(){
 ./angular "$@" <../../round654/formation/gaussian_1e-05.bin > "l$5_h$1_dt$2_free$6.txt"
}
run 1 .05 1500 30000 0 0
(run 2 .2 70000 30000 2 0; run 2 .2 70000 30000 3 0)&
(run 2 .2 70000 30000 1 0; run 2 .2 70000 30000 2 1)&
wait
