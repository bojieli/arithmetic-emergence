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
