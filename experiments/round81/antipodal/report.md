# An exact source symmetry can exclude the uniform mode

A positive Gaussian with a distant negative copy can keep the spatial mean exactly zero in the unchanged evolution law. In our two boxes this suppressed most of the delayed gradient error. It requires a prepared source pair and a symmetry of both initial samples.

## Construction

For an even cubic torus let H = N/2 and take

    R(x,y,z) = (H − 1 − x, H + y, H + z) modulo N.

R is its own inverse. In the counter-neutral subspace it preserves the axis and five-step edges. For the tested sizes H is even. Therefore the parity of x + y + z changes under R and both checkerboard samples obey u(Rp) = −u(p). If g is the unit positive Gaussian centered at the origin, set the applied density to g(p) − g(Rp). It is also odd under R.

The spatial update commutes with R and the onsite term is odd, including its numerical cutoff. Induction over ticks gives u(Rp) = −u(p) forever in exact arithmetic. Summing in pairs cancels the mean. No projection is needed. On the two transverse axes we also exploit separate reflection symmetry about zero. Store x from −H/2 through H/2−1 and transverse y,z between 0 and H. Crossing the x boundary reflects at a half-step, negates the field and maps y,z to H−y,H−z.

## Measurements

The two sizes, three background gains, Gaussian profile, ramp, duration, gradient and timing agree with R80/longdetune except for the compensating density. The pair response is compared to a single free-space inverse-square prediction without image corrections. At the positive x ray, worst cycle RMS over the final 8,192 post-ramp ticks changed as follows.

* For N = 400 and −.1%, +.1% offsets, 4.935% fell to 2.138% and 17.142% to 2.156%.
* For N = 600, 20.457% fell to 1.717% and 5.434% to 1.798%.
* At exact tuning the errors were 1.315% and .927%. The latter exceeds .652% for the original balanced source.

All four predeclared reductions exceeded 30%. Across the positive and negative x rays and positive y ray, including all 24,576 post-ramp ticks, the worst errors were 2.167% or less for N = 400 and 1.835% or less for N = 600. Changing the distant source changes the local field even at exact tuning. The algebraic protection is restricted to the mean.

In particular the first transverse mode cos(2πy/N) also changes sign under R and obeys both transverse reflection symmetries. It can grow even with this constraint. The R82 infrared study finds large first-mode amplification in a much larger box under the same detunings. Neither this source construction nor per-step mean removal generally protects the long-wave spectrum.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The baseline comes from round80/projection/compare.json. For each N the binary layout is three gains .999, 1, 1.001, 24,576 post-ramp ticks, three rays +x, −x, +y, then six sample indices 39,41,49,51,59,61. Samples are little-endian doubles. Full CUDA repetition uses `sh launch.sh 400` then `sh launch.sh 600` on cloudml GPU 2.
