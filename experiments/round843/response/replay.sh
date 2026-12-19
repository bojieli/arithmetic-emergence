#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c forecast.sha256
shasum -a 256 -c planar.sha256
for f in wave curvature planar dipole;do
 clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type "$f.cpp" -o "$f"
done
"$py" -c 'exec(open("run.py").read().replace("pilot{h}", "rerun{h}"))' 2 .25 300 200 240
"$py" -c 'import numpy as n;n.testing.assert_allclose(n.load("rerun2.0_0.25.npz")["R"],n.load("pilot2.0_0.25.npz")["R"],atol=1e-9)'
"$py" run.py 1 .125 300 200 240
"$py" baseline.py
"$py" curve.py 2 .25 0
for p in "2 .25" "1 .125" ".5 .0625";do
 "$py" curve.py $p 1
 "$py" dipole.py $p
 "$py" -c 'exec(open("planar.py").read().replace("planar{h}", "fronttest{h}"))' $p
done
"$py" -c 'import numpy as n;n.testing.assert_allclose(n.load("fronttest1.0.npz")["R"],n.load("planar1.0.npz")["R"],atol=1e-9)'
"$py" score.py
"$py" gauge.py
