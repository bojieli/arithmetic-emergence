# Replay

Run in this directory with Python 3 and its standard library.

~~~sh
set -e
for name in protocol score data; do sha256sum -c "$name.sha256"; done
python3 run.py
# Optional with rsvg-convert
python3 figure.py
~~~

In a separate copy, python3 prepare.py regenerates the design, inputs and signed work predictions from the analytic transfer matrices. The scored data use the frozen design and forecast files. Numerical forecast values can differ across systems at rounding level. The design and predictions were frozen before the simulations. run.py implements the criteria in the design. Its hash was recorded after the first two batches had completed and before inspecting any measurements.

Use the archived standalone CUDA solver in an authorized environment with cuFFT. Select the assigned GPU and pass a future Unix timestamp in DEADLINE. The launcher in the archive includes the original host and predecessor marker. The following example reproduces the first five conditions.

~~~sh
nvcc -O3 -std=c++17 -arch=native triad.cu -o trial -lcufft
head -5 inputs.txt | ./trial "$DEADLINE" > repeat0.txt
~~~

Each raw file groups five preparations of the same triad. The order is driven, half amplitude, static ticks, coupling null and reversed coupling. Within a preparation, the six phase offsets of 0°, 30°, 60°, 90°, 120° and 150° each have a positive and opposite seed. The first three columns are global preparation index, phase row and period. The next six columns are the uniform, q, remaining low, k, k+q and remaining high free energies, including both spatial signs. The low band extends through index 2q after removing original modes. The remaining measurements give the potential multiplied by n², current and predecessor complex Fourier coefficients at q and peak absolute smoothed field. All energies are per site.

Results store odd-in-seed work in the order k,k+q,q. The fields ratio and ratio_all give the sum of three or all free changes divided by target signed action. to_q uses target work in the denominator. Zero forecast phases enter the absolute error and action spread tests and are excluded from the ratio test. The reported threshold for detection uses twenty times the largest corresponding null response across phases.

Run python3 details.py after run.py for per-label changes, measured angle comparisons and the locations of the largest errors. For transparent provenance, the published score script checks every supplied trajectory. The optional figure uses the original coupled cases only.
