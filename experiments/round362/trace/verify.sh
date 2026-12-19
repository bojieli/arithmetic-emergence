#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/equiv362.XXXXXXXX')
COPYFILE_DISABLE=1 tar cf - *.py *.md *.sha256 int.cpp | ssh cloudml "cd $d && tar xf -"
ssh cloudml "set -e; cd $d; sha256sum -c inputs.sha256 finite.sha256 scan.sha256; export OPENBLAS_NUM_THREADS=1; python3 trace.py > results.txt; python3 finite.py >finite.txt; python3 scan.py; python3 checks.py >checks.txt; g++ -std=c++17 -O3 -ftrapv int.cpp -o cert; ./cert >coeff.txt; python3 certify.py >proof.txt; cat proof.txt"
ssh cloudml "cd $d; tar cf - results.txt finite.txt checks.txt scan.npy coeff.txt proof.txt" |tar xf -
