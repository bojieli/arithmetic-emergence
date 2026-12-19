# Replay of the field energy calculation

## Five-cell counterexample

From this directory, use Python 3 with the standard library.

~~~sh
set -e
shasum -a 256 -c exact-protocol.sha256
python3 exact.py
python3 certify.py
shasum -a 256 -c exact.sha256
~~~

The [proof and formulas](exact.md) are independent of the GPU tests. The four-tick counterexample motivated the fixed-duration experiment. The interval calculation was added after the initial two-precision calculation.

## Recompute the spatial audit

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c scoring.sha256
shasum -a 256 -c independent.sha256
shasum -a 256 -c independent-data.sha256
shasum -a 256 -c data.sha256
python3 run.py
python3 review.py
python3 check_independent.py
python3 figure.py
~~~

The primary scores are in results.json and independent-errors.json. The final graphics command needs rsvg-convert. The scoring itself uses only the Python standard library. All files needed to score the stored data are in this folder. The frozen launch and scoring manifests were completed before the GPU calculation. Local hashes provide file-integrity checks without third-party time stamps.

## Independent inputs

The C++17 free launch energy check uses python3 prepare.py --verify. It computes the launch spectra by explicit Fourier sums in X and W and diagonalizes the remaining five-cell matrix. This is independent of the solver's FFT implementation.

The independent early trajectory in independent.py uses NumPy. It runs locally from this directory and prints JSON. The original run used NumPy 2.5.4 and one CPU thread on the cloud host, through python3 cpu_replay.py. Its --verify option repeats the remote computation and checks exact numeric equality. The initial wrapper encountered an indentation error in independent.py before generating data. The initial metadata is retained as independent-original.sha256. The corrected file, inputs and predictions were frozen before the GPU acquisition. This check uses a different Fourier gauge, direct recurrence and the two-sign expression for the Floquet energy. It compares a traveling angular source under both interactions through ticks 0, 4 and 8.

## Repeat GPU acquisition

Use a fresh copy of this directory without raw files in an environment with permission to run CUDA on GPU 1 of cloudml. The launcher sends source text to a fresh temporary directory with CUDA_VISIBLE_DEVICES=1 and deletes the compiled files upon exit. It links double-precision cuFFT and uses the native GPU architecture. A batch reuses the same solver process. Future runs can omit the original --bounded deadline option.

~~~sh
set -e
python3 prepare.py --verify
python3 compile.py
python3 acquire.py
python3 run.py
~~~

The script skips raw cases already present. With --pilot it submits only six pending cases. The original protocol includes a fixed acquisition deadline, so a full future run may include extra final controls. The original frozen scorer expects the entire launch list unless --partial is requested. Different compilers and devices can change floating-point reductions.

## Raw records

Each rawI.txt corresponds to schedule entry I. There is one row per tick. A report row every 4n ticks adds spectral and potential measurements. The final row includes a virtual update for the local work integrand. Only terms before the final row are integrated. The [methods](methods.md) define $p_t,p^+,\delta v,A,B,w,F$ and the positive bare spatial operator L.

The first two columns hold case and tick. The next seven sum the angular kinetic, angular cross-time gradient, angular nonlinear work, angular periodic modulation, each signed angular action and the instantaneous total nonlinear potential, before spatial area multiplication. The next twenty are ordinary-field sums in the order used in local.cuh. With $d=B\delta v-A h e_t^2p^+$ and $g_i=\sum_j(w_j-w_i)K_{ij}(v_i-v_j)$, the first ten are $p_t,p^+,\delta v,F,p_t^2$, the cross-time gradient contribution, $p^+F,dLv,g_i,x_t$. The last ten are $wp_t^2,wp_t$, the masked gradient, $wF,wp^+,wp^+F,wdLv,wLv,g_i\delta v,w$. These cross-time gradients already include the averaged coefficient and the spatial difference scale.

At report ticks the eleven extra values are the global peak scaled field bound, peak absolute ordinary mean, averaged centered interaction, averaged sixth-power term, averaged centered spatial term, and pairs of spectral energies for ordinary, first angular and second angular sectors. Each pair splits nonzero spatial eigenvalues from the zero eigenvalue. The angular zero-eigenvalue entries vanish. The spectral values already include area and counter weights.

For the supplementary check of the volume-dependent projection, run python3 projection.py after scoring to write projection.json. A detached standard-library check of the main results is available via python3 portable.py. It verifies all three launch, scoring and data manifests and replays the unmodified scorer.
