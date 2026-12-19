# Does the generated sum travel as an independent packet?

Harmonic five becomes detectable away from the collision site. Its axial intensity spreads, the strongest peak stays near the parent fields, and a copy evolved in isolation soon disagrees with the full signal. A separately prepared Gaussian at the same harmonic remains narrow. For this launch, generating the sum label falls short of producing a reusable traveling clock.

## Protocol

Repeat the earlier seeded collision on the diagonal graph with axial spacing h, period $p=12/h^2$ and internal spacing $h^2$. Use the same logarithmic nonlinearity with α = 0.1 and a fixed continuous Gaussian in two transverse directions. The axial hop advances the internal index by $1/(2h)$ and the internal Laplacian has coefficient 3/4. In the principal run h = 1/4, p = 192. Launch harmonics 1 and 4 from −8 and +8 at nominal speeds +0.5 and −0.5 with amplitudes 0.3. The stationary neutral seed has amplitude one. Record through time 96 with zero boundaries at ±60, leapfrog step $h^2/4$ and output spacing 0.5.

At each axial position Fourier project onto the initial harmonics and label 5. Undo the diagonal phase on each coefficient, so the isolated label-five field sees the ordinary axial Laplacian and a squared-frequency shift $3\sin^2(5\pi/p)/h^4$. Write f for this transformed label-five profile. Report axial integrals per internal sample and with the common transverse area factor suppressed. Times with a mode intensity fraction below $10^{-16}$ have undefined moment diagnostics.

## Observations

| Time | Label-five intensity fraction, parts per million | Axial centroid | RMS width | Fraction within five units of centroid | Mean phase rate |
|---|---|---|---|---|---|
| 16 | 33.91 | 0.26 | 2.16 | 97.97% | 2.776 |
| 32 | 44.01 | −2.90 | 3.85 | 81.93% | 2.578 |
| 48 | 48.87 | −6.06 | 5.21 | 74.08% | 2.586 |
| 64 | 48.87 | −8.50 | 7.71 | 57.55% | 2.626 |
| 80 | 57.64 | −10.74 | 10.99 | 23.75% | 2.625 |
| 96 | 59.11 | −13.66 | 16.02 | 8.48% | 2.649 |

The mean phase rate is $\operatorname{Im}\langle f,\dot f\rangle/\|f\|^2$, using centered time differences. It measures an intensity-weighted instantaneous angular frequency. It does not establish a single spectral line. The apparent centroid velocity averages −0.158 over times 48–96, yet the strongest site moves from −5 to −2. The centroid is therefore misleading as a marker of an individual moving object.

At time 96, 46.08 percent of the mode intensity lies at absolute axial distances of at least eight. Detectors at −8, −12 and −16 see maximum local squared amplitudes approximately $2.21\times10^{-5}$, $1.05\times10^{-5}$ and $8.46\times10^{-6}$, at times 53, 54 and 81. A detector needs harmonic resolution. At all recorded times from 16 onward, less than 0.082 percent of the generated intensity lies on sites where the summed parent intensity is below $10^{-5}$ in launch units. No sampled site has more intensity in label five than in the three parents combined. The threshold is a diagnostic choice. The conclusion does not exclude smaller freely traveling components.

## Remove the parents

At time 48 project both the current and preceding time frames onto the generated label, and evolve that copy under its exact isolated nonlinear equation. Retain the original full run. The normalized absolute complex overlap of their profiles drops from one to 0.773 at time 64, 0.239 at 80 and 0.153 at 96. This comparison eliminates any uniform phase discrepancy. At time 96 the isolated copy has center −12.71 and width 8.21. The full sector is nearly twice as wide. The RMS acceleration discrepancy from replacing the projected nonlinear force by the isolated force, divided by the mode norm, is 0.96 at release and 0.99 at the end. This discrepancy includes continuing interactions even where no new labels are visible to a coarse detector.

For a positive control prepare a pure label-five Gaussian, amplitude 0.0075, center −6 and speed −0.15. Its integrated intensity 0.000312 is close to the generated profile's 0.000316 at release. In 48 time units it advances −7.18 units with width changing from 2.211 to 2.197. It keeps 97.72 percent of its intensity within five units of the final centroid. Cloning the pure packet at time 16 gives overlap one through the remainder. This check does not match all charges or energies of the generated profile.

## Resolution and limits

At spacing 1/2 the final full width is 14.31, the overlap 0.129 and the centroid −10.91. Halving the step changes these to 14.20, 0.123 and −10.80. Moving the boundaries to ±80 at the original coarser step changes width by less than 0.000004. Spatial refinement shifts late-time quantities appreciably. The robust results are broadening and poor late overlap. Replacing both labels with their negatives reverses the output label and leaves the measured width and centroid equal through time 64 to printed precision. In the principal full evolution the maximum sampled relative energy and charge drifts were below $8.8\times10^{-7}$ and $6.2\times10^{-14}$.

Run python3 run.py with pulses.cpp and a C++17 compiler. The configuration uses the same entries as the seeded mixing study, with duration and release time appended. Mask 4 denotes the direct sum Gaussian. The output keys I5 and Q5 refer to the signed sum label even when the inputs are negative. The six simulations and their projected controls reproduced byte-for-byte.
