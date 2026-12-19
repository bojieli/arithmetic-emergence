# Transverse structure changes what a local detector can infer

When the neutral field varies among the transverse sites of the repeated pulse, two cosine measurements can lose the ability to predict the patch-average interaction. Five of the six tested classes produced explicit pairs above the 10⁻⁶ ambiguity criterion while their measured cosine histories remained within .000070 of the specified noise scale. The result applies to two particular projections. The direct neutral signal and sine projections are examined separately in R240.

## What is new

The charged pulse and the readings A,D are those of R234. We retain the original axial cosine band and add six transverse patterns cos[2π(ax+by)/5] for 0≤b≤a≤2. Each pattern repeats every five cells. The target P is the time-weighted mean of the interaction over the 5×5 patch at W=0. A transverse modulation can change how the probe propagates even when its contribution to the linearized patch mean is zero.

We computed the Jacobian by resolving the transverse charged operators into their eigenvectors, then projected the target gradient onto poorly observed directions. The chosen perturbation is one member of an opposite pair. Its magnitude is restricted by the same .003 coefficient budget and detector tolerance as R232. The numerical singular-value threshold is a way to propose examples. It supplies no proof of exact nullity.

## Forward checks

We independently propagated all cells in a 5×5×520d domain with exact transverse periodicity, including nonlinear neutral evolution and infinitesimal charge response. The axial subset of the Jacobian agreed with R234 within 9.03×10⁻¹⁶ in absolute value. The largest detector difference between the tangent prediction and a separately evolved random pair was 1.76×10⁻¹⁴ in unscaled Euclidean norm.

With no initial increment, the P differences were .446, 3.254 and 4.012 in units of 10⁻⁶ at d=1,2,3. The first misses the prespecified threshold. Allowing an unknown initial increment gives 3.426, 5.028 and 6.155 in the same units. At d=3 the latter pair has a detector distance .00000243s, where s=√(8/5)×10⁻⁸ is the paired noise scale per coordinate. The point interaction at the origin differs by −.178×10⁻⁶. Its value and the patch mean can even change in opposite directions.

The old axial estimator and a newly fitted ridge estimator both gave loose diagnostic bounds above 10⁻⁶. The evidence here comes from the observed histories of the constructed pairs. The deliberately selected initial states provide no estimate of how often this happens. No mobile clock, extra receiver or alternative probe was tested in this run.

Run `sh replay.sh` to score the stored histories. Set `FINITE=1` with NumPy 2 installed to repeat the spectral design and forward experiment. The selected directions may vary with numerical linear algebra libraries. The original outputs remain in results.json.
