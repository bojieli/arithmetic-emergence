# R469 | Locality and finite precision

Same homogeneous quartic, group and labeled detector assumptions as R464. Compare two extra priors. Edge support allows a monomial only on one edge (a single vertex included). Radius-one support means some closed radius-one ball contains every variable in a monomial. Coefficient basis has one unit per unordered monomial per orbit without factorials. No independent sign assumption. First compute exact rational ranks of compatible Hessian and increasing instant probe sets. Look for rank gains from time series. Check positive witnesses for any ambiguities.

Finite precision. Infer within both families at known orig Hessian. Restrict unknowns to the nullspace of Hessian rows, use largest needed k allowed by exact instantaneous result. Compare seeded independent Gaussian RMS 1e−7 and 1e−5 acceleration noise at each preparation, amplitude limits 1/16 and 1/4. Report worst direction noise amplification and held-out signal excess above orig. Do not claim positivity of unconstrained test vectors. Repeat over ≥100 noise draws. Also derive sensitivity to finite timing precision for an edge deformation with finite forcing only. Test constant drive and decrease step. 

## Dynamic test after rank counts

For any homogeneous quartic with known M, the set of first-order responses reachable at one time by arbitrary small single-site drives spans a Krylov subspace. Test whether the force on that span fixes the law using exact rank. Transitivity allows the same single detector to observe all components relative to a fixed drive via different trials. A rank defect may leave laws identifiable from higher orders, so seek a proof if necessary.

## Simplified dynamic forcing

After full rank for arbitrary waveforms, restrict further to a constant point drive with tunable amplitude. Test exact rank of quadratic and cubic responses along its linear trajectory from rest by convolution of time Taylor coefficients modulo prime 10007. Require quadratic target rank 15 before using the cubic rows. Report sufficient Taylor order, no claims about necessity.

## Practical rank

Quantify finite time information using ideal staged separation, assuming exact quadratic subtraction and access to the linear differential residual and coefficients in drive amplitude. Compare singular values for unknown pure cubic directions over 32 times in [0,T], T=1,4,8,16. Report best and worst distinguishability under RMS 1e−7 noise per scalar coefficient and norm .01 deviations. This is an optimistic information test without a noisy differentiation model.
