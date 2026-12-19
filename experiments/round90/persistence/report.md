# Do the concentrated waves survive a longer observation?

## Selection and controls

The [protocol](protocol.md) selects the three passing width-7.5 cases and the first four passing amplitudes for width 9.5, with a weak reference for each. This rule was fixed while [round 88](../../round88/focus/report.md) was still acquiring the wider family. The amplitude-100 width-9.5 case also passed the shorter test but falls outside that cap. An additional mirror run reverses the axial phase of the width-7.5, amplitude-100 packet.

For width 7.5 we enlarged the periodic grid from 400×400×900 to 500×500×1280 and doubled the observation duration from 224 to 448 model time units. For width 9.5 we enlarged it from 500×500×1000 to 540×540×1360 and doubled the duration from 361.6 to 723.2. Each site has the same five counter values and all launches use the same unforced upper-band rule as round 88.

The local nonnegative detector M is one fifth of the sum of the ten squared pairwise differences among those counter amplitudes. Neither a reference simulation nor the background amplitude enters M. We use the same round 87 confinement criteria throughout the second half of each enlarged run. During its first half, the two width ratios and the share in the original cylinder of radius and half-length twice the launch width must agree with the earlier smaller trial within 0.02. A separate test asks whether at least 70% of the initial central fraction remains inside a smaller cylinder of radius and half-length equal to one launch width, with participation volume below twice its initial value. A packet can preserve its center and spread at larger radii.

## Secondary action measurement

The [supplement](supplement.md) added a detector before the first enlarged launch. Write Z for the first complex Fourier harmonic around the five counter copies, normalized as in round 77. The signed action is the sum over all spatial sites of

    Im[conjugate(Zₜ) Zₜ₋₁] · 0.008 / h.

In the tangent equation, the spatial operator in one counter harmonic is Hermitian and the time-dependent derivative of the background force is real and scalar. Multiplying the recurrence by conjugate(Zₜ), summing and taking the imaginary part gives exact conservation of this action. In the full nonlinear system different harmonics can couple. The action is a separate diagnostic, with no assumption that it is a positive local energy. An independent calculation of the action at launch uses the known complex Floquet ratio and finite Gaussian overlaps of the two slices.

## Center and full width are different observations

For width 7.5, all three strong launches exceeded the 1.25 limit on both width ratios by T=448. The weak reference grew by factors 2.527 transversely and 1.970 axially. At amplitude 100 those factors fell to 1.367 and 1.543. That case still passed the central fraction and participation volume test, retaining at least 73.1% of its launch central fraction. Amplitudes 70 and 80 retained only 62.2% and 67.8% respectively at their weakest late observation.

![Transverse width and signed energy excess on the enlarged grid](focus.svg)

For width 9.5 at amplitude 60 the moving center traveled 147.2 units by T=723.2. The whole packet's maximum late transverse and axial RMS width ratios were 1.265 and 1.341. The corresponding weak reference ratios were 2.537 and 1.980. Although both strong-packet widths exceeded the gate, the fraction inside one launch width was 54.1% at the end compared to 53.4% at launch. The larger aperture retained at least 90.8% throughout the final half. The center therefore retained substantial contrast while the second moments grew. A broader tail is consistent with these measurements.

The signed instantaneous Hamiltonian difference in the figure crosses zero several times for both packets. It cannot be interpreted as a conserved positive mass. The packet width and center fraction refer to simultaneous differences between counter copies. They do not depend on this energy diagnostic.

## Outcome of the prolonged test

None of the seven repeated strong cases passed all primary criteria over the doubled durations. Five passed the secondary central-fraction and participation-volume test. Each of the four strong width-9.5 launches ended with an axial width above 1.34 times launch. At amplitude 80 the transverse ratio stayed at or below 1.124 in the second half, yet the axial ratio reached 1.450. At least 92.70% of the counter weight remained inside the larger cylinder.

At matched earlier ages the width-7.5 cases passed the finite-volume comparison. The width-9.5 cases at amplitudes 60, 70 and 80 missed its axial tolerance, with maximum absolute differences of 0.0235, 0.0263 and 0.0282 respectively. The corresponding transverse ratios and aperture shares differed by less than 0.0004. The axial second moment remains sensitive to the box size.

The independent launch calculation reproduced the global and enclosed actions to within 3 × 10⁻¹³ relative. The global action drifted by less than 7 × 10⁻⁸ fractionally in the weak references. In the strong cases its maximum fractional deviation ranged from 0.80% to 3.56%. This is considerably less variable than the instantaneous Hamiltonian difference, but the measured deviations are finite.

The reflected width-7.5, amplitude-100 control retraced the trajectory to within 1.25 × 10⁻¹³ in position and 6.0 × 10⁻¹⁵ in normalized width and aperture share, allowing for opposite direction. The combined evidence supports finite-duration concentration and strong suppression of dispersion in the five-copy signal. It leaves binding, long-time stability, natural formation and positive particle energy unresolved.

## Replay

Run sh replay.sh for all recorded reductions and the figure. The selected small trajectories in small.json are extracted from round 88. In a separate copy with no packet files, sh acquire.sh regenerates the selection and GPU trajectories using SSH to cloudml GPU 0. The data layout extends round 87 with the enclosed counter weight inside one original width, the total projected action and its enclosed value inside twice the width.
