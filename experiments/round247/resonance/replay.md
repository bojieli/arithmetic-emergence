# Reproduction

Run in this directory with Python 3. The formula, coefficient and data checks use only the standard library. The figure command additionally needs rsvg-convert.

~~~sh
set -e
for m in protocol scoring data;do shasum -a 256 -c "$m.sha256";done
python3 certificate.py
python3 extension.py
python3 direct.py
python3 run.py
python3 check.py
python3 figure.py
~~~

The trial design in design.md has conventional single backslashes in math. The original protocol.md with doubled backslashes is retained in the manifest. The first interval proof and direct coefficient checks preceded the finite-box trials. The open-set extension is a separate analytic development. Its verifier uses the same directed interval module. The arithmetic uses the ideal tuning for direct dynamics and checks both versions of the coefficients for resonances.

For an authorized fresh CUDA run, copy the source files to a directory with no raw.txt, use python3 prepare.py, then python3 acquire.py. The launcher uses GPU 1 on cloudml, builds a temporary C++17 CUDA program with cuFFT and streams the scheduled initializations through one process. The six sampled periods follow the launch record. Each row of raw.txt gives trial ID, reversal sign, number of periods, mean free quadratic and its uniform contribution. The predictions use the exact finite momenta in schedule.json. Machine floating-point scores can differ slightly on other hardware. The manifests provide local integrity checks without external timestamping.
