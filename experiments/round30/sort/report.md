# Can a fixed set of local receivers separate different sums?

## How the receiver works

One nonlinear input field drives three initially empty linear fields. Every receiver couples at all times through the same reciprocal springs. The apparatus contains three candidate labels q = 5, 6, 7. The equations do not take the desired output as a setting. Each receiver adds a **nearest-neighbor** spring around the internal circle. The spring favors a fixed phase advance of 2πq/p per edge, where p counts internal sites. There is no Fourier projection in the evolution.

Write h = 1/n, p = 12n² and δ = h². The ordinary internal difference is Δ₀. The shifted difference is

    Δq v(s) = [exp(−2πiq/p) v(s+1) + exp(2πiq/p) v(s−1) − 2v(s)] / δ².

The axial difference Δx follows edges (j,s) → (j+1,s+n/2) and their inverses. In the equivalent coordinates (j,s−jn/2) these are ordinary nearest-neighbor edges. Set A = Δx + 0.75 Δ₀. The equations are

    u_tt = A u − (1.2 − 0.1 log |u|²)u − Σq b(x)(u−v_q),
    v_q,tt = A v_q − 1.7 v_q + D Δq v_q + b(x)(u−v_q).

The spring coefficient is b(x) = 0.12 cos²[π(x+18)/16] within |x+18| < 8 and zero outside. The default shifted stiffness is D = 22. Each additional quadratic energy term is nonnegative, with spring energy b|u−v_q|²/2 and internal gradient energy D|exp(−2πiq/p)v_q(s+1)−v_q(s)|²/(2δ²). The static apparatus supplies no explicit time-dependent drive.

A label k in receiver q incurs the extra squared frequency

    4 D sin²(π(k−q)/p) / δ².

At k = q the penalty vanishes. The nearest competing label incurs about 6.03 at fine spacing. This detunes the unwanted response. The strength and width of the transmitted band still depend on the incoming frequencies and interaction length. The added linear fields, their mass coefficient, stiffness and candidate phase advances are engineered assumptions. In particular the high internal stiffness changes the receiver's internal propagation speed.

## Input and measurements

The nonlinear field has the same fixed transverse Gaussian reduction as before. In collision runs its initial labels are 0, r and 4, where r = 1, 2 or 3. The amplitudes a are 1, 0.3, 0.3 and velocities v are 0, 0.2, −0.75. Each initial value and derivative uses label k with character exp[2πik(s−jn/2)/p] times

    a exp(−0.05 γ² (x + 16v − vt)² + iγω(t − v(x + 16v))),
    γ = (1 − v²)^(−1/2),    ω² = 1.3 + 3 sin²(πk/p)/δ² − 0.2 log a.

The readout compares the three **total** receiver intensities integrated downstream at x < −26 and t = 84. The largest gives the output label. This rule does not use the target Fourier coefficient. It is meaningful only with a detectable, non-tied response. Separately, for diagnostics, a Fourier analysis checks the desired label r+4. Purity means its fraction of the receiver's intensity over the entire box. Compactness means the fraction of this mode's intensity within five units of its own axial centroid. The yield divides this mode's integrated squared amplitude in the corresponding receiver by the total starting input intensity. It is not energy efficiency.

The three tests exercise one fixed second operand. Generated harmonics can have several sources and the receivers also modify the source. A correct readout by itself cannot identify the microscopic mixing path.

## Results

At h = 1/4 the strongest downstream receivers were 5, 6 and 7 for (1,4), (2,4) and (3,4). Their downstream intensities exceeded the runner-up by factors of approximately 95, 532 and 373. The corresponding purities were 99.845%, 99.995% and 99.998%. These figures are conditional on looking at the correctly labeled receiver. They describe a weak signal. The yields were only 19.24, 8.71 and 7.64 parts per million.

The respective compactness values were 85.6%, 57.3% and 64.9%. RMS widths were 4.43, 5.90 and 5.01. The fraction of each desired output beyond the coupling layer was 98.0%, 87.7% and 78.0%. Thus successful sorting does not guarantee a compact, fully detached product.

### Bandwidth and controls

For calibration, a single directly launched character of amplitude 0.3 starts at x = −6 and velocity −0.75 with no neutral seed. At h = 1/2 and t = 64, each label 5, 6 or 7 transmits through the corresponding port with downstream intensity between 0.0210 and 0.0217. For these three probes, no nearest competing port exceeds 0.000006 times the correct downstream signal. Single labels 3 and 9 give downstream intensities below 1.4 × 10⁻¹¹ in every receiver. This is discrete label selectivity at one launch velocity. It provides no continuous frequency bandwidth estimate.

At D = 0 all three receivers give identical readings. With D = 10 the same output labels win at h = 1/2, although the purity of receiver 5 for (1,4) falls to 93.9%. Switching off the springs gives zero receiver signal. Removing the neutral seed from (1,4) eliminates the desired fifth component to roundoff, but leaves a weak response elsewhere. A largest-signal rule still returns 7 here. A working detector would require a rejection criterion for absent inputs and out-of-band cases.

### Reproduction and numerical checks

Run `python3 run.py` with Python 3 and a C++17 compiler. Each JSON configuration stores r, n, time subdivision, D, peak coupling, neutral amplitude, mask (3 for collision, 4 for direct calibration), duration, box half-length, layer center, layer radius and second operand. For direct calibrations the launched character is the sum of the two label parameters. The code uses leapfrog with second-order startup, step h²/subdivision, zero axial endpoints at ±64, log argument floored at 10⁻¹⁰⁰, and axial edge shift floor(n/2). Each shift can be removed by the corresponding change of internal coordinates, which the initialization also uses. The standard subdivision is six. Halving the step at h = 1/2 for (1,4) changes the yield by 0.31% relative. Maximum relative sampled drifts of total energy and total charge in the three h = 1/4 runs were below 1.2 × 10⁻⁶ and 2.4 × 10⁻¹³.

At h = 1/2, 1/3 and 1/4 the main three readouts agree. Yields in parts per million for the three channels were (39.28, 14.69, 13.69), (22.57, 9.91, 8.82) and (19.24, 8.71, 7.64). The changes shrink with refinement, yet the last two grids still differ by roughly 12–15% relative to the middle grid. Absolute yields and compactness remain resolution dependent.

## Where the rule fails

Additional h = 1/2 cases change the second operand. The pair (2,3) correctly gives 5 with a downstream lead of 4.9 times over the next port. Both (1,5) and (2,5) give 5 under the same readout. In these two cases the desired modes 6 and 7 are present in their respective receivers, but the incoming label 5 passes directly into the bank and dominates. This failure identifies a necessary distinction between recognizing an internal harmonic and determining how it was produced. The apparatus sorts signals within an engineered band. Its use as a sum reader depends on separating inputs from that band.
