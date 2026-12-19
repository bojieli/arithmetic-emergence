# A short-wave resonance in the proposed tensor extension

## Result

A pair of free scalar waves can supply a nonzero transverse, traceless stress at a pole of a tensor with the neutral four-tick dispersion. All twelve numerical examples found here have a specific limitation. The combined phase differs from the outgoing phase by one whole turn per sample. This is compatible with the discrete recurrence. It provides no evidence of radiation by a smooth source in the continuum. We have added a tensor and tested one externally driven mode. The signs and size of the feedback have not been determined.

## Procedure

Run sh replay.sh in this folder with R250/stress present and the same LAPACK environment. The search uses the neutral harmonic and the lowest band of each of two charged harmonics, four resolutions and two relative time signs. For the charged case the second input has opposite counter charge. For each cell try at most 250 random lines in the second momentum at fixed first momentum per line. Use a sign crossing followed by bisection. Record the first root passing the nonzero-residue and perturbation conditions. This procedure estimates neither prevalence nor a probability of radiation. No opposite-time-sign example was found. The absence of such a crossing in a finite search proves no exclusion.

With transfer covector K in the R250 convention, let D=diag(1,√g₁,√g₂,√g₃), with the positive g factors in the protocol. In orthonormal coordinates the source X=D⁻¹TD⁻¹ is conserved against DK. Project X onto the two spatial directions perpendicular to the spatial part of DK and subtract the trace in that plane. At a null transfer the resulting squared norm should agree with the indefinite contraction of X with its conjugate minus half the squared modulus of its spacetime trace. The equality depends on conservation. For complex waves the source is understood together with its conjugate at the opposite transfer.

The first search evaluated a scalar band symbol. The physical reconstruction includes all five products of spatial Fourier harmonics with net zero shift, weighting them by the actual eigenvectors of the two charges. Unwrapped plus and minus shifts cancel at the selected transfer. The transverse ratios were unchanged to roundoff. The smallest transverse squared norm divided by the full Euclidean squared norm was .00026097. The largest normalized divergence was 7.3 × 10⁻¹⁵ and the largest normalized residue discrepancy was 1.1 × 10⁻¹⁴. Changing the temporal density by one part in a thousand raised the divergence above .000108 in every case.

## Direct evolution and box size

For one unit of the surviving transverse source use its spatial eigenangle θ and its drive angle u. Start from rest and iterate

    xₙ₊₁ = 2 cos θ xₙ − xₙ₋₁ + exp(iun).

Subtract exp(−iθ)xₙ from xₙ₊₁ to isolate the rotating component. After N steps its magnitude divided by N equals |sin(Nδ/2)/(N sin(δ/2))| for δ=u−θ. At δ=−2π the limiting value is one. At 2,048 steps all twelve direct runs reached one within numerical tolerance. Adding .031 to the drive frequency reduced the largest normalized amplitude to .01016 or less.

Round both scalar momenta to the nearest allowed values on a cubic torus, recompute the drive and field frequencies and repeat with a unit projected source. At side 100 all gains were below .059. At side 25,600 the minimum was .946, and at side 102,400 it exceeded .9991. These are spectral mode checks. No real-space array of that size was allocated. The comparison isolates coherence, holding the projected amplitude fixed. The rounded finite-grid amplitudes of the microscopic stress are not tested by this last calculation.

## Interpretation

The volume effect concerns how closely a grid can sample a particular resonance during a fixed observation time. The waves were chosen anew at each resolution with microscopic wavenumbers, so this gives no continuum sequence of fixed physical wavelengths. A bounded physical frequency cannot accumulate a full additional turn as the time step tends to zero. A useful follow-up is to vary how the tensor samples the four phases of microscopic stress, require conservation at the chosen sampling rate and test whether any high-frequency excitation survives. A calculation of emitted energy would additionally require a coupling normalization, admissible initial constraints and a dynamical source. The mean-source problem remains.

## How much depends on sampling phase?

A retrospective control projects the source onto four possible within-cycle frequencies. For a mode with coarse eigenangle θ start the microscopic recurrence in its traveling eigenvector. Let aⱼ be its displacement at tick j multiplied by the corresponding free normalization Nⱼ/N₀. The four samples have unit modulus. The spatial stress symbol is the same in all four strobe conventions. For the second input use bⱼ. The proposed outgoing tensor has coarse angle t. Compute the four overlaps

    Wₖ = |Σⱼ aⱼ bⱼ exp[−ij(t−2πk)/4]| / 4.

Their squares sum to one. If both scalar waves had pure sinusoidal motion between samples, the roots in this panel would give W₁=1 and W₀=0 by the sum of fourth roots of unity. With the actual periodic scalar motion W₀ ranges from .001815 to .004929, while W₁ is always above .99997. A tensor coupled uniformly across the four phases with an interpolated positive-frequency sinusoid would see less than half a percent of the single-phase amplitude in this component. A four-step recurrence alone does not specify this interpolation. An independent microscopic tensor update must fix it before any radiation strength can be asserted. This comparison weights harmonic components of the source. It is not an evolution of that microscopic theory.
