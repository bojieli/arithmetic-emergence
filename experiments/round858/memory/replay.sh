#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
shasum -a 256 -c freeze.sha256
shasum -a 256 -c early.sha256
for f in long early fold nonlinear; do
 clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type "$f.cpp" -o "$f"
done
run_tag() {
 local q=$1
 "$py" -c 'exec(open("long.py").read().replace("{tag}_{h}","rerun_{tag}_{h}"))' "$q" 1 .125 1100
 "$py" long.py "$q" 2 .25 4320
 "$py" long.py "$q" 1 .125 4320
 "$py" long.py "$q" 2 .125 4320
 "$py" long.py "$q" 1 .125 4320 540
 "$py" fold.py "$q" 1 .0625 4320
 "$py" fold.py "$q" 2 .125 8640
 "$py" fold.py "$q" 2 .0625 8640
 "$py" fold.py "$q" 2 .125 8640 540
 "$py" fold.py "$q" 2 .125 4320 10000 400
 "$py" nonlinear.py "$q" 2 .125 4320
 "$py" nonlinear.py "$q" 2 .0625 4320
 "$py" nonlinear.py "$q" 1 .125 1260
 "$py" nonlinear.py "$q" 1 .0625 1260
 "$py" early.py "$q" 1 .125 900
 "$py" early.py "$q" 2 .125 900
 "$py" early.py "$q" 1 .0625 900
 "$py" earlyn.py "$q" 1 .125 900
}
if [[ ${1:-} == full ]]; then
 run_tag weak & w=$!
 run_tag mixed & m=$!
 run_tag pure & p=$!
 wait "$w"
 wait "$m"
 wait "$p"
 "$py" -c 'from analyze import *
for tag in tags:
 n=tag+"_1.0_0.125_1100_10000_145.npz"
 np.testing.assert_allclose(np.load(n)["R"],np.load("rerun_"+n)["R"],atol=1e-4)'
fi
"$py" -c 'exec(open("earlyscore.py").read().replace("early_trajectory.txt","replayed_early.txt"))' >early.txt
"$py" -c 'import numpy as np;np.testing.assert_allclose(np.loadtxt("early_trajectory.txt"),np.loadtxt("replayed_early.txt"),atol=1e-4)'
"$py" earlynscore.py >earlyn.txt
"$py" analyze.py >score.txt
for f in check modes baseline nlscore; do "$py" "$f.py" >"$f.txt"; done
"$py" plot.py
