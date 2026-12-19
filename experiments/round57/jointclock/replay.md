# Reproduction

From this folder use Python 3 and a C++17 compiler for offline scoring.

```sh
python3 run.py
python3 cycles.py
python3 analyze_dense.py
python3 checks.py
python3 dispersion.py
python3 contraction.py
```

The first script creates results.json with energies, reference sign comparisons, pre/post rate fits and energy sensitivity. The cycles calculation uses the original 0.4 sampling. The every-tick comparison in dense/results.json uses positive rest written traces as references for both signs. Checks use checks.json and compare the 33 archived R56 support-four readings and 183 even-time R57/contiguous readings. The largest center and complex-tag discrepancy was under $8\times10^{-15}$. Every 0.4 primary record also exactly matched its shared every-tick record at stored precision. Scalar corrections are in dispersion.json and contraction.json. The energy-adjusted alternative is last in each list.

Directions 0, 1 and 2 mean W, X and equal diagonal. File axis-1 is the rest control at writing time 60. File axis-2 in dense is the earlier stationary write at 56.6. Source indices 0–3 denote neutral, pilot, plus and minus. GPU columns are axis, nominal speed, source, time relative to writing, two center positions, centered energy diagnostic, nonuniform norm, two neutral quadratures and two Cartesian components of the tag. Dense files prepend radius. Neutral energies are present at every recorded sample. Pilot and arm energies are sampled every two units, with zeros as placeholders elsewhere. Crossing checks use the independently evolved neutral energy center throughout. For dense results the primary tag and carrier rates use equal coordinate windows. Written_replay_rate instead compares the moving tag slope to an interpolated rest-history slope at equal kinematic age.

The SHA-256 files are local integrity checks. To rerun the GPU solver in a fresh temporary folder with configured SSH access to GPU 1, preserve the reference data and copy the following code. Timing and numerical roundoff may depend on machine.

```sh
d=$(mktemp -d)
mkdir "$d/dense"
cp *.py *.cpp *.cu *.inc *.md *.sha256 reference.txt contiguous.txt "$d/"
cp dense/*.py dense/*.cu dense/*.md dense/*.sha256 "$d/dense/"
cd "$d"
python3 make.py
python3 launch.py
(cd dense && python3 setup.py && python3 launch.py)
python3 run.py
python3 cycles.py
python3 analyze_dense.py
python3 checks.py
python3 dispersion.py
python3 contraction.py
```
