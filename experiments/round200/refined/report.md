# Refinement reverses a local timing slope

**The inner timing slope reverses sign while the center still shows a positive fitted delay.** At fixed physical side 104 and transverse distance 8, X tilt changes from −.053508 to −.000427 to +.005499 microradians as spacing falls from one to one half to one third. The Y value on the finest grid is +.005498. A small positive center delay by itself cannot characterize the spatial response.

## What is measured

The charged source evolves for 40 time units. Two independent trials then add opposite neutral sheets at W=−20. Their difference isolates the signed response on detector disks near W=20. We fit the difference from a vacuum waveform to a gain and a small time shift δ by least squares. The observables are the transverse timing slope θ=c_stub ∂δ/∂b and the excess longitudinal slowness ∂δ/∂W. Each derivative uses measurements two units to either side. A distorted pulse can have such a shift even with an unchanged front speed. The controlled sign pairing also requires two histories.

The code evolves the full nonlinear law in the exact invariant counter subspace containing the mean and the two conjugate source harmonics. The equation and normalization appear in protocol.md. Relative to the independent five-counter calculation at spacing one and side 120, maximum detector discrepancy normalized by sender amplitude was 1.21×10⁻¹⁴. Fitted quantities at the three off-axis radii agreed within 3.00×10⁻⁸ relative. Uniform-bias delay agreed with the independent one-dimensional solver within 5.37×10⁻⁹ relative. The emitter alone reached .466 of sender amplitude, so the sign control matters.

## Two controlled changes

At fixed side 120, spacing one to one half reduces center delay from 4.95397 to .81370 in units of 10⁻⁶. X tilts at radii 8, 16 and 24 fall in magnitude from .05298, .09789 and .11001 to .000482, .012276 and .021731 microradians. All reductions exceed the required 40%. The center longitudinal slowness changes from +.05389 to −.002925 in units of 10⁻⁶. Simple interpolation from coarse to the R196 continuum using the squared spacing misses the center by 33.4% of its own prediction and the inner tilt by 92.0%. R202 tests a more specific prediction.

At fixed side 104, the three center delays are 4.97555, .81935 and .32719 in units of 10⁻⁶. At one third spacing the outer X tilts at radii 16 and 24 remain negative at −.001725 and −.009543 microradians. Changing side from 120 to 104 at half spacing moves the center by .694%, but reduces the magnitude at b=24 by 15.4%. A volume comparison at one third spacing is therefore important before estimating any limit.

## Robustness of the reversal

At the finest spacing and b=8 narrowing the fit from ±5 to ±4 changes the X tilt from +.005499 to +.003643 microradians. Using raw clock samples gives +.005431. At half spacing on the same volume these estimates are −.000427, −.002593 and −.000430. The sign survives the tested choices, but the tiny magnitude at half spacing is fragile. At b=24 on the finest grid the gain-plus-shift fit leaves 25.7% of the waveform difference in residual norm. A unique delay for every possible detector is unwarranted.

Run `sh replay.sh` here. Set `FULL_CONTROLS=1` to recompute the uniform one-dimensional records as well. The two largest grids were 1200³ and 1560³ spatial sites, each carrying the five counter values through the exact harmonic reduction.
