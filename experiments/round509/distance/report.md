# R509 · Separation delays the phase-dependent drift

**The phase spread falls with separation, much more slowly at late times than the initial tail at the receiver.** At distance 300 the prepared B radiative component at the A center is zero to rounding, yet relative phase changes A's late slope by several ppm. Reversing B suppresses that spread. A comparably large, phase-independent mean drift seen by B at 220 diminishes with separation. Its sign at 300 is unresolved.

## Measurements

Repeat R504 without the gradient correction. Both relative rotations use all five right-clock translations. Observe the 40-unit aperture at t=900–1100, h=2, dt=.05. AB reads A near B, BA is the other end of the same experiment. Numbers are ppm, with means and population SD over the five preparations. As in R496, subtract the retarded point scalar and the trajectory-based kinetic prediction. The ratio is the mean observed minus scalar divided by kinetic, computed separately before averaging. Reversal reflects B's internal coordinate and conjugates the B detector.

| Clock | D | Ordinary residual | Reversed residual | Kinetic term | Ordinary ratio |
|---|---:|---:|---:|---:|---:|
| AB | 220 | −2.00 ± 13.98 | −2.09 ± .60 | −209.40 | 1.00969 |
| AB | 260 | −1.17 ± 7.68 | −1.20 ± .17 | −99.99 | 1.01159 |
| AB | 300 | −.69 ± 3.15 | −.70 ± .051 | −54.43 | 1.01273 |
| BA | 220 | +12.63 ± 1.15 | +12.63 ± .041 | −538.46 | .97655 |
| BA | 260 | +3.50 ± .19 | +3.50 ± .003 | −256.73 | .98635 |
| BA | 300 | +.94 ± .044 | +.94 ± .002 | −139.66 | .99323 |

At dt=.1 the BA means are +9.59, +1.01, −1.22. AB means are −4.43, −3.18, −2.37. Thus small absolute residuals and apparent percent-level ratio changes are comparable to temporal discretization. Replacing a linear reference with the isolated phase interpolated at predicted proper time changes each dt=.05 mean by less than .25 ppm. The maximum AB SD change switching to aperture 30 or 50 is .0022 ppm at dt=.05. At dt=.1 CB's SD, with a distinct receiver, falls from 24.55 to 7.72 to 2.57, or .575 to .067 to .010 for reverse.

## Two scales of phase dependence

For translation index j, report Fourier amplitudes 2|Σ δⱼ exp(−2πimj/5)|/5 for the residual. At dt=.05 the AB first harmonic is 19.10, 10.86, 4.46 ppm, retaining 57% and 23% of its initial-distance value. The second harmonic is 5.11, .350, .0258, retaining 6.85% and .50%. The latter decreases much faster. Neither trend follows the inverse-distance ratios .846 and .733 or their squares or cubes across all three distances. The first harmonic at dt=.1 is 17.33, 10.67, 4.46.

Compute the separate internal-counter k=1 and k=2 spatial amplitudes in the initial B field at the left center, after applying the launch scale. Normalize the discrete transform by 5 and take the Euclidean norm across the other internal index. At D=220 they are 8.98e−6 and 1.83e−8 respectively. Relative k=1 amplitudes at 260 and 300 are .0425 and zero to rounding due to R466's taper. The bound carrier k=2 ratios are .0400 and .00157. Sampling the same static profile using final separations and the local scale gives ratios .134 and zero for k=1, .0194 and .00049 for k=2. A constant multiplier of the direct central tail cannot reproduce the first harmonic. This comparison leaves open interaction with off-center fields, radiation arriving later, nonlinear response and distortion.

## Follow-up using archived phases

The first translation harmonic of A's phase, before subtracting any model, reaches 10 microradians at t=4, 44, 374 respectively at both timesteps. At t=50 the amplitudes are 180.14, 14.23, .022 microradians. At 300 the initial radiative edge lies about 18.64 units from the center and inside the tracking aperture. This test does not measure a causal front. windows.csv shows that the 300 first harmonic of the measured phase slope grows from .012 ppm over 0–200 to 4.50 over 900–1100. At 220 the corresponding amplitudes are 22.06 and 18.58. A late slope does not capture the delay or the much stronger separation dependence of accumulated phase.

## Replay

95 simulations including five rest controls on cloudml2 GPUs 1 and 2 in /public-tools/r509. Same binary as R496 and R504. To repeat in an empty directory use the R488 native profiles and these scripts with sh build.sh followed by sh launch.sh 1 and sh launch.sh 2 on free devices. sh harvest.sh retrieves full-cadence reduced trajectories and scores. compare.txt, rephase.txt, onset.txt and windows.csv are generated locally. rescore.py recovers 720 aperture-40 rates to 1.1e−14. The old 25-component axisymmetric sector, specific launch, and finite interval restrictions of R504 apply.
