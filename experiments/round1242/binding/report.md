# A concentrated 3D field can carry both arithmetic clock signals well past free dispersion

Through 768 units, two nonlinear launches pass the 50% energy and raw clock readability tests. Matched free controls retain under 1%. Over four times as long both nonlinear cores still hold over half their energy, but the first raw phase becomes unreliable. An additional local field-velocity measurement keeps both signals readable. None of these results alone establishes an accurate relativistic clock.

Watch the Gaussian comparison (`compare.gif`). The gauges measure inner nonneutral energy relative to the initial whole-domain nonneutral energy of each run.

## Model and preparation

Evolve X_tt=.95 ΔX−X M(X²)/2 with the [25-label graph](../../round1218/central/report.md). Each component is real. Write X=1+u/r. Advance u on a radial grid using the centered second difference and a fourth-order symmetric composition of leapfrog steps. Fix u(0)=0 and the outermost value at its initial value beyond cT+86. The core lies within r=24. The continuum setup assumes spherical symmetry, the common spatial coefficient and smooth fields. Dynamic bond variables in the earlier discrete experiments are absent.

The [prospective test](protocol.md) uses the two-frequency envelope (`../../round1240/ground/profile.txt`) and scans rotating Gaussian launches. For the comparison select W=16 and peak .08 in each of the two modes, with an initial static mean depression solving the leading Poisson equation. This is an exploratory choice from the scan. Use the same displacement and velocity for each corresponding free run with the force linearized at one. Compare both launches with the same tests.

Define energy per 4π by averaging kinetic, radial gradient and X² M(X²)/8 over labels and integrating with measure r²dr. Use edge weights rᵢrᵢ₊₁ for the squared physical gradient. They give the transformed radial Laplacian by differentiation. At the radius boundary count half the nodal terms. Nonneutral energy removes the kinetic and gradient energy of the instantaneous label mean. It retains the full potential. Samples are spaced by .5. The Coulomb tail beyond the finite box is excluded. Total and nonneutral energy are different diagnostics.

## Retention through 768

Minimum fractions on h=.5, time step .125. The first two columns divide the nonneutral energy in radius 24 by its launch and simultaneous whole-domain totals respectively. The last divides all energy inside by total energy at launch.

| Initial data and evolution | Launch | Current | All |
|---|---:|---:|---:|
| Envelope, free | .00556 | .00556 | .00531 |
| Envelope, nonlinear | .55264 | .54116 | .52963 |
| Gaussian, free | .00625 | .00625 | .00598 |
| Gaussian, nonlinear | .77769 | .77747 | .75247 |

At h=1, halving the time step from .25 to .125 changes either nonlinear current minimum by less than .00004. Halving the spatial step at fixed .125 changes it by under .0024. Full energy drift at h=.5 stays below 2.4×10⁻⁷ through 768. Compare all runs (`summary.csv`) and the Gaussian scan (`scan.csv`). The [free bound](../../round1233/ball/report.md) holds for the continuum linearization. Nonlinear data can transfer energy between modes and change the effective mass.

## What happens by time 3072?

At the first radial node read q=⟨φ*X⟩ or ⟨ψ*X⟩. The recorded imaginary-axis coefficient has the opposite sign to Im q. Readability requires magnitude above 5% of its starting value and positive unwrapped negative-phase increments below π. The exploratory [longer test](branch.md) also forms (q+i q̇/m)/2 to suppress the opposite sense of rotation using only local field velocity and the vacuum frequency. This is a linear filter, not an exact decomposition of the interacting field.

On h=.5 the Gaussian and envelope current minima were .77308 and .53245. Their raw ordinary projections first failed at 1694.5 and 2708 respectively. The [cadence audit](../../round1243/audit/report.md) detects earlier failures at 1629.75 and 2660.125 when sampling every .125 on the same fine grid. Failure times are sensitive to sampling. Both filtered phases continued advancing through 3072 at the central sample, with minimum relative magnitude over .38. For the Gaussian, mean rates were .38526 and .33514. The standard deviations of 32-unit average rates were .00096 and .00090. The observed variability makes a matched stationary calibration important. A test of response to a change of vacuum is [reported separately](../../round1244/cycle/report.md).

All readouts (`branches.csv`) include an additional sample at radius 12. The reverse diagnostic is unstable when its starting coefficient vanishes to roundoff and has no amplitude interpretation there. Only the raw and forward readouts define tests. Long-time survival, nonspherical stability and universal proper time remain open.

[Replay](replay.sh) repeats all runs and checks summaries. The archival inputs.sha256 records the original scan before conjugating the projection in analysis. current.sha256 checks the corrected scoring convention used here.
