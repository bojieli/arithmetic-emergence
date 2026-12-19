# Where does the emitted wave's energy come from?

A localized angular wave in this model generates an ordinary field. The ordinary field gains energy, yet the emitting packet often loses much less. The numerical account closes closely once the negative interaction energy and the uniform motion of the ordinary field are included.

**At resolution 8 the best tested total changes by only 0.0049% to 0.0069% of the peak nonuniform field energy in four primary encounters.** Its residual falls approximately fourfold each time the space and time steps are halved. A separate [interval counterexample](exact.md) proves that this particular expression still fails exact conservation on a five-cell subsystem.

![Energy partition of a stationary emitter and maximum residual across four launches](energy.png)

## A quantitative example

Use the one/four interaction, a stationary harmonic 2 packet and an ordinary field initially zero. Take the final nonuniform ordinary energy as one unit. At time 40 the changes at resolution 8 are

- The nonuniform ordinary field gains 1 unit.
- Uniform motion of that field gains 0.12433 units.
- The angular packet loses 0.19025 units.
- The time-centered interaction term falls by 0.93403 units.

The sum before rounding is positive by 0.0000482 units at that time. Most of the increase in ordinary energy is balanced by a decrease in interaction energy in this example. The uniform mode carries kinetic energy without any spatial gradient. It cannot be counted as outgoing radiation.

## Which energy is being measured?

Both laws have the same free propagation. They differ in whether the scalar interaction weights spatial differences over one and four steps or uses the full free spatial operator. The onsite coefficients repeat every four ticks. A spatial Fourier and cell decomposition measures the exact free Floquet energy of the instantaneous two-slice state, including both temporal signs and the uniform kinetic limit. This value is invariant for unforced linear motion. It need not be invariant while the fields interact.

The leading correction removes the known periodic amplitude from both slices. At a fixed four-tick boundary take their midpoint and evaluate the nonlinear potential at that same midpoint through each of the four background phases. Add the resulting average to the free energy. No coefficient is fitted. The [methods](methods.md) provide the formulas and an independent local transport balance.

For the four primary resolution-8 runs, the free sum alone changes by 61.24% to 93.49% of the nonuniform field signal. Adding the instantaneous potential reduces this to 0.31% to 0.50% of that signal. Measured against peak change of the angular energy, however, the instantaneous residual reaches 2.63%. It also fails to decrease consistently on the last refinement. The fully averaged approximation to the free and interaction terms leaves residuals as large as 3.74% of the nonuniform signal and 9.02% of the angular change.

The centered correction to exact free energy is the only candidate to pass both 1% tests and the convergence requirement in every primary resolution-8 run. Its worst residual is below 0.026% of peak angular change. From resolution 4 to 8 its transfer-normalized convergence exponent ranges from 2.0002 to 2.0005. These are measured rates over fixed duration. The analytic [four-tick counterexample](exact.md) rejects an exact invariant even at these small relative errors.

## Outward transport and exterior generation

We separately count local work on the nonuniform ordinary field, explicit periodic modulation, and net transport across a circle of radius 24. This second calculation uses an exact discrete balance at every tick with a local quadratic. It addresses a different question from the spectral test. It can identify crossing energy even in the absence of an exact conserved global total.

At resolution 8 the stationary source sends enough energy across the boundary to account for 92.3% to 92.6% of the exterior quadratic. Direct exterior work accounts for the remaining 7.4% to 7.7%. Both laws pass the 80% transport criterion. For a moving source at wave number 0.55, transport accounts for only 58.2% to 59.0%, and exterior work accounts for about 41% to 42%. The source itself can move beyond the circle. Counting all exterior energy as radiation would therefore overstate the flux. These finite-time measurements do not establish how much energy escapes at infinite time.

## Why box size matters

The [predeclared calculation](protocol.md) removes the uniform component before measuring exterior transport. At resolution 4, enlarging the periodic box from 160 to 208 changes the projected flux by 5.02% to 7.99%. Uniform energy falls by the area ratio $(160/208)^2$, while nonuniform energy rises by 3.03% to 5.12%. The total ordinary energy differs by less than $7.1\times10^{-12}$ relative.

This prompted a separate [projection check](projection.py) on the same stored local sums. Keeping the uniform component in the local field changes the flux by less than $6.3\times10^{-7}$ relative between those same two boxes. The sensitivity is therefore largely attributable to the volume-dependent projection in these tests. Without projection, the resolution-8 stationary-source flux accounts for 98.4% to 98.7% of the full local exterior energy. For the moving source the range is 60.2% to 61.0%. The two ways of separating modes answer distinct local questions and neither should be added to the all-domain spectral energy.

## Further checks

At resolution 16, all four finer runs give centered residuals of 0.00121% to 0.00171% of peak nonuniform energy, and below 0.00636% of peak angular change. The convergence exponents from resolution 8 to 16 range from 2.00006 to 2.00012. This pattern is consistent with an order-two approximation on these finite, smooth preparations. The transfer-normalized residual also stays below 0.11% in the stronger-coupling trials and the paired trials at resolutions 2, 4 and 8.

Halving the source amplitude in the two stationary cases at resolution 4 gives 0.06248 to 0.06249 of the original nonuniform energy. Halving the coupling gives 0.24992 to 0.24997. Across these controls, the peak nonuniform signal, free-energy change and centered residual all match the predicted quartic dependence on amplitude and quadratic dependence on coupling within 0.05% relative. The averaged total without the exact linear energy still includes a free propagation error.

All 60 scheduled runs completed. Zero-coupling free drift stays below $6.9\times10^{-15}$ of launch energy. All nonzero angular actions and independent spectral launch energies agree with their references to $4.9\times10^{-13}$ relative or better. The largest scaled field is below 0.323. The maximum local balance residual across all ticks is below $2.22\times10^{-14}$ of launch energy and $6.3\times10^{-11}$ of peak nonuniform transfer. The uniform kinetic energy agrees with the separate spectral calculation within $2.3\times10^{-16}$ of launch energy.

A separate CPU prediction for the first eight ticks of two traveling-source encounters was recorded before GPU acquisition. At the three comparison times, the largest absolute discrepancy is below $7\times10^{-16}$ of launch energy. Relative errors on the nonzero compared terms are below $3.8\times10^{-15}$. This checks agreement of numerical implementations. It supplies no experimental validation in nature.

See [replay](replay.md), results (`results.json`), independent comparison (`independent-errors.json`) and projection control (`projection.json`).
