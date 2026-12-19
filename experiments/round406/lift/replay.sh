#!/bin/bash
# Run on cloudml2 in a clean directory with source2/profile20.bin from R382
set -euo pipefail
export OPENBLAS_NUM_THREADS=1
python3 solve.py >results.txt
bash runlift.sh
python3 scorelift.py >scores.txt
python3 branch.py >branch.txt
python3 hess.py >hess.txt
python3 constrain.py >constrain.txt
python3 mesh.py >mesh.txt
python3 w.py >w.txt
python3 continue.py >continue.txt
python3 eigen.py >eigen.txt
bash inst.sh
python3 rates.py >rates.txt
bash late.sh
python3 final.py >late.txt
bash cloud.sh
python3 capture.py >capture.txt
