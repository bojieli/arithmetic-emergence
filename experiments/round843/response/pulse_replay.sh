#!/bin/bash
set -eu
cd "$(dirname "$0")"
py=${PYTHON:-../../round408/clocks/.venv/bin/python}
shasum -a 256 -c pulse.sha256
clang++ -std=c++17 -O3 -mcpu=native -ffast-math -Wno-return-type planar.cpp -o planar
for p in "1 .125" "2 .25" ".5 .0625";do
 "$py" -c 'exec(open("pulse.py").read().replace("pulse{h}", "pulsetest{h}"))' $p
done
"$py" -c 'import numpy as n;n.testing.assert_allclose(n.load("pulsetest1.0.npz")["R"],n.load("pulse1.0.npz")["R"],atol=1e-9)'
