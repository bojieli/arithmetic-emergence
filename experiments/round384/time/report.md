# Does restoring the quartic term repair moving clocks?

At fixed launch gradients 0.115 and 0.150 for species 1 and 2 respectively, the quartic term improves localization and transport in the fully projected law. A common proper-time description still misses the measured phase evolution. These results concern a strong-field branch at coupling 1.2, N=540, dt=0.25 through t=420. All comparisons use the same initial gradients across laws. Achieved velocities differ.

## Which histories support a timing measurement?

Full projection alone loses the first resting clock (final core energy fraction 0.704) and the second moving clock (0.657, relative width 1.629). In the second mover the adaptive centroid jumps 1.309 distance units in a unit interval, exceeding the limiting speed. Smoothing hides this failure. Neither pair gives a defensible time residual.

Restoring the quartic term raises moving endpoint core fractions from 0.901 and 0.657 to 0.948 and 0.916. Late charge speeds rise from 0.275 and 0.090 to 0.309 and 0.326. Late energy speeds are 0.306 and 0.321. Moving charge drift stays within 4.1e-5 and 1.3e-5, and loss-adjusted energy discrepancies are about 1e-4. Rest and moving histories pass localization and width checks. Maximum one-sample centroid steps are 0.351 and 0.383. Both pairs leave the weak regime (Q reaches or crosses −1).

## Timing and interpretation

Estimate displacement increments from the adaptive center smoothed over 31 samples. With c=1 and unit sampling, accumulate τ(t) = Σ √(1−Δx²). Compare unwrapped moving phase to the interpolated rest phase at τ. Divide the fitted slope of this difference by the fitted rest phase slope over the same coordinate interval.

* Species 1 gives +0.004003 over [210,420], changing from +0.000831 over [210,315] to +0.007438 over [315,420].
* Species 2 gives +0.005929, changing from −0.000554 to +0.013937.

All nine combinations of readout and smoothing per species exceed 0.001 over the full late interval. Shifting the rest reference by −10 to +10 in steps of five changes the primary residual ranges to [0.00127,0.00698] and [0.00291,0.00968]. These are sensitivity checks on two trajectories, with no independent replication.

The discrepancy survives the readout checks, yet its magnitude depends on the internal evolution. At t=420 relative moving widths are 0.780 and 1.101 versus 0.726 and 0.801 at the corresponding rest times. An intrinsic change in clock rate cannot be isolated from launch deformation here. Next compare multiple ordinary collision launches at matched final speed and rest excitation, and require convergence over successive internal cycles and finer timesteps before inferring a velocity law.

Run bash check.sh to rescore the archived trajectories remotely on cloudml. The acquisition script is fetch.sh. Numerical details appear in out.txt.
