#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum finite.md finite.cpp candidates.py finite.sh >finite.sha256
python3 -B candidates.py
c++ -std=c++17 -O3 finite.cpp -o solver
./solver <launch.dat >finite.txt
sha256sum launch.dat finite.txt candidates.json >finiteout.sha256
