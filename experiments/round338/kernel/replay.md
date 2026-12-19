# Replay

Use Python 3 and its standard library.

~~~sh
set -e
for k in protocol score data; do shasum -a 256 -c "$k.sha256"; done
python3 run.py
python3 details.py
python3 prove.py
python3 corrected.py
# Optional, requires rsvg-convert
python3 figure.py
~~~

In a separate copy use python3 prepare.py and sh forecast.sh to regenerate the input matrix and signed forecasts. The latter requires a C++17 compiler. Compare numerical values with tolerances across platforms. The optional patch.py documents how the standalone nonlinear solver kernel.cu and the predictor were adapted from R326.

There are four consecutive groups of 19 launch cases. The raw columns give case number, phase index, elapsed periods and eight pairs of complex Fourier coefficients in current and predecessor order. Each complex number is stored as real and imaginary parts and normalized by ring length. The eight spatial indices in order are q, r, 2q, 3q, 4q, 2q+r, 2r and 5q. The experiment uses r=2q, hence several labels coincide.

The forecast columns after case and period are complex amplitudes of the A³ and AB components at 3q followed by the six fourth-harmonic route columns of R326. In results.json rows stores the individual phase orders and masks. Ratios contains the signed route comparisons. Checks stores mixed-law versus original results. The endpoint ratio for phase order one compares the same AB coefficient at the third harmonic of the two laws.

The archived launch wrapper assumes the original device, dependency flags and expiration. For new authorized local CUDA simulations with cuFFT, select the assigned device and supply a fresh Unix deadline in seconds. This example repeats the first nineteen cases.

~~~sh
nvcc -arch=native -O3 -std=c++17 kernel.cu -o trial -lcufft
head -19 inputs.txt | ./trial "$DEADLINE" > repeat0.txt
~~~
