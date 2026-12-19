# Do the event reversals depend on the starting phase?

In the round 43 event test the hidden oscillation begins near a positive peak. Changing the reference angle can change the order of events defined by a particular projection. Test the distinction between this convention and a change in the underlying phase.

## Method

The real wave, spatial interpolation and matched rest calibration are those of round 43 ratio. Use unit W spacing, step .1 and launch parameter .4. Vary the phase of the initial hidden harmonic in both initial frames by $2\pi j/40$ for $j=0,\ldots,8$. The last preparation is equivalent to the first under a cyclic permutation. It is a symmetry check, not an independent trial.

Use two detectors. The first always takes the real part of the first harmonic in the original basis. The second subtracts the known launch angle before taking that projection. Separately evaluate the complex first harmonic at every zero of the neutral oscillation using cubic interpolation of the complex values over four nearby times. Subtract rest phase at the correspondingly numbered rest event and reduce modulo one turn. This signed difference is unchanged by a common rotation of the detector axes. It uses no speed or assumed proper time.

## Results

With a fixed detector the numbers of reversed pairs resolved by disjoint open sign intervals were 2, 0, 0, 1, 2, 1, 1, 0 and 0. With the aligned detector every run reversed pairs (28,35) and (32,40). The relative slopes inferred from aligned zero times differed by −0.1932% to −0.1927%. At least 96.42% of the instantaneous hidden variation remained within five sites in every moving run.

At the 28th neutral crossing the moving internal phase lagged its rest value by 0.2055 to 0.2062 radians. The rotated equivalent endpoints agree to better than $10^{-7}$ radians throughout. The phase discrepancy is robust for this sweep even though the event count depends on how a tick is defined. These deterministic results are for one spatial spacing and a reduced time step. Joint refinement in the orderlimit study removes this particular reversal. Neither an asymptotic deviation from relativity nor a general synchronization principle follows.

Run python3 run.py with a C++17 compiler. The entry aligned stores the adjusted brackets. The entry phase_slip stores the angle at matched neutral events. The code shares the evolution scheme with the earlier test.
