# Does a common limiting speed determine how waves bend?

No. A restriction that appears decisive with three terms disappears with a modest change in allowed spatial interactions. Even the sign of the predicted angle remains free. This is a counterexample within an explicit family of local scalar Hamiltonians, with the same arithmetic and the same entire free spectrum at zero background for every member of the seven-node family.

## Independent propagation requirements

The [initial test](protocol.md) used the three-node primitive operator M of [R362](../../round362/trace/report.md) and the central operator T = 2 − U⁵ − U⁻⁵ on each axis. Denote the background by s, the acoustic speed by v and the multiplier of rest frequencies by N, both normalized to one at zero. Divide the squared axial frequency by v². The symbol is

    h = λ M + (T + r T²)/25,     λ(s) = λ₀ (N/v)².
    h(p) = p² + (6λ − 25/12 + 25r) p⁴ + O(p⁶).

All statements about speed here concern linear group velocities in each uniform background. There is no strict support bound in continuous time or proof in a varying field.

At r=0, canceling the quartic term at s=0 requires λ₀ = 25/72. Any larger λ gives group speed above the acoustic speed near p=0. If both signs of small s are allowed and λ is differentiable, the vacuum must therefore be a local maximum of λ. This forces

    α = (log N)′(0) = (log v)′(0) = β.

For nonzero α this predicts half the reference weak deflection under the [R362 static ray assumptions](../../round362/rod/report.md). A one-sided condition would not imply stationarity.

## An additional local square changes the conclusion

Choosing r = 1/12 − 6λ/25 removes the neutral quartic term at every s. For λ in [1/8,1/3] it is positive. The extra square is the squared second difference on the five-step links. It vanishes on a constant background and on rest modes. The speed condition holds throughout this interval. This construction only cancels the neutral quartic term. The other bands need a stronger check.

## Stronger follow-up using seven nodes

Use the [seven-node positive rows](../../round362/rod/report.md) for M. Their momentum dependence begins at order seven or higher around each rest point. Set r = 1/12, independent of background. The same quartic cancellation now applies to squared frequencies in all bands. The speed test passes on [1/16,1/4]. Extending to 1/3 fails at cos p = 93/100. This test followed the three-node result.

For both families the exact calculation writes h=P(x) with x=cos p. It certifies P/(1−x)>0 and

    4P/(1−x) − (1+x)P′² ≥ 0.

After dividing the second expression by (1−x)², rational Bernstein coefficients on subdivisions certify positivity at the two endpoints in λ. Before division the expression is concave in λ because P is affine, so endpoint bounds suffice. The [R363 matrix argument](../../round363/speed/methods.md) extends the scalar bound to every direction and counter character. A limiting acoustic packet attains the bound. This proves a bound relative to v(s), not a fixed coordinate speed across backgrounds.

## Explicit nonlinear counterexamples

Let tᵢ=tanh qᵢ and Cᵢ=tanh[4(d−1)tᵢ]/4. Use the nonnegative seven-node primitive energy density mᵢ, and gᵢ the sum over axes of squared fifth differences divided by 25 plus squared T outputs divided by 300. Take

    H = ½ Σᵢ [exp(2tᵢ)pᵢ² + mᵢ/8 + exp(2Cᵢ)gᵢ].

Then N=exp(t), v=exp(t+C), λ=exp(−2C)/8. Since |C|≤1/4, λ lies strictly between 1/16 and 1/4 for every finite real parameter d and every uniform background. Energy positivity, time reversal, label symmetry, the vacuum linear dynamics, common leading curvature, absence of quartic errors and the speed bound all survive. Yet α=1 and β=d. This is a constructed demonstration of nonuniqueness. Saturation of C was chosen to stay inside the certified interval. It supplies no selection principle.

Direct evaluation of the graph energy at two displacement amplitudes and opposite signs checked d = −1,0,1,2,3. The rest diagnostic is a Rayleigh quotient of a superposition in the zero-reduced-momentum subspace. All its frequencies scale alike. The neutral diagnostic uses a wavelength of 400 sites. At amplitude 0.0001 the log-response slopes differed from their limiting values by less than 8 × 10⁻⁷ using a centered background step of 0.0001. These are energy curvatures, not observed trajectories.

In a prescribed weak attractive exterior calibrated by slow fall, the leading inward angle is 2d GM/(bc²). These laws therefore permit outward, absent, half, full and excessive inward bending. None of these angles was used to set the polynomial inequalities. No cosmological or electromagnetic observation was simulated.

## Consequence

The proposed speed and dispersion requirements constrain the value of λ at each background. In the interior of an allowed interval they leave its local derivative free. A new requirement must relate separate backgrounds or probe nonlinear dynamics. One test is to derive binding energies and clock shifts from the same local law, then ask whether composite gravitational charge tracks total energy across preparations at fixed couplings.

Run bash remote.sh to replay on cloudml. cert.txt and seven.txt give exact certificate subdivision counts and depths. measure.txt records the probe type, amplitude, d, vacuum frequency estimate and derivative. speed.py is copied from R363 during replay.
