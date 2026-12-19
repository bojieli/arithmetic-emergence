# Reproduction

Run in this directory with Python 3 and a C++17 compiler. All calculations except the optional new full graph run use only local CPU resources. The primary clock calculation takes a few seconds. The direct 6,400-site propagation is the most expensive supplementary calculation.

```sh
python3 run.py
python3 gpu.py
python3 resonance.py
python3 bloch.py
python3 periodic.py
python3 eigen.py
python3 gap.py
python3 verify.py
```

For a new full graph check, use `python3 gpu.py --generate` only with authorized SSH access to GPU 1 on cloudml. The archived gpu.txt supplies independent full-graph traces without requiring any remote access. The GPU comparison uses the same periodic background history and initial quadratures as the CPU simulation and independently implements every edge of the full tangent update. An initial run failed the agreement check because subtraction by five Y steps could yield a negative counter remainder. Increasing the positive modular offset from 25 to 50 corrected all allowed x values. The reported run is the corrected implementation. The GPU does not solve the nonlinear boundary-value problem independently. The CPU code checks that problem by substitution at every site, parity and tick.

The [internal protocol](protocol.md) and the original tuning data prior.json have integrity hashes, without independent time certification. The resonance search and induced zero-mode frequency are follow-up analyses. The clock, sideband and finite-box tests share one microscopic equation.

* response.py constructs the nonlinear periodic background and performs a separate residual check.
* run.py compiles probe.cpp in a temporary directory, computes primary results.json and writes the independent check inputs and CPU traces in gpu_input.json. Arrays of endpoint quantities follow ticks 64, 256, 1024 and 4096. In the file mode 0 means π/10 and mode 1 means π/5. Odd rate divides by the drive parameter and elapsed time. Even rate divides by the squared parameter and elapsed time.
* gpu.py recomputes gpu.json from gpu.txt, comparing all four observed parity and position combinations through 4,096 ticks.
* resonance.py finds near-degenerate Bloch wavenumbers and the leading paired splitting. bloch.py tests each source amplitude on the 40-site periodic modulation. periodic.py builds the corresponding direct 6,400-site code from bloch.cpp, with ordinary periodic boundaries.
* eigen.py constructs the Fourier transfer matrix directly and estimates selected left and right eigenvectors. gap.py compares the projected static stiffness with an independently evaluated small multiplier angle in that matrix.
* verify.py compares the analytic phase derivative with the direct time recurrence at all prescribed endpoints, tests the bounds at every fourth tick, and checks the other validation thresholds.

To regenerate the illustration, run `python3 figure.py` and `rsvg-convert clock.svg -o clock.png` after the calculations. PNG conversion uses librsvg.
