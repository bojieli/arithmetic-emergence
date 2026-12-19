# R906 | Scalar monopole rescattering

**The radial scalar return is too small and has the wrong sign to explain the positive late R901 residual at D200 and D240.** The prediction was frozen before consulting R902 pair files. The R901 observations and the R902 one-way forecast were already available. This is the first scattered return in a linear expansion around isolated evolving backgrounds. It leaves nonradial response, recoil and nonlinear effects open.

## Prediction

Ages denote the first-order k2 counter-phase perturbation divided by the isolated instantaneous angular frequency. Define the R901 residual as one-way prediction minus paired measurement of M−W. A positive returned age increment at M enters that residual with a minus sign. All rates below are least-squares slopes in ppm. The relative windows are [−160,−40] and [+40,+160] around 2D/c. The primary grid h=2, dt=.25 and its refinement h=1, dt=.125 were both frozen. The frozen point estimate integrates only the returned scalar at the center.

| D | pre, refined | post, primary | post, refined | post, point | post, refined W age | post, refined M age |
|---|---:|---:|---:|---:|---:|---:|
| 200 | +.014483 | −.071824 | −.059172 | −.055318 | +.102542 | +.161714 |
| 240 | +.009994 | −.049845 | −.041056 | −.038387 | +.071160 | +.112216 |
| 300 | +.006301 | −.031739 | −.026134 | −.024523 | +.045478 | +.071612 |

The differential return has a positive age peak near the round trip. At 2D/c the refined values are +12.28, +8.52 and +5.44 microtime, respectively. Then the slope turns negative. The post rates times (D/200)² agree to within 1%, consistent with two inverse-distance transmissions. The frozen trajectories and scores are in forecast.txt (`forecast.txt`) and freeze.sha256 (`freeze.sha256`).

A subsequent step-size check gave −.05603, −.03887, −.02474 at h=1, dt=.0625. D200 changed from −.05603 to −.056026 halving h and to −.055249 halving dt again at h=1. The dominant error here comes from the time step. The difference across successive dt halvings drops by about four. See refine.txt (`refine.txt`).

## Equations

Use radial waves of speed one, separation d=D/.712768189823743 and the same compact initial profiles as R843. In displacement coordinates define f(X)=½(1+X) M[(1+X)²], L_X=∂tt−Δ+Df(X), Df(0)=M. Evolve the isolated receiver R and W source S nonlinearly. The scalar translator is the graph average followed by the spherical mean

    P_d X(t,r) = (2dr)⁻¹ ∫_{|d−r|}^{d+r} u mean(X(t,u)) du.

At r=0 evaluate at d. Expand the result back to a constant graph vector. For the full-channel control take this same spherical mean separately in each graph coordinate. The two zero-data equations are

    B=P_d R,     L_S Y=−(Df(S)−M)B,
    C=P_d Y,     L_R Z=−(Df(R)−M)C.

The terminal age readout uses Z+C. Only Y is returned from the source. Adding B to Y before returning would feed the receiver its own freely transmitted incident field. The independent integrated-field estimate uses ∫mean(C)dt. The radial solver retains 65 symmetry classes of the 125 graph sites with exact multiplicities for averaging. No temporal shift or amplitude was adjusted to measurements.

## Endpoint check and R901

The independent first-leg W→W age agrees with the R902 one-way pilot through 1080 to 2.1×10⁻¹². Against the older R843 pilot ending at 720 the first-leg error is under 10⁻¹² through 688 but reaches .00382 at 720 because of endpoint sensitivity in differentiating the inverse phase spline. The incident central scalar itself agrees through 720 to 10⁻¹⁶. Extending the pilot alone reduces the old full-channel R901 660–720 residual rates by 3.662, 2.667 and 1.675 ppm. Verification (`verify.txt`) compares both one-way records.

Using both the extended pilot and R860 isolated references to rescore the same 720 paired histories gives the following comparison (`compare.txt`).

| D | original R901 full | extended references full | predicted scalar return |
|---|---:|---:|---:|
| 200 | +17.762 | +13.980 | −.04112 |
| 240 | +6.188 | +3.512 | −.15959 |
| 300 | +1.061 | −.255 | +.00002 |

D300 ends before its nominal round trip. The extra precision in the forecast is for reproducibility, not an estimate of the accuracy of the continuum approximation.

## Exploratory full-channel test

Both transmissions now include charged graph coordinates. The radial angular projection still keeps only the monopole. These diagnostics followed the frozen scalar forecast.

| Source forcing and return | post D200 | post D240 | post D300 |
|---|---:|---:|---:|
| scalar both legs | −.0592 | −.0411 | −.0261 |
| full graph both legs unrestricted | +28.872 | +19.043 | +14.308 |
| first interaction restricted to source radius 80 | −.0621 | −.0503 | −.0265 |
| second interaction restricted to receiver radius 80 | +27.484 | +20.610 | +16.664 |
| first forcing with neutral background term removed | −.0916 | +.2060 | +.2800 |

At D200 keeping only the first transmission full gives −.06169 and only the second gives −.08882. The large positive signal requires both charged transmissions. Its unrestricted value already has a −1043 microtime age offset 160 before the nominal round trip at D200. See full-channel scores (`charged.txt`).

### Locating the effect

A clamped quintic window restricts B in the inhomogeneous term of the source tangent equation. The entire Hessian continues to act on Y. Radii in this test are physical, transitions extend ±8. The second-leg control analogously restricts C in the Z forcing. At D200 the post rate as the first cutoff increases through 48, 80, 120, 160 and 200 is −.281, −.062, −.135, +2.167 and +19.848 ppm. At dt=.0625 the unrestricted rate is +28.831 versus −.05866 with the source cutoff 80. This locates the large term in shells far from the source, at radii comparable to the separation. Mask controls (`local.txt`).

Let σ=mean S. A spatially varying purely neutral displacement changes the Hessian of the charged graph coordinates by [(1+σ)²−1]M. Subtracting just [(1+σ)²−1]MB from the source forcing bracket, leaving the propagator unchanged, eliminates almost all the large term. Neutral-background control (`sub.txt`). This is a diagnostic subtraction. Its small remainder is sensitive to the definition of the split.

### Why the unrestricted sum is unsafe

Writing f(X)=MX+X MX+½M[X²]+½X M[X²] with products pointwise, the order-SB cross force is

    Q(S,B) = S MB + B MS + M[SB].

It is symmetric. A one-way receiver derivative and its reciprocal source derivative both include this force where the isolated fields overlap. In particular, the source's neutral field acting on the translated charged receiver already drives the receiver in the one-way calculation. Counting it again as outgoing source radiation risks treating a local change to the receiver as a delayed return. Spherical averaging about two different centers also loses angular information, so the same algebraic term need not yield identical numerical signals after projection. The unrestricted result is not a consistent prediction to add to R901.

Subtracting Q directly from the forcing bracket gives −6.739, −4.678, −2.987 ppm. This also removes its subsequent evolution through the source Hessian, including its role in exciting the source. Bilinear subtraction (`shared.txt`). The discrepancy between subtractions is a reason to retain the explicit source-locality check.

A separate check preserves the source excitation. Solve L₀U=−Q(S,B) with zero data and translate Y−U back instead of Y. This removes the shared freely propagated quadratic response while retaining its later interactions with the source. The post rates remain +27.687, +13.995, +5.971 ppm. Free-response subtraction (`born.txt`). Simple duplicate free propagation therefore cannot explain the unrestricted effect. Keeping either leg scalar in this check leaves the D200 result below .1 ppm in magnitude.

Finally I changed propagation alone, leaving the incident driving term unmodified. Removing [(1+σ)²−1]MY from Df(S)Y everywhere destroys the response model even inside the source, yielding +315, +223 and +148 ppm largely in the scalar field itself. This is a poor control because it changes the core linear dynamics. Whole-domain intervention (`nohalo.txt`).

Removing this propagation term only outside physical radius 120 with a linear ramp to 140 leaves +1.113, +4.998, +8.303 ppm. The integrated scalar estimate stays close to the unrestricted control, changing by less than .001 ppm. Exterior propagation (`outer.txt`). This intervention shows substantial sensitivity to the distributed charged response. The size depends on separation and on what is subtracted.

**Conclusion.** The localized first monopole return cannot explain the positive R901 discrepancy at D200. The unrestricted charged transfer can readily produce a large rate but is sensitive to distributed interaction terms near the receiver. Neither a unique additive correction nor an attribution to the source follows from this approximation. The dipole and higher angular sectors are separate tests.

## Reproduction

Run `bash replay.sh` in this directory to score cached trajectories and refresh the R901/R902 comparison (`compare.txt`). The 1080 paired records arrived after the freeze. In the post window they give +12.668, +7.071 and +3.561 ppm compared with the frozen refined scalar return of −.059, −.041 and −.026. The signs disagree at all three distances. Run `bash replay.sh full` to regenerate trajectories with the R408 Python environment and clang++. The frozen scalar curves and text may be checked using `shasum -a 256 -c freeze.sha256`. Files with code 0, 1, 2 and 3 use scalar only, full first leg only, full second leg only and full both legs, respectively. In the score text the final column of the relative-time sample rows is differential returned scalar field in ppm. It is the point-rate diagnostic. The full age is independently phase-derived.
