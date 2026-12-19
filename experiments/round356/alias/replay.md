# Replay

Python 3 and its standard library suffice except for the optional rendering step.

~~~sh
set -e
for i in protocol original corrected action data; do shasum -a 256 -c "$i.sha256"; done
python3 run.py
python3 action.py
python3 extra.py
# Optional with rsvg-convert
python3 figure.py
~~~

In a separate copy run python3 prepare.py and python3 forecast.py to regenerate inputs and signed predictions. The optional search.py illustrates the selection by linear frequency mismatch on several candidate rings. The chosen frequencies and control labels are explicit constants in prepare.py. The code patch.py records changes from the neighboring R343 solver. The compiled solver alias.cu is standalone.

One file raw0.txt through raw7.txt is provided per condition. A line gives plan index, launch row, elapsed periods, free energies of the uniform, q, other low (positive labels through 2q and their conjugates), original lower, original upper and remaining high groups, interaction potential multiplied by n², current and predecessor complex coefficients at q as real and imaginary parts and peak smoothed field magnitude. The first three launch rows represent aligned positive, negative and deleted seeds. The next three triples use independent random pair phases. All real-field conjugates are implicit. Data are spatially averaged. The derived curves.jsonl can be regenerated from these measurements.

The wrapper launch.sh uses the original host path, predecessor marker and deadline. A new authorized local run with cuFFT on the assigned device and a future Unix timestamp in DEADLINE can reproduce the first eight batches with these commands.

~~~sh
nvcc -arch=native -O3 -std=c++17 alias.cu -o trial -lcufft
head -8 inputs.txt | ./trial "$DEADLINE" > repeat0.txt
~~~

The first wrapper was stopped while waiting on an incorrectly named predecessor marker. The corrected wrapper was started before any trajectories were acquired.

The first raw parser used the strict upper bound 8i+7 on batch indices for file i and aborted at the eighth valid batch. original.py preserves that parser. The only change to run.py is the correct strict upper bound 8i+8. The original score.sha256 names the historical file run.py. original.sha256 contains the same hash with the current archived filename. The corrected parser preserves all forecast formulae, tests and thresholds.
