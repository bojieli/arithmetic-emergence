# Replay

The saved data and scorer require only standard Python 3. The plot uses rsvg-convert.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 diagnostics.py
python3 figure.py
~~~

Each raw row gives case ID, amplitude row and elapsed periods. Eight pairs of real and imaginary components follow. These are current and predecessor Fourier coefficients at the three input spatial indices, then the uniform mode. Coefficients are normalized by ring length. Amplitude rows 0 through 9 use the first ten multipliers in schedule.json. Rows 10 and 11 use multipliers 1 and 2 with the second short-wave input negated.

Results store observations in time order as obs, predicted and measured endpoints as pred and end, and maximum departure divided by the unmodified forecast endpoint magnitude as err. Index k ranges over the soft input, first short wave, second short wave, sum and homogeneous displacement. Indices i=0,1,2,3 correspond to unmodified, canceled, reversed and zero-coupling runs. The field amp records maximum absolute relative change of the projected amplitude where applicable.

The bundled prepare.py recreates the input lines and forecasts. It uses original.json and original.txt from R290. The source triad.cu is sufficient for independent acquisition. The optional patch.py shows the precise edits that generated the solver and estimator from R292. It is unnecessary for replay. The archived cloud launchers carry the original UTC expiry and require the original compute infrastructure.

For a fresh authorized local run with CUDA and cuFFT select the assigned GPU and use a new Unix timestamp as the deadline in a spare copy. The following repeats the first case.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o triad -lcufft
head -1 inputs.txt | ./triad "$DEADLINE" > repeat0.txt
~~~

Hardware and compiler differences can affect tiny phase residuals. The scorer compares against the declared numerical thresholds.
