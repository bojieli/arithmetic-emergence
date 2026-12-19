# R577 — One acoustic branch in one sign vacuum can select a common gradient

**Measure the lowest squared frequency at two distinct nonzero momenta in the same direction about one single-residue-flipped vacuum.** Equality of the ratios ω²/|k|² forces the same principal speed for all 625 fields in that direction. Equivalently the |k|⁴ coefficient in this acoustic squared frequency must vanish. No assumed sign symmetry of transport, causal upper bound, or measurement in a second vacuum is needed. Equality with the uniform vacuum throughout a neighborhood of zero momentum implies this test.

Conversely even the complete spectrum measured at one nonzero momentum can be identical in the uniform and flipped vacua with unequal speeds. A constructed example below has speeds .990779 to 1.013435 and agrees across all 625 frequencies squared to 4.9×10⁻¹⁵ at the selected momentum. Equality at zero momentum alone is automatic.

## Assumptions and minimal acoustic test

Use the smooth continuum theory of the original real field X, uniform scalar time inertia set to one, and constant quadratic gradient coefficients. In one direction n write B=B(n) for the real symmetric stiffness matrix, assumed positive and homogeneous under left translations of the arithmetic cell. Put N=625 and M=L/8 for the primitive graph. Its kernel is spanned by 1. The orig interaction X M(X²)/2 has derivative SMS at a sign vacuum s with S=diag(s). Every such constant residue field is a vacuum. For t=|k|² the squared frequencies are eigenvalues of

    H_s(t)=SMS+tB.

At the uniform vacuum B1=b1 by transitivity. Thus the uniform acoustic squared frequency is bt until the first crossing. In the flipped vacuum s=1−2eᵢ let ℓ(t) be the smallest eigenvalue of H_s(t). For 0<t₁<t₂,

    ℓ(t₁)/t₁ ≥ ℓ(t₂)/t₂,

by minimizing B+SMS/t as a quadratic form on unit vectors. Equality implies a minimizer for t₁ lies in the kernel of SMS and also minimizes at t₂. That kernel is the line spanned by s. Hence Bs is proportional to s. Left translations give the same eigenvalue on every 1−2eⱼ. Those columns form the matrix 11ᵀ−2I with eigenvalues N−2 and −2, which is invertible. Therefore B=bI. The converse is immediate and the test works for any positive t₁<t₂ in the exact continuum pencil. For direct comparison to the *uniform* lowest eigenvalue use momenta small enough that it still equals bt, or track its known uniform branch.

The same conclusion follows if the translated orbit of any other tested s spans the cell. Orbit spanning cannot simply be omitted. All masks independent of w commute with the non-scalar [R570](../../round570/range/report.md) stiffness. Their full spectra coincide for every t. Uniform and flipped spectra at zero momentum coincide for every B. In three spatial dimensions one must test enough directions to determine a quadratic tensor, for example the axes and the three normalized pairwise sums. A common ellipsoid need not be isotropic.

### Local measurement and sensitivity

Write v=s/√N and α=vᵀBv. Nondegenerate perturbation of the isolated zero eigenvalue gives

    ℓ(t)=αt−βt²+O(t³),
    β=(SBv)ᵀ M⁺ (SBv) ≥ 0.

Here M⁺ denotes the inverse on the orthogonal complement of the constant. This follows by solving the eigenvector equation at first order on v⊥ and substituting at second order. Thus β=0 already forces Bs proportional to s. For an acoustic slope alone α=b is insufficient. With W the right W shift,

    B=I+.2(W+Wᵀ−W²−(Wᵀ)²)

is positive and has b=α=1, but β=.001485 and speeds .74350 to 1.20300. The one-sided causal bound used in R570 would exclude this example.

For quantitative estimates let D=B−bI and m₁,m₊ the smallest positive and largest eigenvalues of M. Translation invariance gives ‖Dv‖²=4 Tr(D²)/N². Its component along v is α−b and its orthogonal component has squared norm between m₁β and m₊β. Consequently

    N[(α−b)²+m₁β]/4 ≤ Tr(D²)/N ≤ N[(α−b)²+m₊β]/4.

Since Dv is orthogonal to 1, the projection onto v⊥ retains at least (1−2/N)² of its squared norm. The upper bound can therefore be replaced by N m₊β/[4(1−2/N)²] using curvature alone. The factor N matters experimentally. For the R570 splitter β=.0013923 even with a 26% speed reduction on 250 modes. At t=.01 the curvature correction to ω² is about −1.41×10⁻⁷.

## One nonzero momentum with the full spectrum

At a fixed t>0 put C=M+tB, m=Mᵢᵢ=.75, e=eᵢ, a=(M−mI)e. A single flip changes C by −2(eaᵀ+aeᵀ). For R=(zI−C)⁻¹ put r_uv=uᵀRv. The ratio of the flipped to uniform characteristic polynomials is

    (1+2r_ea)²−4r_ee r_aa.

Isospectrality makes this identically one. At each distinct eigenvalue λⱼ of C let Pⱼ denote the projector and pⱼ=rank(Pⱼ)/N=eᵀPⱼe>0 by homogeneity. The double pole vanishes only if Pⱼa is proportional to Pⱼe, by equality in Cauchy–Schwarz. The relation holds on translating e throughout the cell. Therefore M is scalar on each Pⱼ, with value μⱼ. The remaining simple-pole equations are necessary and sufficient,

    μⱼ−m = Σ_{l≠j} p_l (μⱼ−μ_l)²/(λⱼ−λ_l).                   (1)

There is no residual constant because the ratio approaches one at infinity. If the μ values are nondecreasing in the order of λ, the only solution is λⱼ−μⱼ constant. Indeed write the left side as Σ p_l(μⱼ−μ_l), subtract the right side, multiply by pⱼ(λⱼ−μⱼ) and sum. This gives

    Σ_{j<l} pⱼp_l [(μⱼ−μ_l)/(λⱼ−λ_l)]
                      [(λⱼ−μⱼ)−(λ_l−μ_l)]² = 0.

All weights are nonnegative, and pairs with distinct μ connect all levels. In particular a single complete comparison works if t times the spectral width of B is smaller than the minimum distinct-level gap of M, about .00180738 here. The double-pole argument already established joint diagonalization. Without that scale restriction, sorting of levels is a genuine issue.

### A stable isospectral counterexample

Order the 34 distinct levels of M increasingly except for swapping the first two *positive* ones (.129194 and .172746), carrying their multiplicities with them. Assign increasing λ to this list. Minimize over λ₀=0<λ₁<⋯

    Σⱼ pⱼ(μⱼ−m)λⱼ − Σ_{j<l} pⱼp_l (μⱼ−μ_l)² log(λ_l−λⱼ).

Every proper prefix sum of pⱼ(μⱼ−m) is strictly negative since the swap stays below the mean. Thus the linear part has positive coefficients in consecutive gaps and dominates logarithms at infinity. Collisions have infinite cost. The Hessian is positive definite with λ₀ fixed since every level differs and every pair has positive weight. The unique minimum exists and solves (1), including the redundant λ₀ equation by shift invariance.

Set C equal to the solution plus a common shift on the corresponding M eigenspaces. At t=1 take B=C−M. A large enough shift gives positive stiffness, preserving (1). This B is a function of M and preserves the primitive graph symmetries. One can realize it at finite unrestricted range by lifting a positive square root of B as a polynomial in the primitive extended Laplacian and squaring it in the norms of the fifth-step gradients. This statement concerns the limiting coefficient, not exact finite-spacing spectral agreement.

The numerical solution used a shift of one. The two swapped λ values before shifting are .154387929 and .156244411. Newton iteration left a maximal equation residual of 1.84×10⁻¹⁶. The largest difference between the two sorted squared-frequency spectra was .000929 at t=.5, 4.89×10⁻¹⁵ at t=1 and .002808 at t=1.5. Arbitrarily rescaling B moves the designed coincidence to any specified positive t. This example does not pass the two-momentum acoustic test.

## Trace measurements without resolving individual branches

The first spectral moment is insensitive to signs. The second detects only B entries on edges because its sign-dependent part is 2t Tr(SMS B). Even testing every sign vacuum misses the stable splitter I+.25(W²+(Wᵀ)²) in this second moment.

A single shifted higher moment derivative instead suffices on a family of sign masks. The primitive graph has diameter eight by breadth-first path counts. Thus K=(I−8M/7)⁸ is strictly positive entrywise, since I−8M/7 is a lazy walk with a stay step and all six edges. From the spectrum obtain

    T(s)=−(7/72) ∂ₜ Tr[(I−8H_s(t)/7)⁹] at t=0
        = Tr(S K S B).

For i≠j take the four masks flipping both, each alone, and neither. The corresponding combination Tᵢⱼ−Tᵢ−Tⱼ+T₀ equals 8 Kᵢⱼ Bᵢⱼ. Equality on that family eliminates every off-diagonal entry. Homogeneity reduces the comparisons to one fixed i and one representative of each inverse pair of nonidentity displacements, 312 such pairs here. Transitivity then fixes all diagonal entries equal. Numerically the recovery from the double flips reproduced the counterexample's off-diagonal first row within 7.55×10⁻¹². This broader test avoids following branches through crossings.

## Limits and replay

The conclusion requires the same B across constant vacua, and a continuum pencil affine in |k|². A field-dependent stiffness I+diag(X) M diag(X) as in [R484](../../round484/cone/report.md) instead gives H_s(t)=S[M+t(I+M)]S. Every spectrum agrees at every momentum, yet speeds range from 1 to 1.535175. Higher spatial derivatives and finite-spacing corrections can also change the measured curvature. They must be removed or bounded before applying this test. The calculation does not establish that the actual arithmetic dynamics independently enforces vacuum equivalence, that probes of the flipped vacuum are operationally available, or that all measuring devices see the same speed.

Run sh replay.sh here. [check.py](check.py) builds the full twisted graph, solves the pole equations, compares sorted spectra and trace moments, and tests the acoustic bounds and reconstruction. The output (`results.txt`) is in squared-frequency units. Tiny t values lose precision when subtracting the linear term, so the quoted curvature uses the pseudoinverse formula.
