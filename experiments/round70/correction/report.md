# Can a clock be predicted from its energy and initial velocity?

**Summary.** In ten launches, the two observables sufficed to predict both **average rates** within 0.1%. Two pairs of launches prove that the same inputs cannot predict **local rates** to that precision throughout these runs.

![Minimum unavoidable rate errors for two matched pairs](pairs.png)

## A direct test of what two numbers can determine

The wave carries two signals. One is the common carrier on five internal copies of a spatial lattice. The second is a small phase variation across the copies, called the tag. In [the previous experiment](../../round65/modesum/report.md), a small change in the transverse profile affected both phases. We now vary the width and amplitude independently and ask whether initial energy and velocity contain enough information to recover the resulting clock signals.

We used two nominal boosts, 0.27 and 0.40, two transverse width factors, 0.96 and 1.04, and two neutral peak amplitudes, 0.96 and 1.04. These eight launches form the main factorial test. At each boost we added one wider packet with its amplitude and nominal boost chosen to match the narrower, lower-amplitude packet's **measured** neutral energy and initial velocity. Energy means the discrete field diagnostic at launch. Velocity means the energy center displacement across the preceding tick divided by 0.2. The paired packets share the same launch phase convention.

For each launch a separate pilot writes a weak signal inside radius eight at time 46. We test four possible phase angles against eight candidate classes and let the full nonlinear field evolve for 120 units. We measure both phases at the neutral center. The tag is weak enough that we can also predict its behavior with the derivative of the field equation about the neutral packet. The [protocol](protocol.md) specifies the target angles, timing and error tolerances. The [methods](methods.md) describe the launch construction and the lower bound.

## A limit that applies to every shared prediction

Each paired launch gives identical E and V to eight significant digits. At each time a deterministic prediction based only on those reported numbers must be the same for both members. If their true rates differ, the prediction must miss one member by at least half of the separation in absolute units. For rates normalized by each trajectory's own full mean, the corresponding lower bound is the separation divided by the sum of those two means.

The first pair had launch energy 551.17267 and initial velocity 0.27289626. The second had energy 574.24739 and velocity 0.37932362. Even before rounding, the largest within-pair relative energy difference was below 1.15 × 10⁻¹⁴ and the largest absolute velocity difference was below 3.61 × 10⁻¹⁵. The argument uses equality of the two **reported** numbers. It makes no claim of equality between infinitely precise real values.

Across 20-unit windows the worst unavoidable errors in the first pair were at least 0.267% for the carrier and 0.486% for the tag. In the second they were at least 0.280% and 0.521%. The unwritten neutral controls independently gave the same carrier bounds to three decimal places. The effect is present without the write. The criterion was 0.1%.

For the 120-unit mean the corresponding bounds were at most 0.0124% on these pairs. A supplementary scan found that every tested window length from 10 through 50 in increments of 10 exceeded the local tolerance somewhere for both signals in both pairs. At 60, 80, 100 and 120 the bounds fell below the threshold. This leaves accuracy possible for longer averages. It does not prove a universal averaging scale.

## Testing actual predictors

The forecast manifest (`freeze.sha256`) had SHA-256 `5a306dcbeeceec118314dcb3267ed92f30164171fe44bd2ab51b2fa382b9df1f` before the new nonlinear observations. Each setting passes only when all four tested angles pass. The mean slope fits the whole record. Integrated phase compares the unwrapped phase change from writing and requires a maximum error below 0.20 rad in addition to both mean rates being within 0.1%. Local rates use every 20-unit fit and the same 0.1% tolerance relative to the observed full mean.

**Energy and velocity alone.** We computed the stationary transverse launch matching those two measurements and evolved its reduced axial equations. This decoded the four written angles at every tick in all ten launches. It passed the fine phase test in 9/10, both mean rates in 10/10, the integrated clock test in 8/10 and the local test in 0/10. The worst angular miss was 0.231 rad.

**Initial profile projection.** This second forecast takes the true initial shape and projects it onto a stationary transverse profile by least squares. It uses the known nominal boost and the same reduced axial solver. It also decoded all four angles throughout and passed fine phase in 9/10. Both mean rates passed in 10/10, integrated clocks in 6/10 and local rates in 0/10. Its peak angular error was 0.261 rad. More detailed inputs did not compensate for discarded transverse dynamics.

The factorial cases separate the dependence on launch conditions. For the eight primary launches, the energy and profile predictors passed integrated clocks in 6/8 and 5/8 respectively. They both passed all four narrower launches, with 2/4 and 1/4 among wider ones. The corresponding counts were 3/4 and 3/4 at the lower peak, 3/4 and 2/4 at the higher peak, 3/4 and 2/4 at the slower boost and 3/4 and 3/4 at the faster boost. Both missed fine phase on the wider, lower-peak launch at 0.27. In the zero-based case list (`cases.txt`), energy missed integrated clocks in 2 and 8, and profile projection in 2, 3, 4 and 8. All three methods passed late phase tests in all ten launches.

**Full spatial variation.** This forecast uses the known initial field on the complete grid and evolves the neutral field and its first variation. It passed every criterion in all ten launches. The largest tag angle miss was 0.02388 rad and the worst local tag rate discrepancy was 0.0181%. No measurement of the finite-amplitude moving tag was used in the forecast.

## What one more measurement buys

In a [retrospective extension](inverse.md) we added the real central neutral field at launch. Given the known Gaussian launch family, three measured numbers can now constrain three parameters. After rounding every observation to eight significant digits, Newton iteration recovered the width within 3.47 × 10⁻⁸, the peak within 3.69 × 10⁻⁸ and the nominal boost within 4.44 × 10⁻⁹ in these ten cases.

We then reran the full spatial first variation using the recovered initial states. All ten passed every criterion, with peak tag error 0.02388 rad and maximum local tag discrepancy 0.0181%. Thus the entire initial grid did not need to be supplied as input for this particular family. The spatial calculation was still required by the successful method. The extra observation and the model of the launch are both important. An arbitrary field could have many more independent degrees of freedom, and these ten inversions establish no general uniqueness theorem.

## Implications

The two launch observables describe the packet incompletely at this precision. The bound concerns the particular phase quadratures, numerical clock and velocity definition. It does not test a comparison between identical clocks following different worldlines. Different shapes can have different internal dynamics even at the same reported energy and initial velocity. The imposed boost at preparation, chosen microscopic time step, weak tag and external writer also limit the inference. These simulations cannot establish or refute universal relativistic proper time.

[Reproduction and checks](replay.md)
