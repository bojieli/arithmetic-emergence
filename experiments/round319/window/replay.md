# Replay

Use Python 3 and its standard library. In a copy run

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
~~~

The file reference.txt preserves the 648 observations from the earlier R315 n32 run. In raw.txt the first columns give case ID, launch row and period. Next come real-imaginary pairs for the current and predecessor Fourier coefficients at q, k, l and 2q. The initial row also gives Q and the instantaneous interaction potential. The scored complex output uses the final two coefficients and the complex denominator from schedule32.json.

Regenerate the forecast with python3 predictor.py in a copy. The 50-period integration step is the upper bound for each subinterval. Results at the original endpoint can differ slightly from the R315 independent quadrature due to the finer time integration.

For independent acquisition with CUDA and cuFFT, select the assigned GPU and provide a fresh Unix deadline in seconds. The machine-specific original cloud launcher has expired.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o trial -lcufft
./trial "$DEADLINE" < inputs.txt > repeat.txt
~~~

A supplementary acquisition uses fine.cu with the same input line and records every period in the six original crossing brackets. Use the same local command, replacing triad.cu by fine.cu and storing the output as fine.txt in a separate copy. For saved-data analysis use

~~~sh
shasum -a 256 -c finer.sha256
python3 brackets.py
python3 fine.py
python3 figure.py
~~~

The plot uses the original 200-period samples and requires rsvg-convert. Widths in the plot are rounded values from linear interpolation at those samples.
