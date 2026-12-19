# R880 | What motion can explain in the pulse experiments

**The point model predicts the main displacement and age, and most of the even change when the pulse geometry is reversed. It fails an upper bound that holds along any causal path in the imposed background.** A change to the center tracker or acceleration law alone cannot account for this failure. It is conditional on interpreting the measured k2 clock as unaltered proper time and on using the freely propagating scalar as the metric factor. A changing receiver, its self-field, and numerical errors are outside that model.

## Exact point trajectory

Use c=.712768189823743 and dimensionless position y=x/c relative to launch. The scalar factor is A=1+b, with b the signed freely propagating pulse. The conditional conformal point action assigns proper time dτ=A√(1−|dy/dt|²)dt. For the direction used by R850, u=t+y and v=t−y. The wave moves toward decreasing x. The unperturbed receiver starts at rest at y=0. Let

    B(u)=∫₀ᵘ b(s) ds,     Q(u)=½∫₀ᵘ b(s)² ds,     I=B+Q.

The metric in this plane is A(u)² du dv. Conserved momentum associated with v gives A²du/dτ=1, and proper-time normalization gives dv/dτ=1. Thus v=τ=u+2I(u), and

    t=u+I(u),     x=−c I(u),     τ−t=I(u),     dy/dt=(1−A²)/(1+A²).

The x–age relation is exact during passage for this geodesic. It does not hold for an arbitrary measured centroid. law.py integrates the polynomial steps analytically and solves for u by Newton iteration. Independent quadrature of the proper-time integrand along the generated paths agrees to under 10⁻⁹ RMS.

For the opposed pair, A=1+[b(t+y)+b(t−y)]/2. Reflection symmetry leaves the central launch stationary, so τ−t=B(t). Reversal changes the sign of B and leaves Q unchanged. Define odd as half the difference of original and reversed responses, even as the half-sum. The original sign starts with a *negative* excursion. All signs and times follow the individual init.py files.

| Experiments | wave | terminal odd x | terminal even x | terminal odd age | terminal even age |
|---|---|---:|---:|---:|---:|
| R850/R852 | one direction | .270752125 | −.000382155 | −.379860 | .000536156 |
| R856 | quarter strength | .067688031 | −.000023885 | −.094965 | .000033510 |
| R873 | opposed | 0 | 0 | −.379860 | 0 |
| R875 | opposite signs, same direction | 0 | −.000764310 | 0 | .001072312 |

Each 60-wide quintic transition is paired with a return 120 later. R875 uses leading midpoints 180 and 390 with opposite signs, no overlap. Its first displacement reaches +.270370 or −.271134. At T=720 both signs have the same residual age and position. The last edge ends at u=540, so the exact geodesic is beyond it from t=540.001072312 onward.

## Bound independent of the path

For any future-directed causal path launched at t=0 from y=0, transverse velocity can only reduce τ. In a one-way wave the Cauchy–Schwarz inequality gives

    τ² ≤ (∫ A(u)² du)(∫ dv) = F(u) = [u+2I(u)] [2T−u],    0≤u≤2T.

After passage the right side equals (T+I∞)²−(y+I∞)². One can also maximize over all endpoints, including those still inside the wave. Here L=max|b′|≤.0031655/32, a=max|b|≤.0031655. For all one-way profiles up to T=720,

    F″(u)=2 A A′(2T−u)−2A² ≤ 4T(1+a)L −2(1−a)² < 0.

Once T−I∞ lies beyond the last edge it is the unique global maximizer. Therefore **τ−T ≤ I∞**, irrespective of the trajectory, final velocity or choice of center. During the wave the maximizing endpoint can differ from that of the point initially at rest. bound.py solves the concave maximum itself, including at T=540 for R875.

For the opposed pair, put E=∫₀ᵀ y′²dt. The speed penalty in τ is at least (1−a)E/2. Integrate b(t±y) using B and subtract the y′ term. The averaged endpoint term is at most B(T)+Ly(T)²/2, and the remaining integral is at most L∫|yy′|dt. Since y(T)²≤TE and ∫|yy′|≤(∫|y′|)²/2≤TE/2,

    τ−T ≤ B(T) − [(1−a)/2−LT] E ≤ B(T).

The bracket exceeds .427 at T=720. No passage assumption is needed. These are exact statements for the analytic incident wave. They make no assertion about an unknown self-consistent metric sourced by the receiver.

## What was measured

Use the moving R36 counter-k2 axial intensity centroid and accumulated phase. Invert each isolated R862 monotone phase curve through t=724 with no extrapolation. This is important for a pulse that advances the reading. Check agreement with R791 through 720. Ages are relative to t. Use 181 samples including both endpoints for 540–720, and test 600–720 separately. [Generated tables](tables.md) include both signs, late means, terminal values, and upper-bound violations, with all scores (`score.csv`) and bound checks (`bound.csv`).

### Motion, common response and differential response

* In the full one-way experiment the late odd mean x is .272881 (W), .269804 (M), versus .270752. The mean odd ages are −.381040 and −.377093 versus −.379860. All four nominal magnitudes agree within .8%. The one-way x RMS errors are .01176 and .00835 during 270–539, falling to .00220 and .00144 over 540–720.
* The even displacement is −.0004004 and −.0004286 versus −.0003822. The even age is +564.65 and +658.65 microtime versus +536.16. Opposed waves leave center motion below 5×10⁻¹³ in the late records and predict zero even age. They give +29.50 and +106.28 microtime.
* Subtracting the opposed result from the single-direction result gives +535.14 and +552.37 microtime even shifts versus +536.16 predicted. The even residuals after this subtraction are −1.01 and +16.22 microtime. The odd M−W waveform changes by just .081 microtime RMS despite removing the displacement. Its rates are +16.6947 ppm one-way, +16.6955 opposed, and +4.1731 at quarter strength. These changes are consistent with a largely common kinematic correction and a receiver-dependent first-order response.
* The identity τ−t=−x/c does not recover the late M−W differential rate. Using the measured odd centroid differences gives +9.31 ppm instead of +16.69 over 540–720, and −13.74 instead of +8.65 over 600–720. Even this inference is aperture sensitive. The odd mean difference in x spans .000727 across R28, R36, R42 while the mean odd age difference spans less than .001 microtime.

### Why an ideal point clock fails

Each of the following entries is **mean measured age minus the maximum allowed along any path** over 540–720, in microtime. The bracketed value is the minimum excess over all 181 times and all three radii for that same sign.

| Experiment | W reversed | M original | W even | M even |
|---|---:|---:|---:|---:|
| one direction | +1208.86 [+642.30] | +2889.81 [+317.78] | +28.49 | +122.50 |
| quarter strength | +296.92 [+156.81] | +698.98 [+76.19] | +1.75 | +7.61 |
| opposed | +1209.68 [+636.12] | +2873.80 [+302.84] | +29.50 | +106.28 |

The other individual signs fall below their bounds. Even means are positive, though individual raw even samples can be negative. A still simpler check applies to **any** local point coupling with its empty-field rate normalized to one. Once the field is identically absent on the measured path, τ−t must be nonincreasing. Original-sign W and M instead have slopes +5.21 and +22.41 ppm in the one-way experiment and +5.14 and +22.42 ppm with opposed waves. For the opposed pair their mean offsets in the last 30 samples exceed those in the first 30 late samples by 771 and 3352 microtime. Symmetry eliminates a velocity explanation.

### R875 return pulse

Reversing the second pulse cancels the integrated odd point response. Over 540–720 the measured odd x still averages −.000909 (W) and −.002620 (M). The even x averages −.000796 and −.000910 versus −.000764 predicted. The odd age averages +942.27 and +2210.76 microtime. Its M−W slope is −51.96 ppm, reversing the sign of the single-pulse differential. The residual changes substantially across the window, so this slope should not be extrapolated.

The predicted age bound for either sign is +1072.3119 microtime from 541 through 720. The optimizer uses the full pulse at 540. Measured mean even ages are +1142.63 (W) and +1453.92 (M). **The even excess stays positive at all 181 samples for both receivers at all three apertures**, with minima +63.33 and +239.76 microtime rounded to .01. This implies at least one sign exceeds the bound at each time. At R36 the original sign exceeds it in 178 W and 147 M samples, the reversed sign in 9 W and 51 M samples. The fixed-site M even excess averages +383.56, near the moving R36 value +381.61. The zero-area pulse thus isolates a mismatch without subtracting a large common odd age.

### Readout and assumption checks

1. Empty-site full-wave maximum error at integer times is .043 ppm or less and area error below 2.0×10⁻⁹ for the available one-pulse controls. The reversed R873 empty trace was unavailable. Its sign follows the specified launch and the linear free scalar equation. These tests do not bound spatial discretization at every site.
2. Synthetic calibration (`calibration.txt`) replays the *isolated* complex clock vector at the predicted point ages with no receiver change. Demodulate at .4, interpolate, remodulate and measure its phase increments. Compare actual phase with this replay using the isolated local phase derivative. At order 15 the even mean excesses are +29.07, +122.78 full and +1.82, +7.67 quarter for W and M. Values at order 11 are +29.07, +122.67 full and +1.82, +7.66 quarter. Order 3 is inadequate, particularly for M. Direct instantaneous vector overlap gives similar high-order means. The raw inverse-spline metric is the primary score. The extra comparisons are diagnostics and carry no rigorous interpolation-error bound.
3. Integrating the point law along the discrete observed centroid is sensitive to the derivative estimator. Unsmooth velocity estimates give spurious large kinetic terms. For the full pulse the resulting even ages are −6263, −6675 microtime, changing to +477 and +512 after a 31-sample cubic Savitzky–Golay filter. The late odd differential rate from either calculation is below .001 ppm in magnitude. The path-independent upper bound avoids this sensitivity.
4. These deterministic records provide no independent statistical replicates. An excess is a mismatch of the stated operational clock with the assumed freely imposed field and ideal clock law. It need not be a violation of proper time in an underlying theory including matter, and no universal gravitational dynamics follows from the agreement of the leading terms.

## Reuse

Run `bash replay.sh` in this directory, with the R408 virtual environment or PYTHON pointing to NumPy/SciPy. It recalculates the analytic curves, checks the bounds, reads the local records, refreshes the tables and lists unavailable inputs. Both R875 signs were added after the initial forecast.

* law.py and point.txt contain profile definitions, analytic predictions and quadrature checks.
* score.py and score.csv store both absolute and parity-resolved readouts. The compressed trajectory files contain R36 series. summary.txt includes aperture, scaling and direction controls.
* bound.py and bound.csv contain endpoint-optimized upper bounds. late.txt checks signs without assuming constant-rate extrapolation.
* calibrate.py and calibration.txt compare direct inverse-phase calibration to synthetic replays. A separate fixed-site comparison is included for all pairs with local field samples.
