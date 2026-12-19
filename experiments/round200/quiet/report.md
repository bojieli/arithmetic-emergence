# In this ranging experiment arithmetic fails first under random observation noise

**At additive noise σ = 10⁻⁸, the independent five-site validation recovered every launch offset and every range. The original arithmetic rule returned 334 correct answers and 44 wrong. Using the known structure of the two interacting pairs gave 540 correct, zero wrong and 85 abstentions.** All 525 controls were silent for the guarded rule. At σ = 10⁻⁷ the same guard refused all arithmetic readings, even though 624 of the 625 range estimates still passed.

The direction reverses under a common timing bias. For a shift of +.01 in sampling time, every range estimate in the original five-site audit failed its .005 tolerance, while 495 arithmetic estimates were still correct. A coherent change in sampling time closely imitates a change in travel distance. Independent errors in the waveform disrupt the much smaller phase-dependent components used for arithmetic.

## What was measured

Two pairs of compact waves are launched simultaneously from the axial positions ±(3+s) and ±(6+s), with one unknown s in [−.14,.14]. Their strengths vary independently by ±25%. Two counter harmonics carry the four inputs a,b,c,d in the periodic transverse pattern. The sought arithmetic observable is $ab-cd\bmod 5$. A random shared phase on the right waves removes the absolute product phases. The observer is supplied with the physical sampling scale, model, allowed source family, phase convention and five candidate starting offsets. The unknown start is one of 0,.2,.4,.6,.8.

The observer receives 61 observations every .2 units at each of five central axial positions. Each scalar is a transverse mean. The fit uses the first 53 times and reserves eight for checking forecasts. A single axial sensor therefore still represents a spatial average over the transverse section. Even a successful fit requires a time series, a detector calibration, known launch family and an externally supplied length standard. It is offline parameter estimation. The experiment does not show that an observer inside the model knows when to start watching, determines its own units or detects an unknown event online.

## Independent audit of the stored data

The original experiment supplies a weak-field template generator. This audit reuses it but implements a separate inverse with a projected derivative update. It searches five offsets and a .01-spaced range grid, fits 16 linear coefficients by orthogonal projection, then refines the winning range. All archived predictions and perturbed fits were generated before decoding their keys. On the original clean observations the two implementations agreed on all 1,150 labels including blanks and all 625 active starts. The largest active shift discrepancy was $2.21\times10^{-8}$ or less. All held-out five-site forecasts passed the 1% relative-error criterion.

The five-site median scalar RMS across active records was $7.81\times10^{-5}$. Noise σ = 10⁻⁸ corresponds to about 0.013% of that scale. Each perturbation level reused the same standardized random draw for a paired comparison.

- Across all five sites, σ = 10⁻⁹ retained all 625 archived answers. At σ = 10⁻⁸ there were 346 correct, 56 wrong, 223 silent and all 625 ranges passed. At σ = 10⁻⁷ only 30 correct labels remained while 624 ranges passed.
- At σ = 10⁻⁸ the central three gave 238 correct labels, the adjacent pair 169 and the separated pair 196. Each passed all 625 range tests.
- A single center record gave 623 correct and two blanks without added noise. The outermost right record gave 625 correct. Yet at σ = 10⁻⁹ these fell to 26 and 43 correct, respectively. Both still recovered every range and start. In the clean runs both single-site fits predicted the complete withheld section to within 1% on all 625 cases. Good waveform forecasts can coexist with unstable estimates of small components.

## Why the sensitivities differ

For one candidate start let $X(s)$ denote the matrix of predicted template columns. The fitted observation vector is $y=\kappa X(s)c$, with $\kappa=.00032$. The 16 coefficients are four sender powers and six complex cross terms written in real quadratures. Let $X=QR$ be a thin QR factorization,
$$
d=X'(s)c,\qquad p=(I-QQ^\mathsf T)d.
$$
Only p carries range information that cannot already be reproduced by changing c. At fixed winning start and near zero residual the local changes under measurement error $\eta$ are
$$
\delta s=\frac{p^\mathsf T\eta}{\kappa\,p^\mathsf Tp},\qquad
\delta c=R^{-1}Q^\mathsf T(\eta/\kappa-d\,\delta s).
$$
For fitted complex pair sums U and V and geometric mean powers A and B of their two inputs, the radial decoder uses
$$
M=\sqrt{\max(0,\,2+(|U+V|^2-A^2-B^2)/(AB))}.
$$
Differentiate the unclipped branch with respect to the 16 coefficients, $g=\nabla_c M$, and set $w=QR^{-\mathsf T}g$. Then
$$
\delta M=\frac1\kappa\left(w-\frac{w^\mathsf T d}{p^\mathsf T p}p\right)^\mathsf T\eta.
$$
With independent errors of standard deviation σ, multiply σ by the norms of these two observation gradients to estimate the two standard deviations. Small singular directions in the template fit can amplify errors in the quadratures without disturbing the travel-time component. On five sites the median inflation in the magnitude gradient from estimating the shift alongside the amplitudes was only 1.006. Most of the sensitivity was already present with the shift held fixed.

Dividing the range tolerance .005 and the arithmetic radius .09 by those norms gives a local one-standard-deviation comparison, not a success guarantee. The median scales were $4.86\times10^{-7}$ for s and $7.46\times10^{-9}$ for M on five sites, a factor of about 65. At the center alone they were $1.94\times10^{-8}$ and $2.95\times10^{-11}$. At σ = 10⁻¹¹ the five-site RMS ratios of empirical to predicted changes were 1.00000 and .99998. The approximation can break down at clipping, changes of winning template, or large errors.

Timing perturbations use cubic interpolation within the first 53 observations, including one-sided extrapolation at endpoints. There is no use of the eight reserved observations. This is a controlled resampling test on existing data, with no exact off-grid trajectory available. For jitter uniform in ±.01, shared across sensors at each time, the five-site fit retained 583 ranges and 200 correct labels, with 112 wrong labels. In contrast a coherent timing offset produces $\eta\approx\dot y\,\delta t$. The median predicted $ds/dt$ was −.99469, versus −.99471 observed for +.001. The standard travel-time component therefore biases s almost one for one.

## Testing a constrained decoder on fresh trajectories

The original inverse allowed three transverse waveform families simultaneously per pair. The known launch selects only one per pair. An exploratory comparison on the archived observations prompted a separately specified fresh validation. For each of nine choices of families fit four powers and two complex amplitudes. Pick the smallest residual and refine the range within .01 of the original estimate. The phase rule estimates the label from the angle of $U\overline V e^{.181i}$, with a unit-circle chord acceptance radius .09. It uses the common random phase cancellation directly. A chord tolerance and a radial tolerance are geometrically different, so the same numerical value does not imply equal coverage.

Before generating the second set, validation.md specified the power, magnitude and residual gates, with no noise level supplied at inference. The guard requires powers in [.40,1.80], pair amplitudes consistent with the fitted strengths to 20%, and residual RMS below $1.5\times10^{-8}$ using nine fitted degrees of freedom. The objective at σ = 10⁻⁸ on five sites was at least 500 correct with no wrong or control activations. At σ = 10⁻⁷ zero false positives was required even if every reading was refused.

New serial simulations used all 625 ordered quadruples, 500 unique single omissions, and 25 disabled controls with independently drawn nuisance parameters and noise. At σ = 10⁻⁸, the unconstrained phase rule gave 367 correct, the constrained magnitude rule 536 correct and seven wrong, the constrained phase rule 542 correct and zero wrong, and the guard retained 540 of those 542. The guard met both frozen criteria. At σ = 10⁻⁷ unguarded constrained phase still accepted 24 wrong answers, whereas the guard returned no labels. That result is a rejection test, with zero coverage. At σ = 10⁻⁹ all five-site labels passed.

These safeguards did not generalize perfectly to reduced apertures. At σ = 10⁻⁹ one center alone gave 63 correct and three wrong guarded answers, with the remaining 559 silent. The rightmost site gave 77 correct and one wrong. A quality gate derived for the five-site geometry cannot ensure the same reliability after losing four sites. No finite set of successes demonstrates a universal noise threshold. A single deterministic trial was run per label and noise levels were paired, so these counts should not be interpreted as independent estimates from repeated random trials under every condition.

See [Reproduction and data dictionary](README.md) for the archive, source hashes and all condition codes.

