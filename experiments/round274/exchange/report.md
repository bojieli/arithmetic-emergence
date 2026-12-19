# Why swapping the two waves matters

The neutral probe and the neutral background are two inputs of one field. Its mixed derivative is symmetric under exchange. Minimal propagation in the full inferred metric instead predicts a drive proportional to p·(p+q) when the probe has momentum p. If the roles reverse, the difference is p²−q². A curvature term proportional to ξq² changes that difference to (1−ξ)(p²−q²). Within this scalar ansatz, symmetry therefore chooses ξ=1.

The resonance admits a stronger statement. For a single real scalar with a local two-derivative cubic action, write the linear perturbations of the time and space coefficients as a and b. The characteristic speed fixes b−a=−2g where g is one or zero for these two normalized interactions. The upper vertex is

    g(p²+q²+p·q) + a(|p||q|−p·q)/2.

The last term vanishes for co-propagating waves independently of the coordinate choice for the field. The result presupposes the action and symmetries in derivation.md. It leaves the off-resonant variable dependence explicit.

At refinement 512 all 20 full neutral input orderings missed the minimal prediction. Their exact exchange differences were below 3.56×10⁻¹⁵ in normalized units. The charged controls gave p²−q² in the full law within .000019. Here momentum is reassigned to a different species, so the two preparations are inequivalent. Under the blend all swap differences stayed below .00000273. Across the two interactions, all 72 canonical launch vertices agreed within .000059. Alternative variable choices a=±2 matched at resonance and missed every off-resonant vertex when the microscopic output was kept fixed. These launch comparisons do not establish invariance of the off-resonant signal.

The independent real-site test used unequal amplitudes tied to input role and then halved both. The 304 nonlinear launch responses agreed with the finite-grid coefficients within .00000482 on the specified scale. The near-zero permutation residual in the coefficient formula follows by construction. The real-site calculation checks the identification of that formula with the microscopic update.

Run `sh replay.sh` to regenerate coefficients and scores and `sh direct_replay.sh` for the C++17 nonlinear check. R272 separately tests temporal accumulation of the resonant response.
