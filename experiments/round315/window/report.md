# Does a nearly parallel wave discrepancy reach a receiver?

**Yes in the prescribed, coherent tensor experiment, with important scale conditions.** A detector of fixed size over fixed elapsed time converges for the tested cones. A discrepancy can remain as the grid spacing goes to zero if the duration increases as inverse spacing squared. With the narrow cone, keeping an appreciable absolute signal also required increasing the detector size. The improved propagation rule greatly reduced these errors.

## Preparation and readout

This extends the R305 forced-mode study using the assumed R304 Einstein interactions. The scalar input is a coherent superposition of plane waves of magnitude p=.6, with unit total amplitude uniform in solid angle up to a cone half angle α. A transverse plus-polarized tensor wave of magnitude k=.4 travels on the cone axis z. Both inputs are made real by adding their conjugates. The induced response is the coefficient linear in each input, which in principle can be isolated by reversing each sign. We solve that coefficient directly. The plane waves extend indefinitely and the tensor drive is supplied. The receiver is spatially finite. This setup does not constrain total input energy or model creation of the incoming tensor by a bound object.

The receiver samples the scalar at ±R on x and y and takes the difference of the two pair means. In coordinates where free limiting speed is one, R is 20/c or 20n/c, with c the conversion factor in R304. These distances are 100n and 100n² actual lattice steps. Each incoming ray at polar angle θ and azimuth φ contributes with spatial weight

    L = cos(pR sin θ cos φ) − cos(pR sin θ sin φ).

The origin and the same receiver rotated by 45 degrees measure zero by reflection and exchange symmetry on this axis. verify_cone.py checks these controls on a full ring of 16 rays. Exchange symmetry allows integrating the main receiver over one eighth of the azimuth. Integration in 1−cos θ gives a uniform solid-angle measure.

For each driven mode with natural frequency w, drive frequency z and forcing coefficient f, the symmetric launch in R305 gives a response proportional to

    f/D [exp(−izt) − (1+r) exp(−iwt)/2 − (1−r) exp(iwt)/2]
    r = sin(zH)/sin(wH),     H=.8/n.

D is the exact frequency denominator. In continuous time r=z/w. Sum over k and −k and include conjugates. Multiply the real signal by exp(iΩt) with Ω the collinear sum frequency of the tested law. Average it with weight 1−cos(2πt/T). We evaluate the three exponentials using the exact geometric sum over the ticks. Direct integration on a subset through n=16 differed by less than 5 × 10⁻¹¹ relatively. This is a phase-referenced signal in one specified gauge. A relational gravitational observable requires a coupled apparatus and a prescription for physical positions and elapsed time.

## Scale experiments

For α=.2/n, n=128 and time 25.6, the fixed-arm continuum amplitude was 9.15 × 10⁻¹¹. Its relative complex discrepancy was .00184%. At T=25.6 n² the amplitude was 1.58 × 10⁻⁶ and the discrepancy was 16.995%. Multiplying the arm by n at this longer duration gave amplitudes .0190255 and .0188631 and a relative complex discrepancy of 16.995%. The amplitude magnitudes alone differ by only .85%. The phase carries most of the discrepancy.

Here is the limit calculation. Put x=(1−cos θ)/(1−cos α). At the shrinking angles the continuum forcing is −.0144 x cos(2φ)/(√2 n²). The leading denominator is −(.0096 x + A)/n², where A is zero in the continuum and .047230625 for the original axial rule. The particular response is multiplied by 1−W(12.8(.0096x+A)), where W(s) is the unit-interval transform of the Hann weight with phase exp(ist). For fixed R the spatial weight supplies another 1/n². The limit of the rescaled signal agrees with the n=128 calculation to .002% or better. At fixed time the forced mode itself falls as 1/n². Thus the fixed-arm short-window signal falls as 1/n⁴. With additive error bounded by η per detector sample the complex output error from the two pair means is at most 2η. Resolving the fixed-arm effect at arbitrarily high refinement needs increasing precision.

For α=.2 held fixed, the original detector error at n=128 was .00170% at time 25.6 and .47491% at time 25.6 n². Even with a fixed cone, individual incident frequencies depend slightly on orientation. In the long window the small frequency differences accumulate. For direction v the first orientation-dependent term in squared frequency is B₁ p⁴ Σvᵢ⁴/n². Relative to the axial reference the argument of W tends to −12.8 B₁ p³(Σvᵢ⁴−1). The nonresonant homogeneous waves and difference drive average away except on measure-zero sets. Integrating the remaining drive predicts limiting discrepancy .470885%. As a follow-up we formed a reference from the two complex launch fields at the center, with both input quadratures assumed measurable. This averages the demodulation over incoming frequencies. It gives .12025% at n=128 and a predicted limit of .10222%. An imposed time window and sampling schedule are still needed. In receiver.py the reference integral uses degree-five interpolation across the actual narrow reference-frequency interval. Repeating with degree three changes the result by less than 10⁻⁸ relatively.

## Same counter, different propagation

R316 changes local fifth-step differences consistently in the linear modes and tensor coupling. In the axis-only law B₁=−(1+K)b_time/c² with b_time as defined in stencil.py. In the mixed law B₁=0. The additional factor 1+K in the axis-only prediction follows from the limiting fifth-step weight. With growing time and arms and a narrowing cone the mixed law cut the discrepancy at n=128 from .169948 to .000004628. The sixth-order version gave .000002206. For the fixed broad cone, fixed arm and growing time the axial adjustment alone still left .000227818, close to its predicted limit .000227748. The mixed law gave .000002866. The difference between 24-by-9 and 48-by-14 angular quadratures, computed relative to the paired complex difference, stayed below .0001 for the two finest refinements. Neither higher-order rule is selected by the counter operations alone.

Run sh replay.sh. Each cone output row gives n, reciprocal cone-width factor, duration, arm multiplier, continuum and grid magnitudes, complex relative discrepancy, relative contribution from the difference drive, then both complex outputs as real and imaginary pairs. The code relies on the surrounding R304, R316 and R250 files. The two directional instruments in R317 give a further test of what the propagation correction misses.
