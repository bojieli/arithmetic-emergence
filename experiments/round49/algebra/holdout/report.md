# Can a pilot that never sees the operands unlock a moving product?

This follow-up was specified in [preregister.md](preregister.md) after the [five-site experiment](../report.md). The distinction under test is between a relative product carried by a wave and a product effectively supplied by the reference. Neither transmitting an answer-shaped reference nor scanning candidate labels is necessary. An absolute product of one packet with an unmarked hidden origin remains unobservable.

## Signal and controls

At each geometry let $p$ be the counter length, r the initial harmonic, $B=2\pi r/p$, $g=\gcd(r,p)$ and $q=p/g$. The reference is a single standard packet with no input word. The transmitter sends an untouched through pilot plus a rectangle arm prepared by walking $X^aY^bX^{-a}Y^{-b}$. Their common origin offset z relative to the receiver is varied over all p possibilities. The pilot knows neither a nor b and would be identical if the pair were replaced by another pair. The word is applied before launch at both time samples. The field obeys the same log equation on the same axial mesh as [round 48](../../../round48/alias/report.md), with $B$ changed also in the width and frequency formulas. The transverse circumference m is a multiple of p. Grid spacing is unity in each transverse direction, velocity .4 and time step .05.

Write $S$ for one cyclic shift. At the receiver, the two arrivals in the matched case are $S^zU$ and $S^{z+ab}U$ by commutation of the full dynamics with S. The receiver can route each of its fixed references over the identity or **one** square $C=S$. It observes only aperture-integrated cross terms $\langle V,C^j R\rangle$, $j=0,1$, in the non-neutral component of field and centered velocity. At each visible site these terms are obtainable by polarization, measuring the intensity of the sum and the individual intensities, then removing the product of the two visible means. No residue-resolved coefficient is needed in the decoder. A coherent beam combiner accessing corresponding internal states is an explicit experimental assumption. Without coherent overlap, the observed totals of isolated arms cannot supply this phase. The numerical kernel evaluates the equivalent inner products directly and exports only the sums. Cross terms are normalized by both tag norms to assess sensitivity, with the same positive scale in each path. The noiseless angle is independent of this normalization.

The two references have different requirements.

* The evolved reference is the nominal packet computed from the same nonlinear equation and receiver origin as in the first study. Only its visible energy centroid fixes the aperture, independent of the unknown word.
* The analytic reference uses the original Gaussian tag translated by $vt$, with the specified boost and analytic time derivative from the launch formula. It never propagates through the nonlinear dynamics. It uses the same aperture as the evolved reference. Thus the analytic **phase** standard has no dependence on a numerical solution. The aperture still uses a common visible trajectory.

Both references are independent of the transmitted labels. The analytic wave is a prepared reference at known harmonic, which requires knowing the period and having access to that harmonic. Neither the preparation nor the readout is a discovery of integer labels without prior structure.

## Fixed inversion

For normalized correlations $c_0,c_1$, form
$$Z=c_0+i\frac{c_1-c_0\cos B}{\sin B}.$$

For an analytic reference of a single real harmonic, $Z(S^k V)=e^{iBk}Z(V)$ for **arbitrary** V. Indeed, the two reference paths span one real sine-cosine plane in the hidden direction. Orthogonality removes all other harmonics, and the displayed transformation inverts the two projections, including any common phase drift. Provided the overlap is nonzero, the measured phase of $Z_{\rm signal}\overline{Z_{\rm pilot}}$ is exactly $Bab$ modulo $2\pi$ for matched launches. Round that angle to the nearest $2\pi/q$ multiple, then multiply its integer index by $(r/g)^{-1}$ modulo q. The decoder receives no operands and no true offset. When the reference evolves and generates harmonics, this exact projection identity need not hold. When only the signal amplitude changes, the unknown phase drift need not cancel even for the analytic reference. These are empirical controls.

This method reads at most $ab\bmod q$. The order of the cyclic action on the prepared state is q, and this subperiod is invariant throughout evolution. For a fixed pair and a uniformly random, unobserved offset z, the signal alone is uniform on the orbit, regardless of product. An independently shifted pilot leaves the same obstruction. A one-step relative pilot error biases every ideal decoded label by one. When a and b are independently uniform, $ab$ can be biased toward zero. Uniform-guess accuracy $1/q$ describes the prescribed raw phase decoder on ideal data. It is not an upper bound for a classifier exploiting the label prior.

For a conservative detector bound, let $\rho$ be the smallest observed complex magnitude over pilots and signals, and e the greatest observed absolute wrapped error relative to the ideal phase difference for the geometry. A perturbation of at most $\delta$ in each of the four **normalized correlations** displaces either complex vector by at most $\sqrt{2}\delta/\sqrt{1-|\cos B|}$ by the minimum singular value of the projection matrix. The two angle changes add. Consequently it suffices that
$$\delta<\rho\sqrt{(1-|\cos B|)/2}\,\sin[(\pi/q-e)/2]$$
when $e<\pi/q$. A zero reported bound means the test provides no guarantee. This is a worst-case detector perturbation bound, excluding errors in prior alignment or phase drift beyond those sampled. It is not a tolerance on unprocessed total intensities, which can be dominated by the neutral carrier.

## Audit and sample accounting

The signed domain has p consecutive integers centered at zero. Every pair and offset is included. Geometry and launch amplitudes are fixed before the trial loop. Numerically equal initial permutations are collapsed by walking the rectangle, then recombined into every pilot and signal trial. In particular, calibration offset z is accounted for by the group action. There are 93 independently computed preparation cases, not $p^3$ independent launches per geometry. Decoder predictions are formed from the two pairs of channel measurements before comparison with $ab\bmod p$. No time or channel is selected using the desired product. The controls include every independent pilot offset, in addition to the common offset tests.

A preliminary holdout run was interrupted after a range check exposed an implementation error. Applying C++ signed remainder to $z+p-x$ could return a negative index for $x>p$. The initial partial output invalid_first_pass.txt (`invalid_first_pass.txt`) is excluded from all analysis. The corrected code reduces x first and verifies that every shift is nonnegative, in range, and equals the word action at x=0. [audit.py](audit.py) compiles the exact corrected C++ path routine and a reproduction of the original routine in isolation. It verifies every tested a, b and x against the independent Python word and the exact product, and checks the ideal angle decoder for every offset and label. This change does not apply to the preceding five-site experiment, which already used a reduced twist. All retained field results come from a complete rerun of the unchanged protocol.

## Outcomes

At t=240 both references recovered every signed pair and common origin modulo the observable period q. For all four primary primitive launches, the analytic reference without pilot compensation gave **zero** correct labels at aligned origin. For the same launches with a common-offset pilot the analytic reference gave 8,784/8,784 correct, with all four passing the aperture criterion. These are combinations of symmetry-related measurements. There were no independent random trials.

| p | r | q | Correct full labels / cases | Tag in aperture | Analytic channel bound | Tag in aperture at 720 |
|---|---|---|---|---|---|---|
| 7 | 1 | 7 | 343/343 | 97.87% | .09479 | 35.75% |
| 11 | 2 | 11 | 1331/1331 | 97.63% | .07545 | 41.24% |
| 13 | 3 | 13 | 2197/2197 | 97.40% | .07723 | 40.73% |
| 17 | 3 | 17 | 4913/4913 | 97.7% | .04780 | 27.93% |
| 11 | 1 | 11 | 1331/1331 | 98.2% | .03945 | 84.46% |
| 10 | 2 | 5 | 590/1000 | 97.28% | .1781 | 33.19% |
| 20 | 4 | 5 | 2720/8000 | 97.28% | .1781 | 33.19% |

Channel bounds are rounded. Use the strict values in results.json (`results.json`) for certification. The nonfaithful rows use the canonical integer representative from 0 through 4 for the full-label score. The percentages depend on this lift and on the nonuniform product distribution. Across all rows an independently uniform pilot offset or no pilot with uniformly random signal offset gave exactly 1/q correct on the quotient. A pilot shifted by one relative to the signal gave zero correct. A 10% signal-tag amplitude increase left calibrated labels correct for both tested primitive periods. At t=720 every quotient still decoded, although only the lower-flux p=11 case met the aperture condition. The lower-flux launch also changes the chosen envelope width and frequency. The test does not isolate flux alone.

The analytic pilot corrects a shared drift by a known Fourier identity. The numerical content is the size and localization of the surviving overlap and the tolerance to prescribed mismatch. The prior group operation, common origin, phase reference, and known harmonic remain necessary resources of this implementation.

## Reproduce

Run `python3 run.py` here to rescore samples.txt (`samples.txt`) and `python3 audit.py` with a C++17 compiler for the independent path tests. The 18 columns of the archive are p, r, m, a, b, amplitude ratio, time, reference center, global reference energy and tag power, aperture reference and signal tag powers, two evolved and two analytic inner products, analytic reference power and aperture energy. The two archived extra times 360 and 600 are descriptive only. For regeneration from the authorized host run `python3 gpu.py` first. This uses device 3, CUDA double precision and a temporary SSH workspace. Alternatively compile [wave.cu](wave.cu) using nvcc with C++17 and expose one device, then feed rows from `gpu.configs()`.
