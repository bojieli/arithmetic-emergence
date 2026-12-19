# Direct check of the nonperiodic impulse identity

The R986 transverse moment accounts for the signed error remaining after subtracting the outgoing scalar energy. Across W, M and P and four pulse widths the worst residual falls from **482.38 ppm of launch energy to 8.17 ppm** on the finest spatial grid at dt=.02. A second calculation using transverse stress closes within 9.34 ppm. Halving dt reduces both discrepancies by about fourfold. These are impulse identities evaluated on undriven objects. They do not identify recoil of a surviving core or its clock rate.

## Test

Use [R986](../../round986/audit/report.md) conventions, ρ=1. Let I be the external impulse, E the total initial energy, L the pulse-weighted cumulative scalar energy loss, S the integral of the sum of transverse stresses against p and J the integral of B against p″/2. The continuum prediction is I+S=I+J=E. The decomposition into channel mean and deviations is especially informative for J because the ideal outgoing scalar gives exactly L.

| Clock | Width | I+L−E | J from deviations | J from mean minus L |
|---|---:|---:|---:|---:|
|W|150|+3.55|−3.56|+.01|
|W|600|−47.61|+47.76|−.16|
|M|150|−489.73|+493.59|−3.87|
|M|600|+97.19|−98.01|+.81|
|P|150|−468.77|+472.54|−3.78|
|P|600|+30.59|−30.89|+.29|

Table entries are ppm after a two-step temporal extrapolation at h=.5. These are diagnostic estimates. In particular the small W result at 150 is below the finite-step closure error. The direction and scale of the large M and P corrections are reproduced by the nonuniform internal channels. The partition depends on the chosen identity. Direct stress instead contains a cancellation of terms as large as 23359 ppm. No inference about which internal channel is responsible follows from a stress partition alone.

## Numerical details

Integrate isolated radial fields through 1600 with uniform weights on the original 125 graph labels using 65 symmetry representatives. Use [R983](../../round983/energy/report.md) launch data, quintic edges of widths 150, 300, 450, 600 starting at 225, and spatial quadrature .2 for the launch energy. The time derivative is the centered leapfrog derivative. Sample every .4 and use Simpson integration in time. For polar cosine μ, [stress](evaluate.py) integrates the exact angular polynomial p(t−rμ) times |Xₜ|²−μ²|Xᵣ|²−2V. The [moment](moment.py) uses four Gauss nodes on the clipped interval for p″(t−rμ) r²(1−μ²)|Xₜ+μXᵣ|²/2. The two calculations share the undriven equations and discretization.

After cutoff T approximate the exterior by the outward channel mean −q(v)/r with v=t−r from a same-grid shell at 300. Put w=u−v, μ=1−w/r on u=t−z. At fixed u,v the radial measure is r dr/2. Integrate from T−v to infinity using [stress tail](tail.py) and [moment tail](checkB.py). The latter uses D X = (q−w q′−w q/r)/r² for the mean up to overall sign. The extrapolation omits massive and interacting exterior components. Comparing T=1200 and 1600 on the fine grid changes closure by at most .39 ppm. Moving the shell from 300 to 200 changes it by less than .008 ppm. These are sensitivity tests, not rigorous tail bounds.

At h=.5 the maximum stress and moment errors are 37.36 and 32.65 ppm at dt=.04, then 9.34 and 8.15 at .02. At dt=.02 refining h from .5 to .2 changes the closure errors by less than .009 ppm. Two-step extrapolation (4 fine-time values minus coarse-time values)/3 closes both below .017 ppm. A third time step (`convergence.log`) of .01 at h=.5 reduces maximum stress and moment closure errors to 2.337 and 2.033 ppm respectively. The ratios between successive time steps span 3.996–4.022. Successive extrapolations of the closure errors differ by at most .0033 ppm. This verifies second-order time convergence on these records, subject to the common tail and sampling approximations.

Run sh round988/stress/replay.sh for the summary (`summary.log`) and per-grid checks (`check.log`). The full option regenerates the four scored grids, using the stored R983 shell for .5/.04. An exploratory .25 grid is excluded because sampling the initial .02 profile by nearest index alternates half-sample rounding there. The first .5/.04 moment files have a third unused diagnostic column. Scoring uses the first two columns only.
