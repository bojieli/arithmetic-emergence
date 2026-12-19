# The response of the high-frequency carrier depends on the interaction

**At fixed physical box size, halving the lattice spacing left the upper-band outward acceleration almost unchanged with the full coupling. With the one/four blend it fell to 24.1% of the original magnitude.** Both laws still gave inward acceleration for a lower-band probe. All comparisons below normalize the mean acceleration by the inward point-source estimate for the corresponding resolution.

![Measured acceleration by resolution and law](spacing.svg)

## What was held fixed?

A positive-curvature harmonic-1 Gaussian packet evolved without a drive from t = 0. At t = 56 we added a harmonic-2 probe at distance 30 and measured the velocity of its signed conserved charge through t = 64. Widths of 12 and 5 and normalized amplitudes .05 and .01 were common to both resolutions. We used the same two R129 sextic laws as R126. The larger physical source width and longer times of R126 were changed before this experiment so that we could fit matched physical volumes at finer resolution.

The spacing and time step were both .2ε. In a box of physical side 120, ε=1 and ε=.5 required N600 and N1200 with 320 and 640 total updates respectively, plus one extra slice to form the final centered position. Companion comparisons at physical side 128 used N640 and N1280. Both spatial and temporal resolution changed. The bare stencil weights K = K₀ε² and H = 1+K₀−K also change as specified by the refinement family. The physical propagation speed in the point estimate was therefore recalculated at each spacing. A finer run in this family does not just add sites to an identical microscopic rule.

## Results and limits

The dimensionless acceleration was ΔV/(8 c²η), where η = −γ J/(4π c² d²) for positive source distance d. With the full coupling the lower response changed from +.83985 to +.78350 and the upper response from −1.13577 to −1.11674. With the blended coupling the lower response changed from +.75790 to +.69739 and the upper response from −.14081 to −.03394. The signs and predeclared refinement comparisons all held.

The R130 isolated-carrier analysis gives a negative coefficient of order ε² on the upper branch of the blend. The corresponding full-edge coefficient tends to a negative constant. Here the ratio of the two upper responses on refinement was .241 for the blend and .983 for the full law. Two resolutions are insufficient to measure an asymptotic exponent. The R130 upper physical frequency diverges in the same limit. A sector restricted to finite physical frequencies would require a separate demonstration of dynamical closure.

The finite-time forecast includes the temporal recurrence and first-order Gaussian gradient response of R126. We scaled spatial curvatures by ε², used physical group velocity and updated the launch frequencies. The analytic strength J was .000782253 at ε=1 and .000782226 at ε=.5. With no adjustment to measured gradients, all eight velocity changes agreed within 16% of forecast and the worst relative L² velocity trace discrepancy was 15.36%. The finite packet's measured gradient was weaker than the central static point prediction in every primary case.

## Controls, including a failed prediction

Relative charge drift stayed below 1.23 × 10⁻¹⁵ and the independent current–centroid identity held within 4.62 × 10⁻¹⁵ absolute. The periodic cut contributed at most 2.41 × 10⁻³⁰ in velocity. Full W evolution with one probe at ε=1 agreed with the reflected pair to 6.20 × 10⁻⁸ relative. Changing the box length from 120 to 128 changed velocity shifts by at most 1.52%. Source-free and zero-coupling controls gave less than 2 × 10⁻⁷ of the response in magnitude. Multiplying the half-source response in the finer blended case by four recovered the original within 3 × 10⁻⁷ relative.

Projecting the prepared source onto its neutral field before introducing the probe changed velocity by more than the predicted 5% in three of eight cases. At ε=.5 the changes were 6.00% in the full upper test, 5.94% in the blended lower test and 5.71% in the blended upper test. All coarser tests met the 5% target. A freeze of the already-emitted field would omit continuing emission. The separate R131/emission experiment checks the charged remainder independently.

As a secondary predeclared test, we integrated the retarded Gaussian field with its nearest periodic images, convolving the source profile with the initial probe charge profile. At length 120 the resulting gradient estimates relative to a point source were .91687 and .86381 as spacing decreased. The largest absolute discrepancy in these ratios across both carriers, laws and boxes was .02612. The full interaction consistently produced a larger gradient than this approximation and the blend a smaller one. The analytic approximation uses just the resting eigenvalue and neglects the finite source momentum distribution, on which the coupling operators differ.

## Replay

Run `sh replay.sh` here with Python 3 to verify hashes and rerun the analysis, predictions and figure. The acquisition keys for `sh launch.sh KEY` are listed in config.py. The original GPU data used full double precision and the two exact reflection symmetries except for single-probe controls. R119/delayed defines the magnetic cells. R126/lower provides the common model and the independent ε=1 reference checked by forecast.py.
