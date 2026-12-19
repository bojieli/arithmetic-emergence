# When near-minimal strain energy forces similar branch speeds

In the fine-layer cell problem with the R718 histogram on every bond, let A_g be the effective stiffness tensor of label g and c² the harmonic mean stiffness. Define ε as the label-averaged trace divided by d c², minus one. The RMS error of the principal label speeds relative to c is at most √ε. For any direction and any graph mass branch with curvature speed s times c,

    |s − 1/s| ≤ √(d m ε)

where m is the dimension of its mass eigenspace, at most 14 here. In two dimensions ε below 1.41446×10⁻⁵ suffices to place every curvature speed within 1% of c. This is only a sufficient condition. These are the coefficients of squared wavenumber in squared frequency, without a claim about signal fronts or nonlinear clocks.

## Derivation

The complementary energy principle bounds A_g⁻¹ above by the energy of a constant divergence-free flux for every imposed direction. Equivalently, apply weighted Cauchy–Schwarz to the average of each component of the corrected gradient, then minimize over correctors. The resulting lower bound on A_g is diagonal with the spatial harmonic stiffness in each direction. Inverting and averaging over labels gives mean A_g⁻¹ ≤ I/c² by the fixed histogram. Thus the mean of (s−1/s)² over principal speeds in units of c is at most ε. This also bounds the mean squared error (s−1)².

For a unit direction v set z_g=vᵀA_g v/c². Its mean reciprocal is at most one by the same bound. Its mean is at most 1+dε since every perpendicular direction contributes at least one. For f(z)=z+1/z−2 this gives mean f(z_g) ≤ dε. A branch eigenvalue s² is a convex combination of the z_g with weights given by a normalized mode's squared components. Each weight is at most m/125 because translation symmetry makes the mass projector diagonal constant and its trace is m. Convexity and nonnegativity of f give the stated bound. The proof does not require the cell itself to be translation symmetric in its labels.

## Numerical checks

[Checks](check.py) recomputed all 144 R830 final tensors at side lengths 6, 8 and 10 and tested 16 directions for every mass block. No inequality failed. Median √ε for trace descent at size eight is .639, with actual median RMS error .201 and largest sampled branch error per sample having median .236. These small grids are far outside the useful certification regime. The obstruction in [R830](../../round830/planar/report.md) at a constrained minimum is compatible with this statement about approaching the absolute harmonic floor. Output (`latest.log`).
