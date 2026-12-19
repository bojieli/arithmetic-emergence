# Replay

Use Python 3 and the standard library. The figure uses rsvg-convert.

~~~sh
set -e
for k in protocol score data; do shasum -a 256 -c "$k.sha256"; done
python3 run.py
python3 vertices.py
python3 symmetry.py
~~~

The 80 launch conditions in schedule.json and inputs.txt come from prepare.py. The C++17 predictor compiled by forecast.sh generated forecast.txt before any nonlinear measurement. In a copy, use python3 prepare.py and sh forecast.sh to regenerate those inputs. Compare numerical values with floating-point tolerances across platforms.

The forecast columns give case number and elapsed periods followed by six complex quantities as real-imaginary pairs. In order these are the B² source, the two A²B routes and the three A⁴ contributions. Within each set the ordering is 1+3, 2+2 and direct, where applicable. The B² term uses 2+2 alone.

Four raw files hold successive groups of 20 cases. A row identifies case, phase index and elapsed period, followed by two consecutive complex Fourier coefficients per readout label. Each coefficient is a real-imaginary pair divided by ring length. The eight labels are q, r, 2q, 3q, 4q, 2q+r, 2r and 5q. Repeated labels in an exactly matched launch give the same value. Results store the selected phase orders 0, 2 and 4, after projection onto the positive temporal coordinate. The matched free-control observations enter the floor calculation.

The archive includes the standalone nonlinear solver routes.cu. The optional patch.py records how this solver was adapted from R306. It is unnecessary for replay. The original remote launch wrapper uses expired allocation settings and an inter-job dependency. For a fresh local CUDA simulation with cuFFT on an assigned device, supply a future Unix timestamp as the deadline. Repeat as needed on the remaining groups of 20.

~~~sh
nvcc -arch=native -O3 -std=c++17 routes.cu -o trial -lcufft
head -20 inputs.txt | ./trial "$DEADLINE" > repeat0.txt
~~~

For the supplementary route comparisons and graphic, use

~~~sh
shasum -a 256 -c ratios.sha256
python3 ratios.py
python3 limit.py
python3 figure.py
~~~

The stored limit.txt contains the separate long-wave coefficient sequence. To regenerate in a copy use python3 limit.py --recompute. It reuses the C++ recurrence on the input matrix generated inside limit.py. This is a check on the formal asymptotic rather than another nonlinear simulation.

The optional python3 summary.py command groups the scored checks by resolution and control type.
