# Does the scalar wavefront tilt toward the source?

R150/transit tested the central line of a neutral plane pulse launched in a self-generated scalar field. This held-out measurement keeps that source and measures signal timing across the transverse plane. It tests a directional prediction unavailable from central delay alone. We test the direction normal to the pulse front. Converting it into the path of a localized ray requires a weak-scattering, slowly varying, approximately isotropic medium, none of which follows solely from observing a tilt.

## Construction

Prepare the same γ=.032, amplitude .05, harmonic-1 source at t=0. Launch the neutral pulse from W=−20 after 40 units, with both signs and amplitude .0002. Work at N800 with the same ε=1. No drive is applied. Measure the odd neutral component in disks of radius 2 at b=−34,…,+34 at steps of two, separately along X and Y, at downstream W=8,14,18,20,22,26,32. Fit the arrival time shift δ relative to the vacuum with the R150 amplitude-orthogonal estimator. W=20 and Gaussian width 3 are primary. Repeat with widths 2 and 4 without changing amplitude. Also measure a uniform +.0001 neutral background. The pattern is anisotropic in microscopic gauge coordinates, so we score the axes separately and use inversion as a numerical null.

## Independent calculation

The long-wavelength phase velocity is changed fractionally by −4γKΦ/(25+K). The scalar filter P=1−L₀/C acts on each side of the interaction, with P≈1 at long wavelengths. Use the R150 analytic Gaussian approximation Φ(r,t) to the retarded source without fitting. For a straight reference line with transverse offset b the first-order delay is

δ₀(b,W) = [4γK/(25+K)c] ∫_{−20}^W Φ(√(b²+w²),40+(w+20)/c) dw,

where the prefactor means 4γK divided by (25+K) times c in the denominator. Doubling both numerical resolutions changes these predictions by less than 0.004%. Define longitudinal excess slowness ℓ=∂_W δ and transverse angle θ=c∂_b δ to leading order. Use centered differences at ±2. A positive longitudinal excess means a slower wave. A negative transverse angle at b>0 is toward the source. For b=8,16,24 at W=20 the expected angles are −.0801, −.1098, −.0983 microradians and ℓ is +.0879, +.0782, +.0666 in units of 10⁻⁶. For the uniform field the transverse angle should vanish even though ℓ is positive.

## Tests fixed before computation

1. Require both axes separately at b=8,16,24 to have a negative transverse angle, positive excess slowness and positive delay. Require all three observables to agree with the geometric estimates to within 40% for width 3. Report ratios for widths 2 and 4 without fitting any width coefficients. Use the even part in b and test inversion directly.
2. At width 3 require the delays at b=8,16,24 to increase from W=8 to 14,20,26,32. Compare transverse slopes at each of those planes with predictions. A departure can arise from diffraction, dispersion, source feedback or the assumed field profile.
3. Independently estimate direction from the pulse itself. For odd signal u use the ratio ∫u_t u_b dt / ∫u_t u_W dt across ±5 around vacuum arrival. Center differences on both spatial axes over ±2 and time over ±.2. Subtract the vacuum ratio. In the limit of a translated undistorted profile this equals the angle for a small tilt. Require the same sign and agreement with the delay-based angle within 40% at the primary settings. This is a scalar gradient diagnostic, not an exact lattice stress tensor.
4. Demand uniform-field transverse angle and inversion-odd timing errors below 1% of the corresponding nonzero primary scale. For image controls repeat width 3 at N600 and N1000. At N600 the nearest W image pulse is 80 units away from the W=20 detector and its tapered launch extends 9 units. At N800 and N1000 the analogous center distances are 120 and 160. This concerns the main packet. The full update has longer causal support. Require N800 and N1000 estimates to agree within 5%, and report N600 separately. Repeat with reversed γ and half source amplitude at N800. Require primary delays and both slopes to agree after respective factors of one and four within 10%.
5. Check distortion using parabolic peak shifts and fixed and local half-height crossings. Preserve negative outcomes. The prediction uses no measured active delay. Vacuum and opposite-sign measurements are supplied controls. The experiment does not implement an autonomous detector.
