# Replay

Use Python 3 and its standard library. Hashes exclude optional rendered figures and the derived curves file.

~~~sh
set -e
for i in protocol score signed finite data; do shasum -a 256 -c "$i.sha256"; done
python3 theory.py
python3 run.py
python3 compare.py
python3 expansion.py
python3 validate.py
python3 finite.py
# Optional with rsvg-convert
python3 figure.py
~~~

The optional audit recompiles the CPU version using C++17. Run sh audit.sh and then python3 compare.py in a copy. The published comparison uses the archived CPU output. Small numerical differences are expected across compilers.

For a fresh authorized run, python3 patch.py and python3 prepare.py in a copy regenerate the CUDA solver and input matrix. The original wrappers depend on the assigned host, predecessor and cutoff. This example repeats the first four batches with a fresh Unix deadline in seconds, a selected GPU and cuFFT.

~~~sh
nvcc -arch=native -O3 -std=c++17 transfer.cu -o trial -lcufft
head -4 inputs.txt | ./trial "$DEADLINE" > repeat0.txt
~~~

Each raw file contains four consecutive batches. Columns are batch index into plan.json, row, elapsed periods, mean kinetic Q, q energy, other low, lower tones, upper tones, remaining high, interaction potential multiplied by n², then current and predecessor complex Fourier values at q as real and imaginary parts and peak absolute smoothed field. Q includes both spatial signs. Rows 0 and 1 are aligned and quarter-turn aligned. Rows 2 through 11 have randomized pair phases. Inputs are initial coefficients, with complex conjugates implicit. audit.txt has row, period, current and predecessor at q, q energy and cumulative projected work.

For each case, a, b and c in results.json give endpoint means of aligned, quarter-turn aligned and random ensembles. Contrast subtracts c from a. Energies in these fields are changes from launch divided by the launch free energy. The budget comparisons use the same order a, c and contrast. Ratios of a and c refer to their means. The rank statistic assumes exchangeability under a sharp null and is descriptive because the launch phases were chosen deterministically for a and generated randomly for c. It measures rank extremeness against that specified null.

The files signed.json, predictions.json and finite_predictions.json contain pre-acquisition approximations from the finite-order calculation. In a separate copy without results.json or curves.jsonl, validate.py and finite.py regenerate the two prediction summaries. After running run.py these same scripts produce diagnostics.json and finite_results.json. They use the same frozen coefficients. Expansion prediction times are period 32768. The generated curves.jsonl only reorganizes the archived measurements and is unnecessary for archival replay.

The optional secondary checks are python3 variance.py for the randomized ensemble moments, python3 sensitivity.py for the generator derivative identity, and python3 support.py for the signed-label enumeration. The primary test was frozen before acquisition. The fourth-order and energy-correction tests were specified separately after the 32-period CPU projection comparison and before the long GPU runs. The signed-label enumeration was performed after observing the deleted-upper control.
