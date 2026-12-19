# Replay

Use Python 3 and its standard library in this folder.

~~~sh
set -e
for name in protocol scorer paired data; do shasum -a 256 -c "$name.sha256"; done
python3 run.py
python3 paired.py
~~~

In a copy, python3 prepare.py regenerates the two input matrices and the two schedules. The file grids.py records the free-dispersion search. The primary calculations in correction.py use the earlier R291 phase formula. Its energy-specific terms are unused.

Files g6_0 through g6_3 are n48 runs. Files g7_0 through g7_3 are n60 runs. The last index gives, respectively, the original law, zero coupling, reversal and cancellation of mean acceleration. Each row contains case number, amplitude row and elapsed periods followed by eight real-imaginary pairs. These are normalized Fourier coefficients at current and preceding ticks for the three incoming waves and the uniform mode. Rows 0 through 9 use the ten amplitude multipliers listed in the schedule. Rows 10 and 11 repeat 1 and 2 with a phase flip of the second short input.

In results.json the k index 0, 1 or 2 selects an incoming wave, 3 the combined phase and 4 the mean displacement. The field err is the maximum absolute discrepancy scaled as described in the protocol. The scale_resolved flag marks whether the corresponding unmodified prediction clears the free-control floor. Thus for a null case the flag concerns the comparison scale. The separate paired.json records the secondary diagnostic.

The archived deployment helpers are specific to the original device allocation, its dependency markers and its expiration time. For new authorized local GPU simulations with CUDA and cuFFT, select the assigned device and provide a fresh Unix timestamp as the deadline. Each input line runs a condition with 12 simultaneous launches. The example repeats the original-law n48 case.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o trial -lcufft
head -1 inputs6.txt | ./trial "$DEADLINE" > repeat.txt
~~~

To reproduce the precision diagnostic and optional graphic, run the following. The graphic requires rsvg-convert.

~~~sh
shasum -a 256 -c precision.sha256
python3 compare.py
python3 summary.py
python3 figure.py
~~~

The high-precision offsets can be recalculated with python3 precision.py in a separate copy. Its inputs include the previously stored binary64 free phases that served as the original reference, to preserve any original rounding. Trigonometric operations and finite-precision constants can differ on other systems. The second diagnostic uses the stored control observations directly. Neither diagnostic changes the original scoring.
