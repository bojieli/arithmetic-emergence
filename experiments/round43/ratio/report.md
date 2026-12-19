# Do two clocks on a moving pulse preserve the order of their ticks?

If motion merely replaces laboratory time t by a shared strictly increasing function τ(t), every pair of distinguishable events on a moving, co-located clock system must occur in the same order as in the resting system. This implication requires neither a speed measurement nor a Lorentz formula. It assumes matched initial phases and that each measured event retains its identity. It tests the clocks as prepared, including any internal disturbance caused by the launch.

## Protocol

The solver is the same real evolution as in the sameobject study, sampled every integration step instead of every unit. The first signal is the average real amplitude over the five counter positions at the tracked center. The second is the real part of the first Fourier coefficient over those positions. Both start positive. At each sign reversal, number the event, counting both directions. Compare with the same numbered event from an independent rest simulation at the same step size. Sign brackets use the actual endpoints and no temporal interpolation. Spatial interpolation to the moving center remains necessary. The three tracking choices are energy, neutral amplitude and internal variation.

For a second diagnostic interpolate the zeros with four-sample cubics and regress resting event times against moving event times for each clock. The relative discrepancy is the internal slope divided by the neutral slope minus one. It is dimensionless. Vary the time window, temporal interpolation, sampling stride and center. The first and last intervals are excluded from cubic timing, with no initial crossing in the first interval in these aligned launches. The raw bracket comparison uses all intervals.

## A finite-step failure

For launch parameter .4 at time step .1, the 28th neutral crossing occurs between 74.7 and 74.8 at rest. The 35th internal crossing occurs between 74.6 and 74.7. In motion the neutral crossing falls between 80.7 and 80.8 and the internal one between 80.8 and 80.9. The measured signs at the shared boundary exclude an exact tie. The 32nd and 40th events also reverse. At least 96.4% of the instantaneous internal variation remains within five sites. Each alternative center retains one of the two reversals. The pairs were selected by scanning all events. They are deterministic counterexamples for these diagnostics, without a statistical significance interpretation.

At step .2 and the same launch, there is no reversal resolved by disjoint brackets. The relative slope discrepancy over moving times 0–118 is −0.109% at step .2 and −0.193% at .1. At step .1, switching to linear interpolation or sampling half as frequently changes the discrepancy by less than 0.0001 percentage point. Window selection matters more. The discrepancy ranges from −0.095% to −0.239% across the additional windows. At launch .6 the internal pattern separates too far to justify one-clock claims.

This rules out a simple re-timing of both measured event streams in the stated preparation at the specified resolution, assuming no missed oscillations. The signals are extended field observables. They need not be ideal clocks. Sampling, interpolation, initial shape, microscopic dispersion and relative internal phase all matter. This observation is compatible with a universal continuum limit.

Run python3 run.py. The results include all crossing pairs, sign brackets for reversed pairs, the fitted windows and residuals of an independent piecewise-linear time map from the neutral crossings alone.
