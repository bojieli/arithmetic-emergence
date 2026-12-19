# Reproduction

The equations and launch follow [the R257 methods](../../round257/pulses/methods.md). The independent trial matrix and data are included here. Use Python 3 from this directory.

~~~sh
set -e
for m in protocol data; do shasum -a 256 -c "$m.sha256"; done
python3 run.py
python3 analyze.py
~~~

The model, inputs and CUDA law were frozen before measurement. The vacuum comparator uses the previously tested R257 formula. The actual forecast files in this replication were computed concurrently with acquisition. To regenerate all forecasts locally use python3 forecast.py with a C++17 compiler in a fresh copy. The original remote.py uses a single C++ process on cloudml and reuses a common forecast within a group of three background signs, since the comparator ignores the background. Binary floating-point differences are expected. For an authorized CUDA run without raw.txt use python3 prepare.py and python3 acquire.py. The latter uses GPU 1 on cloudml only. All hashes are local integrity checks.

The order in inputs.txt and raw.txt matches the bundled schedule.json. R257's six-sign detector and raw layout are retained. The analysis uses the relerr field from run.py, the maximum absolute discrepancy divided by the matching vacuum predicted peak. The inherited score field compares to the first reference group and is unused here. Each analysis row groups three cases of backgrounds 0, +.1 and −.1. The normalized residual half difference and half sum are reported as odd and even, with the signed values also given at the vacuum predicted peak. The dev field is the maximum difference from the smallest probe amplitude after removing cubic amplitude scaling, divided by the corresponding reference vacuum peak. The zero-coupling entries use absolute detector peaks because the vacuum cubic coefficient vanishes.
