# Replay and acquisition

Run in this folder with Python 3 and the standard library. Keep the R163 sibling directory. A C++17 compiler is required to repeat the spectral computation and rsvg-convert is required for the PNG.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c scoring.sha256
shasum -a 256 -c data.sha256
python3 prepare.py --verify
python3 run.py
python3 review.py
python3 figure.py
~~~

Outputs are results.json, quadrature.svg and quadrature.png. The local protocol and scorer manifests were created before the first R165 acquisition. They are local consistency checks without third-party time stamps.

In a fresh copy with no raw data, generate the CUDA solver, launcher and spectral solver with python3 build.py. Check protocol.sha256 and prepare.py --verify again. In an authorized CUDA environment run python3 acquire.py and python3 run.py. Acquisition uses GPU 1 on the cloudml host, fresh temporary files, double precision and the same SSH procedure as in [R163](../../round163/flux/replay.md). During the original acquisition --bounded prevented starting new cases near the machine deadline. Omit this for future independent repeats.

For schedule index i, raw(2i).txt denotes one/four and raw(2i+1).txt denotes full interaction. The R163 raw format is retained except that four extra values are inserted before the occasional readout, at columns 11–14 counting from one. These are the isolated source's intensity integral, one/four spatial strength, full spatial strength and signed action at each tick. Consequently every row contains either 14 or 65 columns.

## Detached check

For a copy of this directory alone, use python3 portable.py. It builds a temporary workspace, restores the external builder inputs from the included inputs directory, verifies the three frozen manifests, runs the unchanged scorer, and checks the result against results.json. It reports byte identity separately from numerical agreement. This check uses only the Python standard library.

## Supplemental spectral and analytic checks

Use the following optional commands after scoring. A C++17 compiler is required for limit.py.

~~~sh
set -e
shasum -a 256 -c limit.sha256
python3 identity.py
python3 limit.py
python3 checklimit.py
~~~

The analytic identity uses no input data from the GPU. The free two-window predictions in limit.json were frozen before the first R165 GPU acquisition. The auxiliary checklimit.py compares these with full spatial strength recorded directly in the isolated GPU source under each law. The spectral wave-number decomposition retains W weights above $10^{-23}$. To limit cost, the direct finite-window recurrence ignores combined spatial weights at or below $10^{-14}$. The long-time result includes those combined weights. The C++ extension is generated inside a new temporary directory.
