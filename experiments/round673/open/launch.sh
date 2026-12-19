#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-1}
${PYTHON:-../../round408/clocks/.venv/bin/python} init.py
${CXX:-c++} -std=c++17 -O3 -ffast-math -march=native ${EXTRA_FLAGS:-} cube.cpp -o pilot
run(){
  name=$1
  shift
  if test -s "$name.txt";then echo "$name.txt already exists, skipping";return;fi
  ./pilot "$@" >"$name.partial"
  mv "$name.partial" "$name.txt"
}
case "${1:-pilot}" in
 pilot) run ell 32 10 .5 1500 1.15 220 .06 1
        run round 32 10 .5 1500 1 220 .06 1
        run linear 32 10 .5 1500 1.15 220 .06 1 1;;
 refine) run half 32 10 .25 1500 1.15 220 .06 1
         run fine 40 8 .5 1500 1.15 220 .06 1
         run finer 50 6.4 .5 1500 1.15 220 .06 1
         run wide 40 10 .5 1500 1.15 300 .06 1;;
 boundary) sh scalar.sh
           run nosponge 32 10 .5 1500 1.15 220 0 1
           run noro.bin 32 10 .5 1500 1.15 220 .06 0;;
 longer) run long 32 10 .5 5000 1.15 220 .06 1;;
 proposed) run target 80 4 .25 2000 1.15 220 .06 1;;
 *) echo 'pilot | refine | boundary | longer | proposed';exit 1;;
esac
