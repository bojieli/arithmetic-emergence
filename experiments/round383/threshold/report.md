# A real contraction and an unreliable action measurement

The R382 rest comparison covers both species at 120% launch amplitude through tick 420. N=540 and R=20 throughout. The new projections use the same initial data in a different Hamiltonian. Readings are sampled at integer times. Values below are from dt=.125, with R379 and R381 dt=.25 controls for λ=0 and 1. All calculations were run on cloudml2.

## What changes

The minimum RMS width relative to launch, computed with the fixed-mass carrier norm, was .661 and .687 for the original rule. Projection at λ=1 reduced these to .538 and .515. The respective maxima of energy inside radius 20 rose from .866 and .880 of launch energy to .901 and .908. The maxima occurred earlier, at ticks 118 and 133 instead of 179 and 192. The independent measures support stronger transient contraction.

The final energy inside radius 40 fell from .948 and .933 to .699 and .823. Total energy balance including measured loss stayed within .000061 under full projection. Boundary removal accounted for only .0021 of launch energy. Energy moved out of the core. These integrated energies use the code’s density convention, which includes a signed local primitive term. For λ=.5 final core energy was .908 and .914. Minimum relative widths were .535 and .549, so the results do not suggest a simple monotone contraction law.

With full projection the global carrier charge varied from its starting value by at most .000069 and .00000020. The charge remaining inside radius 40 was .763 and .888 of the initial global charge. The recorded angular charge is signed. The original rule exchanges charge between carriers, and changes in one mode need not measure total charge nonconservation.

## Which threshold matters?

The first samples with any counter value q≤−1 occurred at ticks 62 and 90 under full projection, also at the coarser step. They occurred at 75 and 144 for half projection, and at 144 and never for the original rule. This count concerns individual counter sites. The carrier's adaptive normalization uses S, their mean at a spatial point. The full-projection center reached S≤−1 only for species 1, at tick 213 versus 214 at the coarser step. Its minimum was −1.102. The second center reached only −.715. These are measurements at the fixed center and cannot bound the full spatial extremum.

The global adaptive carrier norm A peaked at 190 and 100 times its initial value for λ=1. At dt=.25 it peaked at 221 and 446. The corresponding fixed-mass quantity F peaked at only 1.058 and 1.081 at dt=.125. Late core adaptive norms above one cannot be read as fractions retained. Peak times and sizes are sensitive to sampling a small denominator.

## A bound on the unobserved spatial minimum

Let u=max(10⁻⁶,|1+S|). The local contributions to F are nonnegative displacement and velocity terms. A multiplies the former by u and the latter by 1/u. Hence A/F is a weighted average of these factors over the lattice. A large ratio forces either a large u or a small one.

The positive fifth-step energy gives .02 Σ |Δ₅ S|² ≤ E for the total energy E, by averaging over counters. The primitive quadratic form is positive by the [seven-node square decomposition](../../round362/rod/report.md). Each residue class of the three spatial coordinates modulo five is a periodic 108³ lattice. For the unit nearest-neighbor Laplacian on that lattice, the diagonal D of its inverse on mean-zero fields is the average of reciprocal nonzero eigenvalues, .2506404425. By Fourier expansion and Cauchy–Schwarz, any site differs from its class mean by at most √(D E/.02). Each class contains a frozen exterior site with |S|<1 from the initial tail at radius ≥254. Applying the bound twice gives

    u ≤ 2 + 2 √(D E/.02).

The upper limit for species 2 is below 37. At tick 247, A/F=94.97, so some site satisfies |1+S|≤.01054 while the center gives .874. At dt=.25 a ratio of 424.3 similarly implies |1+S|≤.00236 while the center gives .821. This indirect bound assumes the sampled energy is accurate and uses a large separation from the upper limit. It does not prove a crossing of S=−1, nor identify the location. A future run should record the minimum over space of |1+S| itself.

## Reproduction

Use bash check.sh to analyze the archived data. Use bash archive.sh beforehand only to add later completed rest trials. The snapshot lists initial, peak and endpoint readings. A time of −1 indicates no event in the sampled trajectory. The fixed-mass width uses the second moment about the origin for rest packets. The code also checks the adaptive centroid stays within one site and records core energy centered there for comparison. No moving packet is included.
