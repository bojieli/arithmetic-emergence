# R1045 · Counter-rotation explains M’s phase discrepancy

**M’s large directional overlap reading comes predominantly from the path of its internal complex vector.** In the R998 return the odd age is −6399.88 microtime. It decomposes into +2198.34 from the launch projection and −8598.22 from the difference between the two calibrated readings. In the R985 single impulse the analogous rates are +17.048 = +2.083 +14.965 ppm. A component rotating backwards at approximately twice the carrier frequency in the launch-referenced coordinates accounts for almost all of both differences. The observed phase gap is highly sensitive to sampling cadence, even with correct phase unwrapping.

## Discrete identity and calibration

[Protocol](protocol.md) and [code](phase.py). At the R36 tracked center take the normalized 25-component complex vector u from Fourier index 2 along the last five-counter axis. Write H for the sum of successive Hermitian overlap angles, P for the unwrapped argument of the overlap with the initial vector. With inner product conjugate-linear in its first argument,

    Hₙ = Σⱼ₌₀ⁿ⁻¹ arg ⟨uⱼ,uⱼ₊₁⟩
    Pₙ = unwrap arg ⟨u₀,uₙ⟩
    Bₙ = Σⱼ₌₀ⁿ⁻¹ arg [⟨u₀,uⱼ⟩ ⟨uⱼ,uⱼ₊₁⟩ ⟨uⱼ₊₁,u₀⟩].

The product in each triangle is unchanged under independent phase rotations at every frame. Its argument is a signed Bargmann phase with sign fixed by H. The sum closes the path of rays to its starting ray. Telescoping gives B=H−P modulo winding. On the three R998 tracked tests, reconstruction error is below 10⁻¹² rad without adding any windings. Random independent phase rotations change triangle phases by less than 10⁻¹⁴ rad. For R998 M all launch overlap moduli exceed .99972 and all adjacent moduli exceed .99986. Even such a small change of shape can produce a large cumulative difference.

For isolated phases H₀,P₀ define the calibrated ages a=H₀⁻¹(H), b=P₀⁻¹(P). Using the same interpolants, H₀(a)−H₀(b)=B−B₀(b). Dividing by H₀′(b) gives the first-order prediction of a−b. Thus the raw geometric angle is an exact algebraic identity. The separately calibrated age gap has a further dependence on the response of the two isolated tables. Both phases require those references to measure age. This establishes a detector effect, with no need to assume an adiabatic Berry phase or any spacetime curvature.

## Measurements

All signed, even, odd and fixed-center scores (`scores.txt`). Single-impulse entries give slopes over 480–680 in ppm before subtracting any kinematic prediction. Since the same velocity ratio is used for both detectors it cancels in their difference. W, M and P here name the profiles. The H and P columns denote the two detector choices.

| Run | Clock | H odd | P odd | H−P odd | H−P even |
|---|---|---:|---:|---:|---:|
| R969 | W | −.304 | −.660 | +.357 | −.363 |
| R969 | M | +9.780 | +2.906 | +6.873 | +5.299 |
| R969 | P | −9.704 | −8.202 | −1.502 | −12.966 |
| R985 | W | +.326 | +.274 | +.051 | −.103 |
| R985 | M | +17.048 | +2.083 | +14.965 | −5.432 |
| R985 | P | +6.980 | +9.270 | −2.290 | −7.627 |
| R990 | P | +18.379 | +16.809 | +1.570 | −8.298 |
| R1021 | P | +10.958 | +14.288 | −3.331 | −6.787 |

Return entries give mean age excess over 880–960 in microtime. Odd means half the difference between signed trials, even means half their sum.

| Run | Clock | H odd | P odd | H−P odd | H even | P even |
|---|---|---:|---:|---:|---:|---:|
| R998 | W | +292.81 | +496.41 | −203.60 | 5566.80 | 5771.26 |
| R998 | M | −6399.88 | +2198.34 | −8598.22 | 6458.81 | 6339.07 |
| R998 | P | −32.03 | +928.24 | −960.26 | 5964.89 | 7054.12 |
| R1006 | W | +1412.27 | +1616.83 | −204.56 | 8536.19 | 8733.66 |
| R1006 | P | +1084.62 | +2053.34 | −968.72 | 8923.94 | 10014.42 |

For R998 M the matched odd geometric angle is −3386.62 microradians and the local inverse-rate estimate is −8599.10 microtime. H reports +58.93 and +12858.69 on individual branches. P reports +8537.41 and +4140.72. In R985 M the matched geometric slope of +5.8933 microradians per time predicts +14.9649 ppm. Removing the geometric contribution still leaves an appreciable directional signal in both runs. For R998 P the small H odd value hides near cancellation. Changing to R1006 screened pulses alters that gap by only −8.46 microtime while the projected age rises by +1125.10.

The R1021 rotation changes the odd H rate by −7.421 ppm relative to R990. The launch projection changes by −2.520 ppm. The remaining −4.900 ppm is geometric. The laboratory correction to the projection change is +.224 ppm, giving a residual −2.296 ppm. Rotating all initial matter labels relative to the bonds changes the dynamics. An arbitrary scalar rephasing of saved vectors at each frame leaves B invariant.

## Why the sign changes with cadence

In the phase-invariant launch chart vⱼ=uⱼ/⟨u₀,uⱼ⟩−u₀, each triangle angle is exactly arg(1+⟨vⱼ,vⱼ₊₁⟩). To leading order this equals Im ⟨vⱼ,vⱼ₊₁⟩. For a component rotating as exp(iνt) the area per time scales as sin(νh)/h at stride h. A backward component near ν=−2ω in this chart corresponds approximately to lab rotation near −ω for carrier +ω. The geometric rate nearly vanishes at stride four because 8ω is close to π.

Weighted spectra (`spectrum.txt`). For endpoint statistic weights w, assign each edge the sum W of all subsequent w. Then its leading accumulated area is the imaginary part of the lag-one cross correlation between Wv and v, summed over channels. Parseval gives a frequency decomposition. A smoothed alternative uses √W on both sides. At fixed mean rest phase speed the R998 M weighted odd area estimate is −8571 microtime, with −8531 from |ν| in [.69,.89]. R985 M gives +14.907 ppm, with +14.753 in that band. Signed spectral estimates (`side.txt`) on the √W weighting place the peak at −.7885 and −.7908 respectively. R998 M's negative-band RMS norm increases from .010675 on minus to .011149 on plus. The ordering reverses in R985 M, .010081 on minus to .009237 on plus. The sign follows the imbalance of oriented area.

Cadence checks (`cadence.txt`). Every downsampled launch projection reproduces the unwrapped phase at its retained timestamps. The isolated table is resampled at the same cadence. Different endpoint quadrature and phase table densities also affect the scores. The two-tone estimate below simply multiplies the stride-one leading area by sin(2ωh)/(h sin(2ω)). It omits these additional effects.

| Stride | R998 M observed gap | Tone estimate | R985 M observed gap | Tone estimate |
|---|---:|---:|---:|---:|
| 1 | −8598 | −8571 | +14.965 | +14.907 |
| 2 | −6009 | −6029 | +10.464 | +10.485 |
| 3 | −2769 | −2798 | +4.803 | +4.863 |
| 4 | +78 | +62 | −.159 | −.112 |
| 5 | +1775 | +1749 | −2.989 | −3.044 |
| 6 | +2019 | +2009 | −3.416 | −3.493 |

Cubic interpolation of the vectors to quarter-frame steps, then evaluating the original timestamps, gives gaps −9508 to −9521 and +16.54 to +16.56 across three carrier conventions. These are interpolation sensitivities. The records cannot prove the continuum result or exclude hidden frequencies above the cadence limit. R1000 halves the evolution step and changes the R969 P gap from −1.502 to −1.500 ppm, leaving output cadence unchanged. A clean next test is genuine quarter-frame output on both R998 M and its matched rest controls.

## Frequency removal and limits

Retrospective removal (`remove.txt`). Demodulate v into the chosen signed band, filter with a zero-phase fourth-order Butterworth low pass, restore the rotation and subtract that component after subtracting its initial value. Rebuild u from u₀+v with unchanged launch phase. The code checks that the entire projected phase is preserved. Removing the negative [.69,.89] band reduces R998 M's odd gap from −8598.22 to −24.47 microtime and R985 M from +14.965 to +.149 ppm. Widening the band gives −22.52 and +.148. R969 M falls from +6.873 to +.246. For P the dominant change under rotation comes from frequencies near −3ω. Removing −1.43 to −.97 changes the R990 and R1021 odd gaps to −1.065 and −.419 ppm, reversing their difference to +.645. This offline operation uses future data. It attributes part of a measured signal and does not alter physical clock dynamics.

R998 M overlap odd readings at R28/36/42 are −6398.62, −6399.88 and −6399.90 microtime. R985 M gives 17.043, 17.048 and 17.049 ppm. The full tracked vectors were retained only at R36, so equivalent holonomy calculations at the two alternate apertures are unavailable. Volume histories have intensities only. Fixed spatial tracking changes the R998 M gap to −8730.55 and the R985 M gap to +5.576 ppm, demonstrating that tracking matters in flight. For a final exposure phase beyond the last rest knot, use the same one-step linear extension as R998. Omitting the final sample changes R998 M's odd gap by +3.14 microtime. None of these controls selects a privileged phase detector or repairs the failed mechanical return.

Run sh replay.sh in this directory. The spectra and offline removal are exploratory. No new dynamics or fits are required.

### Prospective cadence check

R1049 will repeat M with actual .2 output. Prediction (`prediction.txt`) and hashes (`predictions.sha256`) from interpolating R998 in the launch-projected rotating frame give odd H −7332.913 and P +2198.459, hence a geometric gap of −9531.372 microtime. A sinusoidal area response with ω=.394591845 and the observed unit-cadence amplitude gives −9520.489. The estimate uses the mean over original integer timestamps after recalibrating H and P at .2. These values predate local R1049 production records.
