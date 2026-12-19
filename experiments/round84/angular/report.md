# Does the same coefficient also predict directional wave speeds?

The [round 83](../../round83/isotropic/report.md) change removes the directional fourth-order term of the spatial dispersion. This yields a separate, quantitative prediction for propagating plane waves with no source. The old rule should have a phase-speed spread proportional to squared wave number at sufficiently long wavelengths. The revised rule should reduce this to the fourth power. A common speed error remains at second order in both cases.

## Exact dimensional reduction

Use the original checkerboard at peak A=84.7944954564049 on both initial slices, plus ε cos(2πd/N). Here d is the integer dot product of a direction vector m and a lattice position, taken modulo N. For wavelength L use N=5pL, where m is (1,0,0), (3,4,0) or (1,2,2) and p is the corresponding Euclidean norm 1, 5 or 3. Each direction has an integer step along which d advances by one. Each also admits an odd-parity displacement keeping d fixed. Thus the pairs of phase index and parity are sampled equally often on the periodic cube.

The updates depend only on this pair. A displacement by v changes d by m·v and flips parity for each allowed neighbor. A spatially local nonlinear force preserves the reduction exactly. The CPU implementation evolves all 2N amplitudes without linearizing, for four times round(L/h) ticks. It measures the spatial cosine projection y once per four ticks. The estimate of phase advance per tick is

    ω = ¼ arccos[Σ yⱼ(yⱼ₋₁+yⱼ₊₁)/(2Σ yⱼ²)].

This is a standing-wave frequency. Its phase speed ω/(h|k|) equals the linear traveling-wave phase speed when a single mode and its reversed partner dominate.

## Independent prediction

For eigenvalue λ of the spatial operator, set x and y to 2−h²(λ+0.8−0.2 log|U|) evaluated at the two absolute background amplitudes. The four-tick tangent transfer has determinant one and trace

    T=(x²−1)(y²−1)−2xy+1 = 2cos(4ω).

In particular, with x₀,y₀ evaluated at λ=0 the limiting phase speed is

    c = √[1.01(x₀+y₀)(x₀y₀−2)/8] ≈ 1.004991922.

The distinction between this number and √1.01 comes from the time-varying on-site derivative. The static susceptibility and the dynamical phase speed are separate measurements.

## Results

All 48 primary phase speeds at ε=10⁻⁴ agreed with the tangent prediction within 3.04 × 10⁻¹⁰ in model units. At ε=10⁻³ the largest error in another 48 cases was 1.03 × 10⁻⁹. For the original rule the directional spread fell by factors 3.977, 3.994 and 3.999 as wavelength increased from 8 to 16, 32 and 64. With the revised weights q=q* the corresponding factors were 15.787, 15.949 and 16.022. At wavelength 64 the spread was 2.369 × 10⁻⁴ in the original and 1.255 × 10⁻⁷ in the revised rule. The order of the axial and (1,2,2) speeds reversed between q=0 and q=2q* for every wavelength.

The shared error in the axial speed still fell by about a factor of four at each doubling. Its magnitude at wavelength 64 with the revised rule was about 3.80 × 10⁻⁴, much larger than the angular spread. The calculation explains how to suppress one error while leaving another intact. It only covers a particular family of weak plane perturbations in the counter-independent sector. It does not establish universal time dilation, wave-front invariance or three-dimensional selection.

## Replay

Run sh replay.sh to regenerate all CPU trajectories with a C++17 compiler and compare their hashes and Python analysis with the archived values. Numerical variation across compilers may affect byte equality. Run python3 run.py for analysis from archived waves.txt alone. The [protocol](protocol.md) fixed the speeds, amplitudes and criteria before the nonlinear trials. The linear trace forecasts had been evaluated before freezing the protocol.
