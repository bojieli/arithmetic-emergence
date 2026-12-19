# Independent audit of the physical spacing comparison

## Implementation

I compared the two live generated kernels to the R386 sources, and the R386 sources to R372 canonical and R373 species. The copied profiles and symmetric source files match R386 byte for byte. The only changes before refinement split the link energy equally, use its centroid, and change the profile filename. The four h=1 reference runs at step .25 exactly reproduce all 421 × 82 numerical entries. See audit1.diff, audit2.diff, audit.py and audit.txt. The tests run on cloudml, with data read from cloudml2 by audit.sh.

The nine refinement edits are consistent for the selected boundary mode 1. With h=540/N the physical separations of the two sets of links scale with h. G and its energy gain the factor 1/h², while M and its weights stay fixed. The launch phase is k h Δw. Center, distance and width use physical units. The point detector divides the interpolation distance by h. The local cube encloses the 40-unit aperture. The damping layer covers radii 229 to 254. For the first eight trajectories, the aperture edge remains at least 38 physical units inside the start of the layer. This geometric margin does not exclude waves reaching the layer or changing the global centroid. All grids have N/2 divisible by five, preserving the initial carrier register and the integer twist. The maximum five-counter array index at N700 is 1,714,999,999, within signed 32-bit range.

Raw extensive sums require h³. The printed E0 includes this factor. The center, phase and relative energy diagnostics used by physical.py cancel it. At step .25, the resting physical energy changes by less than 0.002% between N540 and N700. Moving initial energies change by 0.0155% and 0.0459%. The packet is prepared at fixed radial profile and phase gradient. Equal speeds or identical discrete energies are not implicit in that prescription.

## Interpretation

The coarse time step runs give a real sensitivity of the measured trajectories to spacing. With decreasing spacing the first relative rate residual drops from .002788 to .002310. The second drops from .005085 to .002795. Both remain above .001. The second late energy speed changes from .30803 to .34731 while the charge speed changes from .33985 to .35880. Thus the difference between species on the refined grid compares different physical speeds. The speed differences between observers remain consequential. The second moving run loses .225% of initial energy to the absorber at N540 and .246% at N700. Loss is distinct from the reported energy balance discrepancy.

As a separate check, vacuum.py predicts the free group velocity at the same central phase gradient along the commuting axis. For the squared frequency L=m²+M(kh)+G(kh)/h², the linear step gives Ω=2 asin(dt √L/2)/dt. I checked the analytic derivative dΩ/dk against centered differences. On refinement from 540 to 700 the first free speed increases by .000634 and the second by .002933 at dt=.25. The actual energy speeds increase by .004989 and .039278. The change in vacuum dispersion at a single wave number is too small to account for the measured shifts by itself. Finite bandwidth, nonlinear reorganization, and the observer's weighting remain possible contributors. A plane wave is not a bound clock control.

## Limitations and safeguards

* The h=1 replay gate uses allclose, although the present data also passed exact numerical comparison. The summary status checks localization and readability only. The v31 filename denotes a launch label inherited from R386.
* The unused mode 2 taper still compares the physical radius with N/2 in site units. Correct that comparison before using mode 2. The audited mode 1 is unaffected.
* The initial neutral tail is clamped beyond the cutoff. Integrated energy includes those frozen sites. Assess sensitivity to box length and the absorber separately from spatial refinement.
* The seven-step internal operator changes its physical range as h changes. This is a family of discretizations. It supplies no evidence that a fixed microscopic spacing evolves to a different one.
* Match speeds from a local center, read phase at that center and compare both steps and all three spacings before claiming rate convergence. A smaller error in this fixed-gradient trial alone does not establish universality.
