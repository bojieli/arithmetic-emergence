# R459 — The static one-loop potential depends on the internal profile

R445's radial CW assumption agrees on the vacuum ray, yet **every tested core has the opposite sign of the loop derivative along the charged amplitude** in the mass-independent matching below. The omitted term in the integrated energy is comparable to weak binding. Strong binding survives the static sensitivity tests. None of these tests computes the true rotating quantum state.

## Calculation

For a constant 625-component background X, use energy per component and unit coupling as in R436 and R445. The tree Hessian is H₀(X)=diag(X)M diag(X)+diag(M X²)/2. For rev use H=[H₀(X)+T H₀(TX) T]/2. The profiles have TX=X. There is no rotating-frame centrifugal term in this static determinant.

For eigenvalues λᵢ of H, use the real part

    L = meanᵢ λᵢ² [log(|λᵢ|/Q²) − 3/2] / (64π²) + B/2
    B = tr(M²)/(625 × 64π²) = .0010389379182

MS-bar with specified rev quartic at the Gildener–Weinberg scale, no explicit mass, and Q²=.340090291 from the vacuum tadpole. Then L on X=ρ1 is exactly B[ρ⁴(log ρ²−1/2)+1/2]. Its curvature 8B gives μ=.09116745, slightly different from R445's rounded .09115289. The matching calculation accounts for the difference. Negative λ contribute |Im L|=mean[min(λ,0)²]/(64π).

The y,w Fourier blocks each have size 25. For w momentum k the additional Hessian is (2−2cos(2πk/5))/8 times the T-even projection of diag(X²). Used all block multiplicities. Direct 625×625 spectra agree to <2×10⁻¹⁴ at r=.125 and 10.125, and changing the counter phase preserves eigenvalues within roundoff. Vacuum tr M²=410.15625. Under Q→2Q the unmatched result changes by the field-dependent polynomial −log(4) mean λ²/(64π²) relative to vacuum, canceled to 10⁻¹⁴ pointwise by the corresponding counterterm. An uncompensated scale change shifts even the tadpole.

## Applying the static diagnostic to R445 profiles

All integrated numbers use R=200, h=.125. Columns L and radial integrate the two static functions with the exact B over the same R445 spatial profiles. The charged column below refers to the label ω on the rev solution. The edge is R445's CW E=mJ crossing.

| ω | J | tree potential | L | radial | imaginary magnitude integral | min λ | radius of min | max negative count |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| edge .387567 | 58.98 | 10.296 | .56740 | .30652 | .0000241 | −.04772 | .0625 | 14 |
| .37 | 66.39 | 10.499 | .64644 | .40975 | .0000725 | −.04985 | 4.94 | 22 |
| .33 | 105.00 | 13.446 | 1.09099 | .84879 | .000169 | −.05221 | 7.81 | 22 |
| .30 | 168.40 | 18.627 | 1.88536 | 1.60837 | .000298 | −.05253 | 9.94 | 22 |

The central derivative under u→(1+ε)u at fixed Y (h=.25, r=.125) is +.00011432 versus radial −.00004711 at the edge and +.00005831 versus −.00014149 at ω=.30. The signs persist for ε from 10⁻⁴ through 10⁻⁶. The sign comparison is specific to the chosen matching. At ω=.30 the central homogeneous eigenvalues are positive but the surrounding shell has negative curvatures. A local constant-field effective potential is inherently suspect there. The physical modes see gradients and rotation, so the imaginary part neither measures radiation nor implies that R456's stability check failed.

## Matching the threshold matters

Along the normalized light k=2 tree mode, the static curvature shift is δ=.005584045 (steps .0025 and .00125 extrapolated), moving the square root of the projected curvature from .415627 to .422291. This is not a pole mass. Let q₂=mean(u²), s=mean(Y²+u²), with q₂ the mean square of the counter ±2 projection on general X. Compare three static estimates of E−mJ at fixed profiles after replacing R445's radial term by L.

* GW also subtracts δJ/(2m) from the energy margin to include the first-order change of the static threshold.
* A adds −δ s q₂/2 to L, holding the projected curvature fixed.
* B′ adds −δ(s−q₂) q₂/2 instead. Their difference δ q₂²/2 is invisible to the vacuum Hessian and on the flat ray. These are different finite coupling choices. A scheme change with all observables matched cannot by itself create this difference.

| ω | R445 | L minus R445 term | GW | A | B′ |
|---|---:|---:|---:|---:|---:|
| edge | 0 | +.26098 | −.13524 | −.10479 | −.09703 |
| .37 | −.28065 | +.23682 | −.48984 | −.45450 | −.43834 |
| .33 | −2.93149 | +.24247 | −3.39436 | −3.36269 | −3.30824 |
| .30 | −9.42243 | +.27750 | −10.27620 | −10.27901 | −10.15588 |

The edge GW estimate moves from −.13534 to −.13524 on halving h. Doubling R at h=.25 changes all GW estimates by <10⁻⁸. The static correction does not justify either erasing the strongly bound branch or quoting R445's thresholds as quantum predictions. Missing ingredients are on-shell matching, the frequency and gradient dependence of the propagator, and a determinant on actual rotating, inhomogeneous backgrounds. The large charged derivative discrepancy and negative local eigenvalues make these priorities even if the static integrated energy changes little.

## Replay

Inside round459/quantum run `sh run.sh ../../round445/screen` then `sh match.sh` with NumPy/SciPy. The scripts copy R445's solver and profiles from the given path. The cloud run used the default ../r445. The point rows in loop-200-.25.txt give label, radius, tree potential, L, radial, imaginary magnitude, lowest eigenvalue, negative count, and paired L/radial derivatives under uniform Y shift then u scaling. All results copied locally. No jobs pending.
