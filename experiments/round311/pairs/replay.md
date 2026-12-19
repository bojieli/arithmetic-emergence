# Replay

Use Python 3 and its standard library.

~~~sh
set -e
for name in protocol scoring data; do shasum -a 256 -c "$name.sha256"; done
python3 run.py
python3 diagnostic.py
python3 summary.py
~~~

The three plan files preserve launch inputs from R296 and R306. In a copy, python3 prepare.py regenerates the three input matrices. The n32 files are named raw0 through raw3. The n48 and n60 files are prefixed with n48_ and n60_. In each case the last digit 0, 1, 2 or 3 denotes original law, coupling null, cancellation or reversal of mean acceleration.

Raw rows contain case number, launch index, period and eight real-imaginary pairs. The pairs are current and predecessor slices of the spatial Fourier coefficients at q, k, l and 2q, normalized by ring length. Launch indices 0 to 5 encode soft-only, high-pair-only and all three with phase factors 1, −1, i and −i on the second high wave. Indices 6 to 11 double every input.

In results.json, k=0 and 1 select isolated soft and high sources. Indices 2 and 3 give the corresponding estimates from the four combined phase settings. Complex amplitudes are pairs of real and imaginary numbers in the positive-branch rotating frame. The field reconstruction tests the fit to all four observed outputs relative to the smaller observed component. The floor is twenty times the corresponding peak from the zero-coupling control.

The archived launcher scripts depend on the original remote hosts, inter-job dependency markers and UTC expiration. For a fresh authorized local CUDA simulation select the assigned device, install cuFFT and supply a future Unix timestamp as the deadline. The example repeats the original-law n32 launch group.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o trial -lcufft
head -1 inputs32.txt | ./trial "$DEADLINE" > repeat.txt
~~~

The optional figure uses python3 figure.py and requires rsvg-convert. The first acquisition of the n32 reversed control was interrupted over SSH. Its incomplete raw3.try0 has been retained. The full rerun of the same input, raw3.txt, is the only file used for this comparison.
