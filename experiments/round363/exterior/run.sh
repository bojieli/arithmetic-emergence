#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=16
g++ -O3 -march=native -fopenmp kernel.cpp -o solve
run_case(){
 python3 build.py "$1" "$2" "$3" "$4" "$5" "$7.p"
 ./solve "$1" "$2" "$5" "$6" "$7.p" "$7.bin"
}
run_case 600 25 1 0 4.5 7 main
run_case 600 25 1 0 4.5 1 early
run_case 300 12.5 1 0 3.875 7 small
run_case 1200 50 1 0 4.5 7 wide
run_case 600 25 2 1 4.5 7 excited
run_case 600 25 1 0 5 7 cutoff
run_case 800 25 1 0 4.5 7 box
run_case 600 25 1 0 3.875 7 cutmatch
