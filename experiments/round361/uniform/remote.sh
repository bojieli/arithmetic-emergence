#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/uniform361.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - *.py *.cpp *.md *.sha256 |ssh cloudml "cd $d && tar xf -"
ssh cloudml "cd $d && sha256sum -c freeze.sha256 ex.sha256 && export OPENBLAS_NUM_THREADS=1 && mkdir panel && g++ -O3 -march=native -std=c++17 run.cpp -o sim && python3 matrix.py > raw.txt && python3 extension.py > ex.txt && python3 score.py > summary.txt"
ssh cloudml "cd $d && tar cf - raw.txt ex.txt summary.txt" |tar xf -
