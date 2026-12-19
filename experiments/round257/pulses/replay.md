# Reproduction

The stored measurements and predictions are sufficient for scoring with Python 3.

~~~sh
set -e
for m in protocol scoring data;do shasum -a 256 -c "$m.sha256";done
python3 run.py
python3 figure.py
~~~

The figure uses rsvg-convert. The original protocol.md has doubled backslashes in equations. The readable copy design.md changes only this escaping. The design and forecast preceded the nonlinear trials and are covered by local integrity hashes.

For an independent prediction run, copy this directory and use python3 prepare.py followed by python3 forecast.py with a C++17 compiler. This regenerates inputs.txt and predictions.txt. Each prediction row gives condition ID, elapsed periods, the free signal, centered signal and corrected signal. The latter two are the R198 and R231 estimates. Machine floating-point results may differ slightly.

For an authorized fresh CUDA run in a copy without raw.txt, invoke python3 acquire.py to use GPU 1 on cloudml. It builds pulse.cu and params.h in a temporary directory with cuFFT. Every raw line gives the condition ID, first and second packet signs, periods, Q, centered interaction term, additional corrected term and uniform kinetic energy included in Q. The six sign choices are combined in run.py using decimal arithmetic before binary64 comparison. All energies are per site. The trial score for nonprimary conditions is the maximum absolute prediction error divided by the larger of that condition's and case 2's predicted peaks for each observable. Raw drift is the largest single-launch absolute excursion divided by that launch's own initial Q.
