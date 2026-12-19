# R946 | Finite receiver response to the R945 neutral impulse

**The axial detector can fail the 1% species-spread criterion even if the dipole response passes it.** The frozen dipole calculation gives a spread of .31% at R36. Including the third angular harmonic increases it to 1.28%. The speed of every individual receiver remains within 1% of the point impulse. The predicted clock residuals at measured speed remain below .5 ppm. These are weak-field expansion coefficients, computed without consulting production outcomes.

## Prediction

Use the R943 width-65 demodulated position over 480–680, on radius 36, h=.5 and dt=.0625. Speeds are slopes in wave-speed-one units divided by ε. Clock shifts and residuals are in ppm. Residual means clock shift plus half the predicted speed squared, converted to ppm. Dipole forecast (`forecast.txt`) and third-harmonic extension (`checks.txt`) were frozen separately. The table's last four columns use both harmonics.

| State | dipole speed | axial speed | shift .004 | shift .008 | residual .008 |
|---|---:|---:|---:|---:|---:|
| W | 1.002227 | 1.007688 | −8.0665 | −32.2660 | +.2279 |
| M | 1.000006 | .995435 | −7.8906 | −31.5622 | +.1463 |
| P | .999136 | .994910 | −7.8175 | −31.2702 | +.4049 |

R28 axial speeds are 1.00622, .99605, .99555. R42 gives 1.00851, .99530, .99476. The aperture changes the spread from 1.067% to 1.375%. Omitting the harmonic demodulation at R36 gives 1.00750, .99689, .99380. Six centroid iterations versus a fully converged center differ by at most .000006 in normalized speed. The 680 positions divided by ε are 380.610, 380.239, 380.187 against the point value 380. This small position offset does not imply identical short-window slopes.

## Method

Let F be the isolated full field including vacuum and let M denote the graph Laplacian. The local graph force is f(F)=½F M[F²]. Use a unit odd incident plane field −[S(t+rμ)−S(t−rμ)]/2 with μ the polar cosine and S the R945 clamped quintic step. Project it onto Legendre polynomials. For odd ℓ the coefficient divided by r^ℓ is

    Bℓ=−(2ℓ+1)/(2r^ℓ) ∫₋₁¹ Pℓ(μ) S(t+rμ) dμ.

At ℓ=1 use two analytic primitives. At ℓ≥3 integrate by parts three times using the Jacobi polynomial of degree ℓ−3 and weight (1−μ²)³, then use Gaussian quadrature over the active transition. The independent projection test (`extra.txt`) agrees within 2×10⁻¹² in physical coefficient. For each odd mode evolve a regular scattered increment Uℓ. Its free operator is the radial wave operator in 2ℓ+3 spatial dimensions and the force is Df(F)[Uℓ+Bℓ]. The incident field itself carries no k2 projection. The first ℓ=3 centered-difference scheme was unstable. The retained solver uses conservative radial fluxes for these higher modes and checks mesh dependence.

The axial centroid derivative integrates twice the real inner product between the isolated k2 vector and each k2 perturbation, weighted by r^(ℓ+1). Its denominator is the integral of intensity from zero to the aperture, less aperture times edge intensity. The finite six-iteration factor is one minus the sixth power of the ratio of the edge term to that integral. On the axis every odd Pℓ(1)=1, so this detector couples to higher modes already at first order. A spherical first moment would project onto ℓ=1.

For the second-order monopole Y use the force Df(F)Y plus, writing p=Uℓ+Bℓ, the sum

    Σ r^(2ℓ) [½ F M[p²] + p M[Fp]]/(2ℓ+1).

This follows by angular orthogonality. At the displaced probe the k2 vector correction also contains x U₁(0) and ½x² F″(0), where x is the instantaneous centroid derivative before trend extraction. Differentiate the neighboring vector phase increments and the inverse isolated phase calibration as in R843. Use that age coefficient multiplied by ε². The calculation discards O(ε³) in displacement and O(ε⁴) in age. These orders are formal at a fixed time. No remainder bound for the actual launch amplitudes is claimed.

## Convergence and drift

* Adding ℓ=5 to the dipole changes v/ε by +.000047 W, −.000025 M, −.000022 P at h=1, dt=.125. Corresponding changes from ℓ=7 are below .0000004, from ℓ=9 below .000000002. They were tested individually on the dipole baseline. The primary axial forecast retains ℓ=1,3.
* At dt=.04 and h=.5 the axial predictions are 1.007591, .995345 and .994785. Halving h shifts normalized speeds by less than .000009. The age is more sensitive. At h=.25 the .008 residuals become .194, .365 and .669 ppm. The finer grid samples the .02 profile tables by nearest index, which introduces a sampling error when h is not a multiple of .02. With cubic interpolation of the table on h=.25 the corrected residuals (`interp.txt`) are .227, .145 and .403, within .001 ppm of h=.5. This resolves the apparent discrepancy on spatial refinement.
* At h=.5, dt=.0625, the axial speed ratios become .998710, 1.000083, .999793 over 900–1100, then 1.000047, 1.000406, 1.001363 over 1300–1500. This supports a transient early spread. The h=2 dipole-only records accumulate significant late discretization drift. They are unsuitable for extrapolating a permanent velocity error. The clock terms undergo increasingly large cancellations, so the extended predictions should be treated as expansion coefficients.

Run `bash replay.sh` to rescore cached traces and compare (`compare.txt`) with local R945 records if present. Run `bash replay.sh full` to rebuild with clang++ and the R408 environment. The production comparison remains pending for unavailable records.
