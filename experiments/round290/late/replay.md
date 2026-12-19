# Replay

From this folder, use Python 3 and the standard library. The optional plot export requires rsvg-convert.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 pilot.py
python3 run.py
python3 check.py
python3 figure.py
~~~

The sign detector uses decimal differences of the printed floating-point observations. The raw files give case ID, three launch signs, period, total free quadratic per site and uniform contribution already included in that total. The first 228 rows of the R272 pilot reference and the corresponding input are bundled. Pilot matching tests the change to a batched solver, with no change to the equations. The two implementations share kernels.

Use python3 prepare.py in a spare copy to regenerate all launch data and forecasts. The resulting text files may differ across platforms in the last digits of complex arithmetic. The physical momentum selection is in grids.py. The closed-form series calculation is in modes.py and decomposition.py.

The archived cloud launchers are machine-specific and carry the original UTC expiry. They are unnecessary to check the saved data. For a new authorized local GPU trial with CUDA and cuFFT, run the following in a spare copy with a newly chosen Unix deadline passed as the sole executable argument. Select the assigned device before launching. Use one input line per invocation. The example repeats the primary.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o triad -lcufft
head -1 inputs.txt | ./triad "$DEADLINE" > repeat0.txt
~~~

The solver uses double precision. At the propagation lengths tested, architecture-dependent rounding can matter for a signed difference much smaller than either measured quantity. Compare resolved amplitudes against the declared tolerances. Tiny endpoint residuals should not be expected to reproduce bit for bit.
