#!/bin/bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
if [[ ${1:-summary} == full ]];then
 clang++ -O3 -std=c++17 -mcpu=native -ffast-math -Wno-return-type ../../round858/memory/nonlinear.cpp -o nonlinear
 for dt in .125 .0625; do
  "$py" finite.py weak 2 "$dt" 8640 & w=$!
  "$py" finite.py mixed 2 "$dt" 8640 & m=$!
  "$py" finite.py pure 2 "$dt" 8640 & p=$!
  wait "$w"
  wait "$m"
  wait "$p"
 done
fi
for tag in weak pure mixed;do
 for dt in 0.125 0.0625;do test -s "${tag}_${dt}.npz";done
done
"$py" study.py >spectral.txt
"$py" breath.py >breath.txt
"$py" harmonic.py >harmonic.txt
"$py" leak.py >leak.txt
"$py" multi.py >multi.txt
"$py" quarter.py >quarter.txt
"$py" nonlinear_check.py >nonlinear.txt
"$py" matching.py >matching.txt
"$py" joint.py >joint.txt
"$py" trim.py >trim.txt
if [[ ${1:-summary} == full ]];then
 "$py" shape.py
 for dt in .125 .0625;do
  "$py" shaperun.py early mixed 2 "$dt" 8640 & a=$!
  "$py" shaperun.py late mixed 2 "$dt" 8640 & b=$!
  wait "$a"
  wait "$b"
 done
fi
"$py" cancel.py >cancel.txt
"$py" rank.py >rank.txt
if [[ ${1:-summary} == full ]];then
 "$py" shapenl.py mixed 2 .125 8640
fi
"$py" shapetest.py >shapetest.txt
