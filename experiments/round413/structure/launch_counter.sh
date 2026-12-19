#!/bin/bash
# launches the non-exhaustive counterexample searches (h1_counter.py) for larger primes
cd /tmp/r413_structure
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
for n in 23 29 31 37 41 43 47; do nohup python3 h1_counter.py $n 4 > counter_$n.txt 2>&1 & done
