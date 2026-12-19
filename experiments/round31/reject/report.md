# Rejecting direct inputs with a passive parity filter

A receiver tuned to label 5 also responds to an incoming operand 5. We test whether sending two simultaneous, sign-controlled copies through identical nonlinear fields can suppress this direct signal. All springs are fixed and reciprocal. There is no relaunch, subtraction after measurement, or time-dependent gate.

## Principle

Let u₊ and u₋ be two colocated nonlinear field components. Both start with the same neutral seed. The two nonzero operands in u₋ are multiplied by −1 relative to u₊. Each receiver v_q is coupled to both inputs with equal strength and therefore responds to their average e = (u₊ + u₋)/2. A linear signal that changes sign cancels. A contribution proportional to the product of both operand amplitudes and the conjugate seed has unchanged sign. Its internal label is r + s − 0.

This argument is a parity selection rule. It does not require a truncated power series for the logarithm. When the initial difference component changes sign, the two input fields exchange places and the receiver stays unchanged. With no seed the odd initial state remains odd under the nonlinear dynamics and the receivers stay zero. With a seed, all even contributions can pass, including unwanted harmonics. In particular, the filter cannot identify the history of a label that is already even at launch.

## Model

For n grid steps per axial unit, h = 1/n, δ = h², p = 12n², define A = Δx + 0.75 Δ₀. The axial difference follows (j,l) → (j+1,l+n/2) on the internal circle of p sites. In sheared coordinates (j,l−jn/2) these are ordinary local edges. Define the nearest-neighbor internal difference

    Δq v(l) = [exp(−2πiq/p) v(l+1) + exp(2πiq/p) v(l−1) − 2v(l)] / δ².

The three initially empty receivers q = 5, 6, 7 have fixed phase advances. The equations are

    u±,tt = A u± − (1.2 − 0.1 log|u±|²)u± − Σq b(x)(u± − v_q),
    v_q,tt = A v_q − 1.7 v_q + 22 Δq v_q + b(x)(e − v_q).

The coupling b(x) = 0.12 cos²[π(x+18)/16] on |x+18| < 8 vanishes elsewhere. Energy convention assigns unit weight to each input and weight two to each receiver, or equivalently half weight to each input and unit weight to receivers as in the code. With the latter choice, each coupling energy is b(|u₊−v_q|² + |u₋−v_q|²)/4. Thus the average is implemented by passive local springs. When u₊ = u₋ the equations reduce exactly to the previous single-input model. This is the matched baseline.

Each label k in (0,r,s) has respective amplitude a = (1,0.3,0.3) and velocity v = (0,0.2,−0.75). The launch data and their time derivative use the internal character exp[2πik(l−jn/2)/p] times

    a exp(−0.05 γ² (x + 16v − vt)² + iγω(t − v(x + 16v))),
    γ = (1 − v²)^(−1/2),    ω² = 1.3 + 3 sin²(πk/p)/δ² − 0.2 log a.

The deliberate phase-error controls replace the minus sign by −exp(iε) for both operands. Swapping the operands reverses which label travels rapidly toward the receivers, with no change to the launch rule.

## Fixed decision rule

At t = 84 choose the receiver with the greatest integrated total squared amplitude at x < −26. The decision uses neither Fourier coefficients nor operand labels. Exact ties give no result. This rule has no noise floor and can score a tiny signal as a win. Fourier diagnostics in the JSON separately check the intensity fraction in the desired channel, called purity, and the fraction of that channel within five axial units of its centroid, called compactness.

## Two-path results

At h = 1/2 the matched baseline gives label 5 for both (1,5) and (2,5). With opposite signs these become 6 and 7 respectively. For (1,5) downstream intensity at port 5 falls from 0.020785 to 1.59 × 10⁻⁹ while port 6 changes from 0.00017068 to 0.00017058. For (2,5) the corresponding port 5 suppression is from 0.021023 to 3.64 × 10⁻¹³, and port 7 retains 0.00005788. These are ideal deterministic numbers without noise. The sign filter also correctly handles swapped (5,1) and (5,2), although their absolute signals are much weaker. The direct-only and seed-free controls give zero receiver output.

At h = 1/4 the same two main decisions hold. Target intensities integrated over their entire receivers, normalized to total initial input intensity, are only 9.78 and 4.67 parts per million. Compactness falls from 99.1% and 97.7% at h = 1/2 to 93.9% and 74.9%. Thus signal strength and shape remain sensitive to resolution. Phase errors of 0.01, 0.05 and 0.1 radians preserve both decisions on the coarse grid. An error of 0.2 radians spoils both. Halving the time step for (1,5) changes the desired downstream signal by 0.39%.

**The two-path filter fails to reject an even difference.** For (1,6), label 5 is also accessible through 6 − 1 + 0. At h = 1/2 port 5 beats port 7 by 102.36 to 90.82 in millionths of raw downstream intensity. At h = 1/4 port 7 wins narrowly, 35.66 to 34.93. The competing mode is consistent with difference generation, although the readout does not identify a unique interaction pathway.

## Three simultaneous phase settings

To address this failure, keep the same springs and receivers but use three nonlinear components indexed by θ = 0, 2π/3, −2π/3. Multiply each nonzero operand by exp(iθ) and the seed by exp(2iθ). The receivers respond to the mean of the three inputs. Relative energy weights become 1/3 per nonlinear field and one per receiver. All paths evolve together from the start.

A direct operand carries phase exp(iθ). The sum term has phase exp[i(1+1−2)θ] = 1. The difference term has phase exp[i(1−1+2)θ] = exp(2iθ). Only the sum of these three examples survives averaging. The cyclic permutation symmetry selects phase order zero modulo three, which also admits many other contributions. In particular twice one operand minus the seed passes. This construction supplies the phase code, three synchronized inputs and a restricted receiver alphabet. It does not insert the numerical sum into the dynamics.

For (1,6) at h = 1/4 the three-phase encoding reduces port 5 from 34.93 to 0.000200 in millionths of raw downstream intensity, while port 7 remains at 35.66. At h = 1/2 it gives 90.93 at port 7 and 0.000061 at port 5. Applying a phase error of ±0.05 radians to the two rotated paths' operand phases preserves the coarse-grid readout with a smaller lead over port 6. Omitting the seed gives only roundoff, below 10⁻³¹ raw downstream intensity. The decision rule nevertheless assigns a port in this case, illustrating the need for detection thresholds.

## Additional input pairs

After fixing the three-phase code, I tested all three protocols at h = 1/2 on eight additional ordered pairs, (3,2), (4,1), (4,2), (4,3), (−1,6), (−1,7), (−1,8) and (−2,7). The baseline readout matched five of eight sums, while both sign coding and phase coding matched all eight. For the three cases with an input already in the receiver band, the scores were 0/3, 3/3 and 3/3. These are deterministic comparisons on a designed set. They are not estimates of population accuracy. The three-phase rule also matched all ten initial exploratory pairs on this grid.

The weakest three-phase lead on the additional set was for (4,3). Port 7 reached 23.951 versus 23.810 for port 6, a margin of only 0.59% relative to the runner-up. Doubling 3 is allowed by the phase selection rule and produces 6. A separate refinement check is essential before interpreting this near tie.

The three-phase (4,3) readout remained 7 on refinement. At h = 1/3 the downstream signals for 7 and 6 were 26.24 and 5.38 respectively in the same units. At h = 1/4 they were 25.71 and 3.98. The winning label persisted, while its margin changed substantially.

## Reproduction and scope

Run `python3 run.py` with Python 3 and a C++17 compiler. Each JSON configuration lists r, n, time subdivision, shifted stiffness, peak coupling, seed amplitude, mask (3 for both operands or 2 for the second alone), duration, box half-length, layer center, layer radius, s, and phase error in radians. Negative error denotes an equal-sign baseline. An appended 3 marks the cyclic version in `cycle.cpp`. The two-path version uses `sort.cpp`. We use centered differences, leapfrog with Taylor startup, time step h²/subdivision, zero axial endpoints and a floor of 10⁻¹⁰⁰ in logarithms. The axial index shift uses floor(n/2) for the odd grid, consistently canceled by the launch character. Across 77 runs, sampled relative energy drift stayed below 0.00053 and charge drift below 5 × 10⁻¹³.

The demonstrated function is selective transport with engineered input phase symmetry. All cases use different operand labels, the same velocity ordering and a finite band of outputs. Noise, unequal path delays and repeated operations remain untested.
