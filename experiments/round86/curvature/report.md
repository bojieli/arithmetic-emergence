# Which properties does the linear response fail to determine?

The same tuned checkerboard orbit and exactly the same linearized equation can give substantially different responses to a small launch error. We demonstrate this by changing the local nonlinearities while holding the graph, carrier values, local force and first derivative at those values fixed.

The R84 checkerboard visits signed magnitudes A = 84.7944954564049 and B = 35.207678554106884. Let a be the nearest signed sample and e = u − a. Around each sample, subtract .1 e²/a from the logarithmic force for the order-2 modification. For order 3 also subtract its cubic Taylor term −e³/(30 a²). These local changes are applied fully for |e| ≤ 2 and smoothly tapered to zero by |e| = 4. They define time-independent odd functions of the current local amplitude. The local changes and their derivatives vanish at the samples themselves.

## What this changes

At order 2 the derivative no longer changes to first order in a carrier displacement. The leading slope perturbation is −.1 e²/a². At order 3 it starts at cubic order. Canceling the second derivative also removes the second-order coefficient field responsible for part of the mean drift in R83. The direct cubic term survives at order 2.

These are deliberately engineered comparison laws. They encode two special amplitudes in the dynamics and lose the exact logarithmic extension identity. The arithmetic transport operations on the graph are retained. We did not test the arithmetic detector in these runs.

## Direct tests

We repeated the compensated shell in R84 without any distant copies or per-step mean cancellation. All 12 runs passed. Every updated site stayed within two amplitude units of a signed sample. With both N = 400 and 600, detunings −.1%, 0 and +.1%, the largest cycle RMS gradient error in any measured window was below .448%. The prior logarithmic rule had reached 56.50% in the outer band with detuning. In these alternatives the largest pointwise change of a normalized gradient relative to the corresponding tuned case was .0153 percentage point for order 2 and .000057 percentage point for order 3.

The peak absolute spatial mean was below 2.52 × 10⁻⁶ for order 2 and 7.41 × 10⁻¹⁰ for order 3. With tuned launch the order-3 mean was less than .045% of the order-2 mean for both sizes. A small mean in finite boxes does not settle stability. The time-varying slope can still amplify other spatial modes over longer intervals.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with both local binaries and logs. Full CUDA reconstruction uses `sh launch.sh 400` and `sh launch.sh 600` on cloudml GPU 2. In each binary, order 2 precedes 3. Within each order, launches are .999, 1, 1.001 times the carrier. Each uses 768 complete eight-tick averages, three rays and 122 samples per ray in little-endian doubles. The retained cycles are the last 256 of each 1,024-cycle post-ramp interval. Each log records sampled means every 32 ticks and a flag for any visit outside the Taylor patches.
