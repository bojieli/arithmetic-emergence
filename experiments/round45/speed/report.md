# Which speed should a moving clock be compared with?

The strength of spatial propagation can be measured in **sites per update** without using the clocks on the moving object. At axial refinement six a standing-wave experiment gives 0.199998 W sites per update. A moving neutral wave packet gives 0.183315 and the mathematically earliest response gives one. Using those three speeds in the same slowing formula changes the carrier discrepancy from −0.0071% to +1.85% and −8.04%, respectively. Only the first measures the coefficient of the proposed continuum equation in this test.

## What the observer can identify

Use the real logarithmic wave of rounds 43 and 44. Prepare fields uniform in the central residue and all coordinates except X or W. This is an exact invariant sector. In direction i the remaining recurrence is

$$
u_{j,n+1}-2u_{j,n}+u_{j,n-1}
=ν_i^2(u_{j+1,n}+u_{j-1,n}-2u_{j,n})+Δt^2[0.1\log(\max(u_{j,n}^2,10^{-100}))-1]u_{j,n}.
$$

In the simulator $ν_i=c_iΔt/h_i$, with $h_X=1$, $h_W=1/s$ and $Δt=0.2/s$. The main runs set $c_i=1$. The estimator receives none of these numbers. It can count sites and updates, prepare a wave and measure signed field values. It presumes the spatial stencil and a common onsite force. This is independent of the two clock phases but still presumes access to a common update counter.

Changing every $h_i$ and $c_i$ by the same factor leaves every sample unchanged. An external speed in length per time therefore needs an independent choice of units. Comparing $ν_X$ and $ν_W$ alone also cannot distinguish unequal physical speeds from unequal edge lengths. For a smooth continuum interpolation, the coefficient $c_i$ gives the characteristic speed along i because the onsite term has no derivatives. Only W is spatially refined here.

## Two calibration methods

**One-step mode contrast.** Use a periodic line of 20 sites along X or $121s$ along W. Prepare two equal initial frames $x_j=A\cos(2πfj/N)$ and record the next frame y. Project its change onto x,

$$
R_f=\frac{\sum_j x_j(x_j-y_j)}{\sum_j x_j^2}
  =4ν_i^2\sin^2(πf/N)+K.
$$

If f is coprime to N, the field samples are permutations of the same list. The unknown onsite contribution K is identical for each such mode. Fit the slope against $4\sin^2(πf/N)$ from the lowest and highest coprime modes below Nyquist and test the middle one. This is an exact spatial dispersion measurement at preparation. No sinusoidal time dependence is assumed. It gives 0.2 along W and $0.2/s$ along X with errors below $10^{-11}$. Changed propagation coefficients 0.63 and 1.34 at step 0.15 and unit spacing return 0.0945 and 0.201 for two amplitudes. Independent Gaussian noise of standard deviation 0.001 on y gives median fractional errors of 0.011% along W and 3.30% along X at s of six in 100 repeated draws. The X step response shrinks under time refinement.

**Temporal dispersion.** Measure 16 interpolated sign changes on each of three standing waves with repeating spatial patterns $++++$, $++--$ and $+-+-$, at unit amplitude and equal initial frames. These profiles have Laplacian eigenvalues 0, 2 and 4 for the positive spatial difference. Each remains in its own one-dimensional sector because all site magnitudes coincide. This check uses cycles divisible by four, such as X of length 20 and W of length $120s$ instead of $121s$. A single repeated cell suffices. Fit the period T in ticks from crossing number. For a linear harmonic the temporal symbol is $4\sin^2(π/T)$. Take the square root of its slope between spatial eigenvalues zero and four. The nonlinear oscillations have harmonics, so this second method is approximate. On W the relative error falls from −0.0325% at s of one to −0.00092% at s of six.

## Direct propagation gives several speeds

Use a longer X cycle of 120 sites to delay wraparound during packet tests. W retains its native length. For a unit displacement at the origin in two equal frames, locality gives first response $ν_i^{2d}$ at tick d along a unique shortest path. Thus the exact microscopic support moves one edge per tick regardless of nonzero coupling. This is five times the inferred coefficient on W and $5s$ times on X. The first signal can be too small even for double precision. At s of twelve along W, the expected front at 300 sites is $0.04^{300}$ and the first nonzero floating-point sample occurs at tick 372. The script records the numerical onset separately from this analytic argument.

Fit threshold-crossing tick against sensor index at simulator distances 10, 15, 20 and 25, and invert the slope. At s of six on W, thresholds $10^{-10}$, $10^{-5}$ and 0.001 yield 1.035, 0.949 and 0.900 times the inferred coefficient. Some coarse runs miss a threshold within the 35-unit record. Neither high sensitivity nor a chosen threshold guarantees a continuum speed measurement.

For a finite packet launch two identical frames of $\exp[-x^2/32]\cos(kx)$ with $k=1.45/\sqrt{h_i}$ in simulator units. This splits into two counterpropagating pulses. Fit the squared-field centroid of the positive half over simulation times 15 to 35 using site and tick counts. As s increases from 1 to 6, W speeds rise from 57.90% to 91.66% of the fitted coefficient. At s of 12 the W ratio is 95.75%. X stays near 57% because the X mesh is fixed. This neutral experiment does not test transverse transport of the nonzero residue tag.

The launch family increases physical wave number while decreasing phase per edge $κ=kh_i$. This reduces the relative importance of both an onsite frequency and lattice dispersion. As an exploratory propagation-only estimate, linearly extrapolate speed in sites per tick against $κ^2$ to zero using successive triples of W refinements. The intercepts are 0.19738 at (2,3,4), 0.19877 at (3,4,6) and 0.19948 at (4,6,12). This trend depends on the preparation sequence. The nonlinear rule alone supplies no exact extrapolation law.

## Independent comparison with the moving phases

The script embeds the endpoint displacements converted to site counts, elapsed update counts and two measured phase-rate ratios from round 44's moving tagged launches. Divide the mean W speed by each independently inferred reference speed to obtain β. Compare both phase ratios against $\sqrt{1-β^2}$, using the mean speed here in place of the time average of instantaneous slowing. At refinement six the measured drift is 0.079894 sites per update. The temporal dispersion measurement yields carrier and tag errors of −0.00706% and −0.01211%. The one-step spatial estimate gives −0.00724% and −0.01229%. These are conditional checks of an axial comparison. The slowing formula and the initial boosted profile are hypotheses supplied to the experiment. No direction-independent relativistic law follows from them.

Run `python3 run.py` to regenerate `results.json` using the standard library. The probe dynamics are rerun. The tagged clock measurements are fixed inputs from the separate round 44 solver.
