# Can one field account for clock slowing and bending?

**The added interaction made both clocks lag and both packets bend toward a positive source in all twelve lower-band trials. A simple field-gradient law missed four bends.** A more precise connection survives at the level of the waves. The spatial density that creates the ordinary field also predicts the phase of a packet relative to an unforced copy, and its change in translation momentum. Neither observable is identical to what a detector along a path measures.

## What was tested

A five-state internal coordinate allows two distinct complex waves in a real field. Both waves occupied the same three-dimensional region, traveled at matched velocities and encountered a sustained external source. We compared positive, negative and zero source strengths with the new interaction on and off. Across three box sizes and four launch speeds, this gives twelve pairs or 24 component measurements. Six additional pairs test reflection, half strength and weaker waves. The two components of a pair share a simulation and are statistically dependent. These are deterministic tests.

The added interaction is $-\gamma\sum S\psi L\psi$, with $\gamma=+0.001$. Here $\psi$ is the part of the field that varies over the five internal states, $S$ is a spatially filtered version of their mean, and $L$ is a positive lattice Laplacian. We included every term of the force, including the source from the waves themselves. The primary forecasts use the ordinary field $\phi$ measured independently without the waves. They predict a phase rate shift $-\gamma\Omega\phi$ and a transverse acceleration $+\gamma\partial_X\phi$, averaged over the unforced packet. We fixed the coupling before these measurements. The source in these forecasts is **linear** in the signed field. The half difference between positive and negative drives removes the source-even effects found in the original dynamics.

## What two detectors actually saw

For a stationary pair in the largest box, the broad detector measured lags of 1,068 and 1,203 microradians. The corresponding changes in transverse velocity were $9.88\times10^{-5}$ and $10.20\times10^{-5}$ toward the positive source. Across all 24 components the signed lags ranged from 587 to 1,209 microradians. The inferred longitudinal speed changed by at most $9.81\times10^{-6}$. Every broad phase and bend had the predicted sign.

![Phase and bend prediction errors across the 24 primary measurements](clocks.png)

The [primary test](protocol.md) required every broad phase and bend within 20% of the measurement. The single-frequency prediction had median and worst phase errors of 8.13% and 12.99%. Three phases were within 5%. The action-weighted gradient had median and worst bend errors of 14.67% and 22.45%. Four bends failed, all at the smallest size. The corresponding worst errors after subtracting the zero-coupling responses were 12.99% and 22.50%. **The primary joint prediction failed.**

The distinction between detectors matters even at a fixed path. A narrow detector through the packet center found 22.5–38.6% more lag than the broad one. Applying the same packet-average forecast to this detector missed every phase by more than 20%. The relative phase $2\theta_1-\theta_2$ of the broad pair had the expected sign in all twelve cases, with median and worst errors of 12.56% and 15.29%. This combination cancels a shared rotation in the internal coordinate.

Two alternatives were specified before data collection. Using the vacuum phase rate along the moving detector path with the proposed proper-time factor $1/(1-v^2)$ gave a worst broad-phase error of 8.41%. Weighting the field gradient by the derivative of the circular position estimator gave a worst bend error of 8.54% and a worst final displacement error of 2.33%. The largest bend error under this weighting fell from 8.54% to 3.77% to 2.22% with larger packets and boxes. Packet size, source width and encounter time changed together. This is a scale comparison at fixed lattice spacing.

### Can the two clocks share a coefficient?

At each speed and size, consider the two coefficients implied by the observed lags. The smallest possible worst relative error of a common coefficient was at most 2.34% for the phases. The corresponding figure for the bends was 2.10%. Both meet the 5% pairwise test. Their absolute normalizations can still disagree. Across **all** phases and bends taken together, any single common coefficient must incur at least 10.68% worst error under the primary forecasts. Combining the two alternatives above lowers this diagnostic to 3.71%. These last two comparisons allow the best coefficient after observing the responses. They test compatibility only.

### Controls

* The zero-coupling signed response was at most 0.0283% of the active broad-phase signal and 0.154% of the bend. Its source-even phases, peak signed phases and vacuum speeds reproduced the earlier R104 measurements exactly at saved precision.
* Reflecting the source preserved the phase and reversed the bend with relative discrepancies below $3\times10^{-10}$. Halving both signed strengths halved the responses within 0.0043% in phase and 0.0020% in bend. Dividing each wave amplitude by five changed the responses by at most 0.0224% and 0.122%, respectively. All twelve control components met the primary 20% criterion.
* The largest no-drive speed error was 0.000217 and the largest within-pair speed difference 0.000200. Across primary runs the largest action change was $1.27\times10^{-6}$ of initial action. The broad and thin complex amplitudes remained above 71.5% and 39.8% of launch values. Unforced transverse center excursions stayed below $4.24\times10^{-13}$.
* On a separate mixed five-field state in a 20³ box, the GPU force agreed with an independent CPU stencil to $3.76\times10^{-12}$ of the peak interaction force. The force contraction agreed with a numerical derivative of the added potential to $1.01\times10^{-9}$ relative error.

## Which part of the prediction failed?

The full wave equation makes a much stronger prediction than the single-frequency estimate. We independently propagated its first variation in source strength and packet amplitude. Without using the measured response as input, it predicted the direct broad phase and bend to within 0.038% and 0.157% across the primary measurements. For the signed effects after subtracting the zero-coupling control, the errors fell to 0.00985% and 0.00472%. This calculation shares the governing law and launch assumptions with the main simulation. It checks consistency and locates the discrepancy within linear propagation at finite packet width.

A detector selects a combination of wave amplitudes. Changing its aperture selects a different combination even on the same path. A wave packet also spreads, so a single frequency and curvature need not describe its entire trajectory. We separated those effects by measuring two other quantities.

* Compare the whole driven wave with an unforced copy, using their present and previous time slices. This matched phase requires a spatially distributed reference.
* Measure translation momentum with a centered five-site difference, the shortest pure X translation preserving the residue-dependent Y links. It need not behave like the slope of a circular position estimate.

In the linear response, the matched phase obeys an exact identity. Write $H_i=\mathrm{Re}(\bar z_i(Lz)_i)$ for the angular packet's spatial density, $A$ for its two-slice action, and $S$ for the filtered perturbing field. Then

$$
 \delta\theta=-\frac{\gamma}{A}\int\sum_i S_i H_i\,dt,
 \qquad
 \delta p_X\simeq\gamma\int\sum_i(\partial_X S)_i H_i\,dt.
$$

Here integrals denote tick sums. The exact momentum identity uses a commutator of translation and multiplication by $S$. Replacing it by a centered gradient changes the terminal impulse by at most 0.032% of the smooth approximation in these trials. The two exact identities agreed with independent wave derivatives to $2.60\times10^{-15}$ and $1.91\times10^{-15}$ relative trace error. Such close agreement is a check on the algebra and implementation. The [derivation](methods.md) also shows why a detector at a point requires a different weighting.

In the same linear simulations, the broad lags were 2.04–7.52% larger than the matched lags. The centroid bends exceeded the estimates from the measured impulse and a single curvature by 10.35–19.17%. This is large enough to matter when evaluating a proposed universal response.

## Does the source predict a response in the nonlinear field?

The interaction itself gives an ordinary source proportional to $Db$, where $b$ is half the sum of the two $H$ densities and $D$ is the spatial filter. For the [supplemental experiment](source_check.md) we measured $b$ on an unforced nonlinear packet, evolved the imposed field without the packet and used these two independent histories to predict the two-component response. Because the filter is self-adjoint, applying the filtered field to $b$ is equivalent to applying the ordinary field to the actual source $Db$.

We measured the response in separate full nonlinear triplets with and without the coupling. The signed coupling contrasts passed the 1% threshold in all twelve primary pairs and six controls. Across primary pairs the worst errors for the **summed** responses were 0.00147% for action-weighted phase and 0.0268% for impulse. The worst normalized trace errors were also below 0.00147% and 0.0268%, respectively. Removing the spatial filter increased the worst terminal phase error to 0.1755%. Treating each harmonic separately, the independent tangent calculation predicted terminal matched phase and impulse to within 0.00982% and 0.00501% across all 24 components. The new acquisition reproduced the original signed bends to within $2\times10^{-18}$ absolute error.

## What changes when energy is measured over the whole spectrum?

![Spatial source per unit linear energy and terminal response errors](energy.png)

The [energy calculation](energy.md) resolves both initial slices into spatial modes and both directions of temporal rotation. We use the positive quadratic energy $E$ that generates the linear four-step rotations on the chosen frequency branch. This construction gives a conserved quantity for a linear packet. It requires more information than a single observed clock frequency.

* The finite-time weighted source predicted from this decomposition agreed with the independent three-dimensional tangent histories to $7.83\times10^{-12}$ relative error. The net action agreed to $1.37\times10^{-12}$. Truncating the Fourier sums at nine rather than twelve offsets changed the checked quantities by less than $1.03\times10^{-12}$. The aggregate weighted source on the unforced nonlinear packets differed from the linear value by at most $8.40\times10^{-7}$ relative.
* For the measured primary packets, one carrier frequency times action predicted the weighted source with worst error 6.41%. Using $E$ reduced it to 0.147%. The independently calculated uniform-field phase derivative also agreed with the source formula to $1.78\times10^{-15}$ relative error on all single-mode tests.
* Replacing the single frequency by $E/A$ in the action-weighted field predictions reduced the worst matched phase error from 6.96% to 0.694% and the impulse error from 8.22% to 2.03%. Both meet the [supplemental 5% target](spread.md). The broad detector still missed by up to 7.42%. The first small-scale case informed this correction, so it remains exploratory.
* The homogeneous single-mode factor $-\chi/(\gamma\Omega)$ was 1.00073–1.00133 on the primary carrier set. The two extra longitudinal wave numbers 0.25 and 0.55 radians per site reached only 1.01446, well short of a 5% discrepancy. A further check of the **full** spatial spectrum finds 1.06980 on the first harmonic's opposite checkerboard partner. Thus the exact equality between source and energy fails, even before nonlinear effects. The enclosure (`bounds.json`) and [derivation](energy.md) specify the assumptions.

## What follows

The new potential supplies a reciprocal mechanism. A spatial density generates the ordinary source, and the same density predicts how the ordinary field affects a distributed clock and transfers momentum. That conclusion is conditional on a deliberately added interaction and an alternating background. It does not derive the coupling from arithmetic.

The drives were maintained externally, the probes spread, the boxes were periodic, and the lattice spacing and tick were fixed. These simulations do not establish a stationary source in free evolution, a unique nonlinear energy, a universal proper time or a dynamical spacetime metric. The mismatch between a centroid and translation momentum also leaves open whether a packet near the other edge bends toward or away from the same source.

[Detailed methods](methods.md) · [Offline replay and acquisition](replay.md) · Primary results (`results.json`) · Derivative checks (`variation.json`) · Nonlinear overlaps (`overlap.json`) · Energy comparison (`spread.json`)
