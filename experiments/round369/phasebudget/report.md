# Following a slower packet can leave its phase rate almost unchanged

The [motion study](../motion/report.md) found similar phase rates at a fixed launch gradient despite very different speeds of the interacting and free packets. **Two changes partly cancel.** In the interacting packet the phase at a fixed position advances less rapidly relative to its matched rest reference. Following the slower center also subtracts less phase per unit time.

## What we measured

The point clock is a complex combination of the first internal harmonic and its momentum. At every integrator tick we recorded the field around the current action centroid. We computed the phase change from both local evolution and movement of the point being measured. The split averages over the two positions and times on each step. It gives an exact finite-step identity for the measured signal, subject to the chosen interpolation and phase convention. A separate CPU calculation uses local field values to reconstruct the force responsible for the fixed-position change. [The derivation](methods.md) specifies both operations.

The reference for each comparison is a stationary packet with the same preparation. All contributions below are percentage points of that stationary phase rate. They concern the interval from the midpoint to the end of the record.

![Local evolution partly compensates translation](phasebudget.png)

## Why the two rates nearly agree

For R=20 and launch gradient 0.15 the interacting case gained 4.747 points from local evolution and lost 10.770 from translation. The measured point rate fell 6.023%. The dispersed free control gained 8.231 points locally and lost 14.883 from translation, giving a 6.653% decrease.

Thus the local contribution fell by 3.484 points with interactions, while the translation contribution rose by 4.114 points. The net change was only 0.630 points. These comparisons use separately matched rest rates. They do not assert that the absolute frequencies of the two fields are equal.

At R=16 and the same gradient the interacting packet gained 4.443 points locally and lost 10.352 from translation. The resulting decrease was 5.909%. The use of a moving center matters even in this smaller volume.

## Which force terms contribute?

In the R=20 interacting example the linear spatial force contributed +4.538 points, the momentum term +1.132, the common nonlinear factor C contributed −0.756, the change of spatial weights V contributed −1.338, and the derivative of V contributed +1.172. Even the terms labeled linear and momentum are evaluated on a trajectory altered by the nonlinear dynamics.

Recomputing the local force after deleting only the scalar component changed the relative rate contribution by +16.97 points. Deleting only the second internal harmonic changed it by −5.38 points. Deleting both changed it by +7.06 points, different from the sum of the two individual effects. These substitutions leave the measured path and field history fixed. They reveal sensitivity in the force calculation, not the outcome of a packet launched without those components.

## Checks and limitations

The panel included 24 trajectories, with stationary references, changed matter amplitudes, initial scalar omission, changed momentum quadrature and a free control. No sample displaced the center by more than 0.106 sites per step or advanced the point phase by more than 0.104 radians per step. The smallest point magnitude relative to launch was 0.189 in a free run. The largest matched relative rate discrepancy left after independent force reconstruction was $2.81\times10^{-8}$ in units of the rest rate, below the $10^{-4}$ criterion. The independently reconstructed complex point signal differed from the CUDA readout by at most $3.05\times10^{-13}$ relative to its peak.

Halving the step changed the R=20, k=0.15 shift from −6.0226% to −6.0188%. Double precision gave −6.0226% again. A separate numerical derivative of the Hamiltonian on fixed random local fields agreed with the reconstructed canonical force derivative within $2.47\times10^{-11}$ absolute. The numerical agreement checks the calculation. It does not show the field is in steady motion or that the separate force contributions are unique.

The division between local change and translation depends on the measured center and interpolation. The kinetic and force contributions use the realized field at every step. These results account for a rate once the history is known. They do not recover that history from a small set of starting observables.

[Protocol](protocol.md) and [archived data](replay.md)
