# Replay

Use Python 3 with the standard library.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 check.py
~~~

In a copy python3 prepare.py recreates the machine inputs and signed complex endpoint predictions from the three ring plans. The optional patch.py records the changes to the R311 CUDA solver. The standalone triad.cu is sufficient to simulate the model.

Data files named raw0 through raw3 are n32 cases. The n48 and n60 files have prefixes n48_ and n60_. The last index gives original law, coupling null, canceled mean and reversed mean respectively. Each row consists of case, launch index, period and eight normalized complex Fourier coefficients represented as real and imaginary parts, at q, k, l and 2q in current and predecessor order. At the initial period two extra columns supply Q and the interaction potential U. The last four values of each launch design are the soft amplitude multiplier, the high amplitude multiplier and the real and imaginary parts of the phase factor on the second high wave.

In results.json, pred and obs are signed complex values divided by the complex predicted original constructive endpoint for that group of four settings. The recorded ref is that complex divisor. The observables qdiff and udiff check spread in free energy and scaled interaction potential. The maximum residual of the phase-only control in the original-law group is evaluated against the optimized cancellation endpoint by check.py.

The original cloud scripts carry machine-specific restrictions. To simulate a new authorized local trial select the assigned GPU and provide a new Unix timestamp as the deadline. A single input line runs all 12 launch settings for one law and resolution.

~~~sh
nvcc -arch=native -O3 -std=c++17 triad.cu -o trial -lcufft
head -1 inputs32.txt | ./trial "$DEADLINE" > repeat.txt
~~~

The optional figure uses python3 figure.py and requires rsvg-convert. Only unmodified-law trajectories enter this graphic.

The Linux replay recomputes the original n32 complex predictions up to 3.38 × 10⁻¹² away from the archived values normalized to the constructive endpoint. This exceeded an initial 10⁻¹² portability check. The supplemental check now reports those discrepancies, bounds them by 10⁻¹⁰ and requires identical pass or fail classifications using the archived values. The frozen scoring code and 10⁻³ scientific threshold remain unchanged.
