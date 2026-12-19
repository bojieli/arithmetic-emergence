# Replacing a uniform compensator by a finite spherical shell

## Why the source shape should matter

[Round 80](../../round80/ramp/report.md) found that slow switching reduces persistent waves, but a periodic source with a uniform negative compensator gives a biased radial gradient. At radius r beyond the central source, the enclosed compensating charge is −4πr³/(3L³) on a cube of side L. Enlarging the box reduces this term. We tried an independent way to remove it while keeping the same equation.

We place all the negative charge in a shell entirely outside the measurement aperture. In continuum potential theory, spherical symmetry and Gauss's law give zero field gradient from the shell at every interior point. Beyond the shell, the positive core and negative shell together have zero gradient. Thus copies in other periodic cells should contribute no gradient in the aperture. The discrete equation on an oscillating background has lower symmetry. We test the accuracy of the continuum prediction.

## Computation

The [protocol](protocol.md) fixes the smooth shell density proportional to sin⁴(π(r−28)/8) between 28 and 36 and zero elsewhere. It is sampled on the same lattice as the normalized, truncated Gaussian positive source of width 1.6, support radius 8. The two pieces have equal and opposite discrete spatial integrals. The signed source has the same finite support for all five cube sizes. A second shell has constant density from 31.8 to 32.2 and abrupt edges. All drives rise over R ticks as a half cosine and are then held for 8192 ticks.

We retain the detector and propagation law of round 80. On each eight-tick mean of the field Φ, use centered radial differences along axis, face diagonal, body diagonal. The signed error e is 4π(1.01)r²(−dΦ/dr)−1. The score takes the spatial RMS before maximizing it over the last 256 cycles. The aperture bands cover 8–12 and 16–24, with 46 and 92 samples respectively. 'Mean profile' denotes the time average at each point before spatial RMS. 'Shift' denotes the RMS difference between the mean profiles at a given size and N=1000 for the same shell and rise. No opposite-drive trajectory is subtracted. The independent static linear comparison uses the actual discrete smooth shell. Its cosine transform combines permutations of the spatial modes in addition to the sign folding used in round 80.

## Observations

For the smooth shell and R=2448, all ten primary measurements passed the 2% threshold. The worst-cycle RMS at 8–12 ranged from 0.430% to 0.440% on cubes N=400,500,600,800,1000. At 16–24 the values in that order were 0.283%, 0.300%, 0.287%, 0.272% and 0.262%. With the uniform compensator and identical rise they were 7.803%, 4.148%, 2.445%, 1.142% and 0.610%. At 8–12 the uniform compensator gave slightly smaller errors on the three largest cubes.

In the outer band, the RMS change of the mean gradient profile from N=400 to N=1000 fell from 7.178 percentage points with the uniform compensator to 0.0041 percentage points with the smooth shell. Temporal scatter at N=1000 fell from 0.0772% to 0.0669%. The dominant improvement comes from the spatial profile. The smooth-shell mean gradient agreed with its discrete linear prediction to within 0.0052% RMS relative to the free-space prediction in every primary test. The global field mean remained below 6.74 × 10⁻⁷ in absolute value at recorded times.

The thin sharp shell raised the outer worst-cycle errors to 0.327–0.371% despite almost unchanged temporal scatter. Halving the smooth-shell rise time increased them to 0.514–1.351%. Thus removing the leading image bias still leaves measurable residuals from finite resolution and the drive history.

## Why a residual remains

A post hoc calculation tests whether local grid errors can survive increasing the box size. The small-wave-number symbol for the positive Laplacian is

    λ(k) = c²|k|² − B Σᵢ kᵢ⁴ + O(|k|⁶),    c²=1.01, B=(1+0.25·0.2⁴)/12.

Expanding the static susceptibility Z/λ gives a correction proportional to Σkᵢ⁴/|k|⁴, with residue Z≈0.999997108. The inverse transform of 1/|k|⁴ is −r/(8π), up to irrelevant homogeneous terms. Differentiating four times along each axis and summing produces the angular factor H=Σnᵢ⁴−3/5, where n is the radial unit vector. For a Gaussian of width σ, the leading field outside its core is

    Φ ≈ Z/(4πc²r) · [1 + 15BH/(2c²r²) · (1−7σ²/r²)] + constant.

For a spherical convolution at radius r, the angular mean of the distance from a sphere of radius s is r+s²/(3r) when r>s, and s+r²/(3s) for r<s. The first identity with mean s²≈3σ² gives the finite-source term after the fourth derivatives. The interior expression for an enclosing shell is quadratic in position, so all its fourth derivatives vanish. The formula neglects truncation effects near the source support, higher-order dispersion and angular sampling of the shell.

Applying the same centered derivative to this expression predicts the signed pattern of static gradient errors to within 0.0147 percentage points RMS at 8–12 and 0.0017 percentage points at 16–24 on all sizes. The static gradient itself differs from the free-space prediction by about 0.413% RMS and 0.138% RMS in the two bands. The near error remains almost unchanged as the box grows. This computation uses a continuum expansion of the discretized equation, with no fitted coefficient.

## Scope and replay

This is a finite, signed source whose negative part was designed explicitly. A source of one sign and ordinary gravitational matter have different constraints. The result establishes control over the measured scalar gradient in this prescribed aperture. It gives no law relating the source to the energy of a localized particle.

Run sh replay.sh with Python 3. The three trajectories in each binary have the same layout as round 80. Each contains 1024 contiguous eight-tick averages of three rays at 122 samples each. The reduction recomputes uniform.json from round 80 if its raw files are available and otherwise uses the saved control reduction. In the JSON files, shape 0 means uniform, 1 the smooth shell and 2 the sharp shell. The static prediction refers to the smooth shell only. To recompute its discrete periodic inverse run sh inverse.sh with a C++17 compiler in a separate copy. To regenerate the nonlinear observations run sh launch.sh in a clean folder with no .bin files, SSH access to cloudml and CUDA GPU 0 available.
