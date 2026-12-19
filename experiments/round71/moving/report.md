# A moving neutral carrier can amplify transverse perturbations

**At nominal speed 0.25 the unperturbed carrier kept over 96% of its energy near its center for 480 time units. Over the same interval, a small, deliberately shaped transverse perturbation grew 288-fold in that moving window.** Two perturbations shaped like the carrier grew less than twofold in the same transverse mode. The 288-fold gain depends strongly on axial microstructure. A different mode admitted a 41-fold gain even for low axial harmonics.

These are finite-time displacement and velocity gains on the no-write trajectory. They establish sensitivity under the stated norm. They do not establish an asymptotic exponent, loss of a product reading, failure at the original observation time, or a universal speed dependence.

## Preparation and measurement

We followed the [screening protocol](protocol.md) and used the [R66 joint](../../round66/joint/report.md) neutral launch, the [stationary transverse profile](../../round69/extension/report.md) g and the [normal operator](../../round70/normal/report.md) L. The base has a length-300 axial ring w with spacing and time step 0.2. A 60-unit run-in precedes the perturbation. The x,y,counter cell stays uniform. We appended one 150-site localized axis j and tested perturbations of the field g(j)u(t,w). The archived circular energy centers and our CPU centers agree to within 1.57×10⁻¹³ over 600 observations at each of the four speeds.

For Lv=λv the first variation v(j)h(t,w) satisfies, for ideal log force away from zeros,

    δ²_t h = [¼δ₁ + Dδ₅ + 0.2 log|u| − 0.8 − λ] h.

Each δ on the right is the unscaled centered second difference. In refinement F the axial spacing and dt are 0.2/F and D=1.01F²−0.01. The extra axis stays unchanged. The screening derivative uses the regularized axial force in the tails as detailed below. Index zero is the in-profile mode. Positive indices are transverse.

The state norm is the Euclidean norm of displacement and backward velocity in the model units. All inputs vanish beyond five units of the post-run-in center. Outputs use that same radius around the independently measured neutral energy center, or the entire ring when explicitly indicated. This fixes the measurement trajectory for all perturbations. A center estimated from a perturbed field could move. We recompute energy fractions from the R66 diagnostic, which is not an exact invariant.

## Carrier drift and first screen

The following values at time 480 summarize the unperturbed trajectory and the largest observed transverse response in the moving window across 149 transverse modes, each with 12 trial inputs. Drift is the displacement relative to nominal travel since perturbation. The carrier fraction is the minimum over all sampled times through 480.

    Nominal    Fitted speed    Drift    Carrier fraction    Trial gain    Mode
    0            0.00000      −0.002         96.08%           119.86      69
    0.25         0.24143      −4.106         96.78%            70.99      60
    0.35         0.33267      −8.341         97.12%            51.48       3
    0.45         0.41609     −16.266         98.10%            31.37       1

The measured trajectory matters. At the two faster launches the nominal center misses the measured center by more than one aperture radius. A large disturbance can also lie outside the carrier. At 0.35, mode 3 reached a whole-ring gain above 11,600 in the screen while the largest observed core gain for that mode was 51.48. We did not establish whether that extreme whole-ring response persists at higher resolution.

Each trial uses the normalized response to the initial displacement profile, its centered time derivative as a displacement, or ten independent standard Gaussian vectors across both channels. The two shaped inputs have zero initial backward velocity. The Gaussian directions are reused across modes to permit comparisons. For an operator M, ‖Mz‖≥‖M‖ |⟨z,r⟩| for a top unit right singular vector r. Thus max ‖Mz‖ / 0.2 over ten unnormalized Gaussian draws is an upper bound except on an event of probability at most erf(0.2/√2)¹⁰ under ideal independent sampling. A union bound over 9 conditions, 150 candidate modes, 4 times and 2 windows gives 0.000109 or less even allowing adaptive choice of a mode from that set. The seeded numerical draws are pseudorandom and the bounds are loose. We next avoided reliance on this probability for selected cases.

## Measuring poorly aligned directions

As a follow-up, we propagated **every coordinate basis vector** on the allowed input support. This constructs the entire transfer matrix into the moving aperture for one transverse mode. Fifteen steps of power iteration give a trial unit vector and hence a lower bound on its operator norm. Its Frobenius norm is a deterministic upper bound up to numerical error. No claim that the iteration finds the exact optimum is needed. Modes in this analysis were selected after the first screen.

At speed 0.25, mode 60 has λ=2.56426745. At 480 the two shaped inputs gave gains 1.88 and 1.92. A Gaussian trial gave 70.99. The matrix test bounded the gain between 287.94 and 405.04 to displayed precision. Holding fixed the input chosen at 480 gives the following time series.

    Elapsed time                60        120       240       480
    Tangent gain                2.68      5.02     18.84     287.94
    Nominal center drift       −0.50     −1.01     −2.06      −4.11

The late log gain slope over 240–480 is approximately 0.0114 per unit time. It is a secant estimate on a single trajectory. At time 120, corresponding approximately to the original joint observation duration, the gain is about five. The optimized mode-1 response at 0.25 grew approximately linearly, with lower bounds 5.51, 10.47, 21.19 and 41.49. Such behavior can also arise from a displaced or tilted trajectory. The norm retains neutral drift directions. In-profile perturbations at 0.25 reached a lower bound of 86.76 at 480.

## Full nonlinear cross-check

We independently evolved all 150 × 1500 sites for the selected case, with both spatial directions active and the original squared-amplitude floor 10⁻¹⁰⁰. Start with the run-in slices g u and add ε v h to the current slice and ε v(h−dt b) to the previous one, where (h,b) is the unit input selected at 480. The R70 eigenvector v is normalized. Project the nonlinear field and backward velocity onto v, divide by ε, then restrict to the original moving aperture. The ideal unperturbed projection vanishes by orthogonality. This is a one-sided diagnostic that includes numerical leakage from the background.

At ε=10⁻⁷ the measured gain at 480 was 287.98705 and the relative vector discrepancy against the tangent prediction was 0.0001922. At ε=10⁻⁹ it was 287.93742 versus 287.93734 predicted, with relative vector discrepancy 5.21×10⁻⁷ or less. This checks a genuine finite perturbation of the moving neutral solution. Its final absolute norm in the latter test was still only about 2.88×10⁻⁷. We have not measured saturation, backreaction on the clock or an arithmetic error.

## Which scales matter?

The selected input changes rapidly from site to site. Its sum of squared differences within the aperture is 3.58 at stride one versus 0.369 at stride five, with initial squared norm one. We restricted the input basis to the constant and the first two real Fourier harmonics in each channel across the ten-unit input interval, zero outside. The hard boundary remains, so this is a restriction on the shape inside the aperture. Bounds below are numerical lower and upper estimates on the gain at 480, rounded for readability.

    Speed    F    Mode      Unrestricted         Low harmonics
    0.25     1      60      287.94–405.03          2.03–3.85
    0.25     1       1       41.49–42.62          41.31–41.38
    0.25     2      60       82.05–160.29         11.62–12.50
    0.25     2      69       87.86–139.91         60.27–60.45
    0        1      69      410.14–575.11         38.79–39.26
    0.35     1       3      184.22–217.97         14.50–15.56
    0.45     1       1       78.07–95.04          39.66–40.22

The change under refinement rules out treating the coarse 288-fold number as resolution-independent. Low harmonics can still produce substantial gain. At F=2 the 0.25 carrier drift at 480 shrank to −1.00. Only selected modes were tested under refinement and in the following controls.

## Phase, ring and floor controls

For the 0.25 mode-60 randomized and shaped screen the best gain of 70.99 became 73.51 on adding 1.5 time units to the launch oscillator argument, and 71.10 on doubling the ring length. The squared-amplitude floor changes from 10⁻¹⁰⁰ to 10⁻⁴⁰ and 10⁻²⁰⁰ gave differences under 3×10⁻¹¹ in that particular screen gain. We retain the original launch oscillator integrator in all floor variants.

For squared cutoff δ the axial derivative used is 0.1 log u²−0.8 above threshold and 0.1 log δ−1 below. The lifted derivative can differ from the separated one where |u|≤√δ/min g. The local difference in the tangent coefficient is bounded by 0.2 max|log g|+0.2 < 2.13 by Lipschitz continuity of the clipped logarithm as a function of log amplitude and the possible derivative jump. This compares coefficients evaluated at the factored background. It does not bound long-time accumulated errors of the full trajectory. Up to 45.8% of the axial sites were potentially affected at 0.25 under the standard cutoff, mostly in remote tails. As a support check for the first Gaussian mode-71 input, the maximum ratio of the displacement norm on those sites to the global state norm was below 3.70×10⁻⁴⁵. This check alone says little about other inputs. The direct nonlinear projected test above separately addresses the chosen mode-60 input.

## Replay

Use Python 3.10+ and a C++17 compiler. Run `python3 run.py` for the screening protocol and `python3 audit.py` for the transfer matrices, restricted bases and nonlinear test. Both are CPU only. They use R66 data (`../../round66/joint/samples.txt`), R69 profile (`../../round69/extension/results.json`), R70 spectrum (`../../round70/normal/results.json`) and the R70 Jacobi solver. The screen stores all trial gains and the audit stores the chosen input vectors. Repeat runs reproduced the screening records and the transfer and nonlinear results here. Different standard libraries may generate different Gaussian sequences. No perturbed graph topology, writes, or additional field species were introduced.
