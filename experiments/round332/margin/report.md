# A small residual can mean two rules fit

Testing the desired rule alone accepted many alternatives for a rapidly oscillating pulse. We repeated the test against every candidate rule and allowed the test to abstain. This eliminated false acceptances in the recorded panel. It also showed that some preparations contain too little information for this particular detector.

## Decision

The input is a five-label grating, repeated in X and Y with a common profile in W. At the origin record the neutral sum and two nonzero Fourier pairs over all finite ticks through time 32. Test whether a unit square adds a fixed nonzero amount to the label. There is one target representative and 84 alternatives. For every candidate compute its maximum harmonic consistency error at times 4,8,…,32 using the R328 restricted polynomial shifts. Use the better of the two possible assignments of the charged harmonic pairs.

The comparison includes a post-normalization measurement allowance of 10⁻⁶ per sample. The score perturbation is bounded by this allowance times the maximum sum of the relevant two absolute row norms. We add 10⁻⁷ for numerical transfer. The independent spectral grid errors were below 1.39×10⁻¹⁰, but this check is not an interval proof for every possible signal. We accept the target only when its upper score endpoint is below every competing lower endpoint and below .9 times the original .00246484 threshold. We reject when a competitor meets the analogous conditions against the target. Otherwise we abstain.

## Accuracy and coverage

The width-12 Gaussian and modulations .8 and 1.7 classify all 85 representatives correctly on all four meshes d=1,2,4,8. For modulation 2.8, coverage is 85,68,82,82 out of 85, respectively. For 4.6 it is 85,83,66,55. There are no wrong decisions among the covered cases for these tests. The actual target lies among the abstentions for both higher frequencies at d=2,4,8. With the uncertainty interval removed, all 85 are decided correctly on all of these exact records. Counting only errors on decided examples would conceal the loss of useful measurements.

A nonfactorized launch with 5% of the field on an adjacent label at a different width produces 22,29,51,81 abstentions across those meshes. A mismatched predecessor gives 84 abstentions on every mesh. The target abstains in both controls. These checks deliberately violate assumptions of the detector.

## A common launch producing nearly identical readings

We used linear programming to find a profile shared by the target 01234 and alternative 01034,

    F(W)=Σ_l p_l cos(2πlW/120),   p_l≥0,   Σ_l p_l=1.

This ensures |F|≤1 and F(0)=1. It does not make F spatially nonnegative. We asked for agreement at the eight selected times in both direct harmonic readings and their neutral-filtered differences. We then generated the entire finite histories independently by recurrence and verified the discrepancies.

At d=4 a 33-mode profile gives maximum direct discrepancy 6.89×10⁻¹⁴ and filtered discrepancy 2.23×10⁻¹⁴. Intermediate times 2,6,…,30 have maximum difference 3.29×10⁻⁶ and the full-history maximum is 2.22×10⁻⁵. At d=8 another 33-mode example yields corresponding direct and filtered differences 5.17×10⁻¹⁴ and 8.25×10⁻¹⁴. The full-history difference is 1.255×10⁻⁶. Thus an adversary allowed 6.28×10⁻⁷ error per normalized reading could move either record to the same midpoint. The detector abstains on both. At d=2 the joint example uses 32 modes. At d=1 only a filtered witness was found at the declared accuracy.

The root mean square wavenumbers under the coefficients p are 4.84,9.67,20.63 for d=2,4,8. These examples use progressively finer spatial structure, so their differing discrepancies cannot establish a refinement trend at fixed physical bandwidth. R336 addresses this restriction. Frequencies and weights are in attack.json.

Run sh replay.sh for archived scoring. FULL=1 sh replay.sh with NumPy and SciPy recomputes the panel and searches for witnesses. Linear program degeneracy can change which profile the solver returns.
