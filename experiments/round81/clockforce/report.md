# Does a moving clock respond to the inverse-distance field?

**Yes, weakly. The clock bends away from the source for either sign of the applied field.** Multiplying the field by ten makes the bend almost one hundred times larger. A signed shift visible at a single site almost disappears when a detector averages over a few adjacent sites. The proposed universal, linear coupling to this field fails its test.

![The imposed gradient reverses and the two deflections overlap. A weak-probe model reproduces the sign and scale of the deflection.](clockforce.png)

## A matched encounter

A tuned alternating lattice supports both a slowly varying response to an external source and a moving oscillatory packet. We launched that packet past a source at transverse distance 12, longitudinal position 24. Each preparation has a separate run without a drive. The source stays on, with a uniform compensating density to prevent a net drive of the spatially constant mode. This setup tests how an existing field affects the packet. It leaves the origin of a gravitational source unresolved.

We changed the source from positive to negative, then reflected its position across the flight path. A force proportional to the signed field gradient would reverse in both tests. The measured transverse response reversed only under reflection. We also switched clock harmonic, varied launch amplitude by a factor of 100 and reversed the alternating background. The [primary design](protocol.md) specified the criterion before acquisition. It required a common sign and agreement within 20% in the normalized signed responses. All 37 nonlinear trials and all 45 exploratory controls are included.

The field was measurable. Along the no-drive trajectory the source-only cycle-averaged transverse gradient agreed with the nominal inverse-square component to 3.55% relative RMS or better. For the first harmonic at unit strength its integral was 0.01477. Applying the same two-window estimator to a test trajectory accelerated by this measured gradient along the reference path gives a velocity contrast of 0.01372. These are unit-coupling comparisons in simulation units.

## How far the clock moved

We measured the packet's position using both its internal oscillation's phase action and its energy above the local mean across the five internal states. Deflection is the late transverse speed minus the early speed, relative to the matched vacuum. A positive transverse sign points toward the source.

* For the first harmonic the sign-independent action deflection was $-5.33554\times10^{-9}$ at strength 1 and $-5.33521\times10^{-7}$ at strength 10, a factor of 99.994. The corresponding energy deflection at strength 10 was $-5.16528\times10^{-7}$. The two indicators agreed within 3.3% across the primary groups.
* At strength 10 the first packet ended $1.852\times10^{-5}$ units farther out and $3.460\times10^{-6}$ units behind its vacuum trajectory. Its fitted forward speed fell by $7.005\times10^{-8}$ from 0.791326. The second harmonic's transverse contrast was $-5.08905\times10^{-7}$ and its forward speed fell by $6.892\times10^{-8}$ from 0.759241.
* Across the eight primary groups, the largest magnitude of the transverse component that reversed with the source sign was $6.99\times10^{-15}$ or less. The analogous forward-speed change was below $3.90\times10^{-15}$. The ratio of signed transverse response to the matched unit-coupling estimate stayed below $1.78\times10^{-13}$. These values describe numerical residuals. Reflection residuals reached $3.04\times10^{-14}$ and no precision sweep was performed, so the ratios should not be read as rigorous physical bounds.

The lateral displacements are much smaller than a lattice step. They are changes of a weighted center across many sites. No-drive transverse centers stayed within $4.64\times10^{-13}$ of zero. Relative variation of the full packet's action and energy diagnostics stayed below $7.76\times10^{-8}$ and $7.61\times10^{-4}$ respectively. The phase action in the separate linearized calculation varied by less than $2.89\times10^{-15}$.

## Why a single detector can suggest a signed clock shift

At strength 10 the first harmonic accumulated an even phase difference of $4.451\times10^{-6}$ radians at the vacuum reference position and $7.233\times10^{-6}$ radians following its own longitudinal center. The fitted changes in angular rate were $7.62\times10^{-8}$ and $1.33\times10^{-7}$ respectively. The difference includes the local wave phase sampled by a slightly delayed trajectory. The minimum sampled clock amplitude remained above 78.7% of its initial value and the largest phase increment was 0.571 radian.

At the vacuum reference the terminal phase component odd in source strength was $+5.659\times10^{-7}$ radians. Reversing the alternating background changed that to $-5.659\times10^{-7}$. A local detector is sensitive to which sublattice it samples.

A separate test removed the known carrier wave phase and measured the signal around the nearest site to the nominal moving center. The largest signed difference over time was $5.49\times10^{-6}$ radians with one longitudinal site, $9.97\times10^{-10}$ with three and $1.06\times10^{-12}$ or less with seven. The terminal even phase changed by under 0.01% between one and seven sites. With every time step sampled in the weak-probe calculation, the signed phase peaked near $1.20\times10^{-5}$ radians locally and below $5.45\times10^{-16}$ radians when projected across the packet. Those measurements are consistent with alternating spatial structure. They give no evidence for a common clock rate proportional to the signed potential.

## Checks on the even effect

The first variation of the same update around the driven field removes packet feedback. Its even deflection agreed with the standard-amplitude nonlinear calculation within 1.1 parts per million for both harmonics and strengths. Reversing the direction of flight and the source's longitudinal coordinate gave the same all-tick transverse deflection of $-5.34285\times10^{-7}$ and reversed the longitudinal velocity change. The eight possible sampling phases gave deflections between $-5.347$ and $-5.335$ in units of $10^{-7}$.

At first-harmonic strength 10 the outward changes were 6.405, 5.335, 2.371 and 0.718 in units of $10^{-7}$ for offsets 8, 12, 18 and 24. Increasing the box length from 100 to 120 and scaling the ramp to 1,200 ticks gave 5.413. Ramps of 32 and 2,000 ticks in the original box gave 4.342 and 4.533, respectively. Holding for four extra ticks gave 5.339 and reversed the signed local phase. The sign is robust here. The magnitude depends on preparation and the range tested does not establish convergence to an infinite-volume or adiabatic limit.

## A mechanism with no fitted coupling

A weak ordinary bias mixes a packet band with its checkerboard partner. In a locally uniform approximation reversing the bias reverses the off-diagonal mixing. Changing the sign convention of the partner restores the original transfer matrix. An isolated frequency therefore has no first-order shift under these assumptions. The calculated leading frequency increase is $\beta\Phi^2$ with $\beta\simeq3.923\times10^{-5}$ and $3.763\times10^{-5}$ for the first and second bands. A positive correction and positive dispersion curvature push a packet away from high squared potential.

The [dispersion calculation](methods.md) uses a softened periodic field, the vacuum packet width and its estimated spreading. The on-path field approximation has at most 4.13% relative RMS error. The calculation gives outward velocity changes 5.098, 4.347, 2.044 and 0.701 in the same units at the four offsets. It gets the direction and approximate scale, underestimating these trials by 2.4–20.5%. This explanation was developed after seeing the first results. It is an approximate consistency check.

An externally driven field with an inverse-distance profile can coexist with propagating clocks and still fail the signed force and redshift tests. These results concern a tuned lattice, particular wave packets, a finite box and a finite encounter. They do not exclude other source terms, other backgrounds or other models of gravity.

[Offline verification and regeneration](replay.md) · Primary data analysis (`results.json`) · Weak-probe controls (`tangent.json`) · Temporal controls (`ticks.json`) · Independent checks (`audit.json`) · Approximate model (`polar.json`)
