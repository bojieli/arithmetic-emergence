# Replay

From this folder, use Python 3 and the standard library.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 check.py

~~~

The signed detector takes decimal differences of stored energies. The original_results.json file is a copy of R290 results.json. The columns are defined in the accompanying methods.

Use python3 prepare.py in a copy to regenerate all inputs and forecasts. The original.json and original.txt files are the R290 launch matrix and input text. The correction.py code evaluates the prior phase estimate with an imposed multiplier on the mean displacement.

The archived cloud launchers are machine-specific and carry the original UTC expiry. They are unnecessary to check the saved data. For a new authorized local GPU trial with CUDA and cuFFT, run the following in a spare copy with a newly chosen Unix deadline passed as the sole executable argument. Select the assigned device before launching. Use one input line per invocation. The example repeats the first intervention.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o triad -lcufft
head -1 inputs.txt | ./triad "$DEADLINE" > repeat0.txt
~~~

The solver uses double precision. At the propagation lengths tested, architecture-dependent rounding can matter for a signed difference much smaller than either measured quantity. Compare resolved amplitudes against the declared tolerances. Tiny endpoint residuals should not be expected to reproduce bit for bit.
