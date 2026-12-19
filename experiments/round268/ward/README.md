# R268. Which conserved stress has the Klein–Gordon limit?

**A purely spatial improvement recovers the minimally coupled Klein–Gordon stress on free solutions at finite smooth momentum transfer.** It preserves the R250 positive energy density, energy flux and all four divergence equations exactly. The improvement itself transforms under cubic rotations and reflections. The entire finite-spacing construction still has a small axis-order dependence. The result assumes the R250 projection onto isolated charged bands and its prescription for adding different bands without interference.

## Proposed change

Use the R250 convention of a product of two Fourier factors. Denote spatial lattice phases by P,Q, temporal phases by p₀,q₀ and lattice steps by h=.2ε, H=4h. Set ξ=P+Q, Kᵢ=2sin(ξᵢ/2)/h and K₀=2sin((p₀+q₀)/2)/H. Write c for the speed in the smooth dispersion, approximately 1.099509. Add the symmetric tensor

    I⁰⁰=I⁰ⁱ=Iⁱ⁰=0,
    Iⁱʲ = (c⁴/4) [δᵢⱼ Σₐ Kₐ² − Kᵢ Kⱼ]  for spatial i,j,a.

This formula multiplies the same normalized field bilinear as the R250 kernel. Its divergence Σ Kμ Iμν vanishes algebraically, even away from the free equation. It vanishes at zero spatial transfer. With the staggered convention of R250, the off-diagonal term is the product of forward differences along i,j applied to the field bilinear. The diagonal term is the sum of positive nearest-neighbor Laplacians along the other two axes centered at x+eᵢ. Indeed −KᵢKⱼ exp[i(ξᵢ+ξⱼ)/2]=(exp(iξᵢ)−1)(exp(iξⱼ)−1)/h². In continuum notation this is (c⁴/4)(∂ᵢ∂ⱼ−δᵢⱼ∇²) applied to the bilinear. The lattice correction has finite range in the normalized, projected variables. These variables themselves involve nonlocal operators on the original fields.

At quadratic order in spatial transfer, a cubic-symmetric spatial tensor depending on transfer alone can have the terms Aδᵢⱼ|K|²+B KᵢKⱼ+CδᵢⱼKᵢ². Independent sign flips and permutations give this list. Transversality forces B=−A and C=0. The matching below fixes A. Higher-order improvements remain unconstrained by this limit. If a symmetric tensor difference transforms covariantly and has zero 00 component in every Lorentz frame, it vanishes by polarization on the open timelike cone. Thus full covariance with a specified 00 is a substantial additional condition. Conservation alone cannot select the correction.

A useful optional multiplier for the **entire** spatial correction is

    g(ξ) = ∏ₐ [(1+2cos ξₐ+2cos 2ξₐ)/5]⁴.

It is a finite convolution, cubic symmetric, and 1+O(h²) at smooth transfer. If any ξₐ tends to a nonzero fifth harmonic modulo 2π with O(h) residual, it is O(h⁴). The bare correction can grow as h⁻² there, despite its correct smooth limit. Multiplying by g reduces that contribution to O(h²). This controls the added term only. It does not turn a microscopic point sample of all harmonics into a continuum observable.

## Smooth band and conventions

Take opposite carriers V and −V with each component of V a multiple of 2π/5. Use unwrapped phases P=V+h p, Q=−V+h q, with p,q fixed physical wave vectors. Their sum s=p+q need not approach zero. A total phase of 2π times an integer must be handled with the corresponding half-site signs when folding staggered components. For temporal modes take p₀/H→ω, q₀/H→ν, **signed** frequencies in exp[i(ωt+p·x)], including both signs in every comparison. We use the R250 field y after its scalar Floquet normalization.

Let κ=.20890894205034952 and f₀=f(0) from the R250 shape function. Write D(V) for Σₐ(2−2cos Vₐ) in the neutral sector, and σ_b(0,0)+2−2cos V_w in a charged sector. The latter uses the periodic isolated transverse eigenvalue for a fixed band of conjugate charges. Then

    c²=2f₀(1+κ)/.8²,       m²=2f₀ κ D(V)/.8²,
    w(P)=2(1−z(P))/H² → m²+c²|p|².

The diagonal fifth jumps supply the kinetic term because 25h²=ε². The weak unit links supply the mass. No identification of that mass with a localized particle is required. For central carriers or stationary weak symbols the errors are O(h²). Ordinary unit links with sin Vₐ≠0 supply an O(h) term in w(P) at a folded carrier. That caveat matters for numerical rates.

The derivation concerns matched, smooth transfer within a scalar band. Physical harmonics of the projected wave must be paired with their opposite folded harmonics for a smooth observable. On a local patch in an isolated band, a smooth polarization basis permits taking the same scalar limit multiplied by the corresponding limiting polarization overlap. This argument requires no globally chosen eigenvector phase. It does not address cross-band transfer, degeneracies, interactions, variable backgrounds or exact finite-spacing boost symmetry.

## Derivation from the R250 kernel

Write W=ω+ν and let Δ denote a difference between P and −Q. For the R250 path-divided differences, Jᵢ(w)→c²(pᵢ−qᵢ). All path orders have this limit because the leading quadratic dispersion is a sum of squares of individual coordinates. The vector in the rank-one term therefore approaches

    j=(ν−ω, c²(p−q)).

In the R250 correction, write the feature list as (z, R Lₗ), where R=√[f(1+z)] and Lₗ are the unit and fifth differences or positive band mass feature. The first feature z differs from 1 by O(h²). Each weak feature has a common O(h) value at the matched carriers with differences O(h²). Hence these features drop out of the normalized differences and divided differences. Each of the two oriented fifth links in direction a gives

    Δ(R Lₐ±)/H → ±i c sₐ/√2,
    Jᵢ(R Lₐ±)/H → ±i c δᵢₐ/√2.

Together, the two signs give the correction −c²/4 times the matrix with 00 component |s|², 0i component −W sᵢ and ij component W²δᵢⱼ. Therefore the unmodified R250 limit is

    T⁰⁰ = [(ω−ν)²−c²|s|²]/4,
    T⁰ⁱ = c²(ω qᵢ + ν pᵢ)/2,
    Tⁱʲ = [c⁴(pᵢ−qᵢ)(pⱼ−qⱼ)−c² W² δᵢⱼ]/4.

Use metric diag(1,−1,−1,−1) in spatial coordinates x/c, dividing the tensor by c for each spatial index. The contravariant Fourier vectors in these coordinates are a=(ω,−c p), b=(ν,−c q). The minimally coupled real Klein–Gordon tensor, symmetrized as a bilinear coefficient of two plane waves, is

    M^{μν}=−(a^μ b^ν+b^μ a^ν)/2 + η^{μν}(a·b+m²)/2.

In the original coordinates, defining F_p=m²+c²|p|²−ω² and F_q likewise, subtraction gives

    T⁰⁰−M⁰⁰ = −(F_p+F_q)/4,           T⁰ⁱ−M⁰ⁱ=0,
    Tⁱʲ−Mⁱʲ = c⁴(sᵢsⱼ−δᵢⱼ|s|²)/4 + c²δᵢⱼ(F_p+F_q)/4.

The proposed I cancels precisely the first spatial term. On shell both F vanish. Off shell a generic residual remains even in 00, so no improvement with zero 00 can give unconditional equality. This is also why testing only the integrated energy or the diagonal group velocity cannot settle the finite-transfer stress.

## Validation and limits

The initial test froze the correction, the convergence forecast and the threshold before running. The code imports the existing R250 stress kernel read-only and uses its path order, normalization convention and LAPACK band solver. No coefficient was fitted. At each n the 168 primary pairs cover the neutral mode and all 20 charged band and sign labels, two carrier choices and four temporal sign pairs. Opposite charge labels are symmetry-related, so they are not independent statistical replicates. Physical spatial vectors are (.51,.13,−.32) and (.18,−.37,.62), with velocity (.32,−.21,.17) in units of c for the boost. Boosted lattice points use the transformed continuum spatial momenta and lattice dispersion with the corresponding signs. Errors are maximum absolute component discrepancies in normalized spatial units for unit modal amplitudes.

At n=128 the worst KG errors were .17118 for the original construction, .34227 with the opposite sign, and .000506 after correction. The boost mismatch fell from .98596 to .000181, or .000147 with the optional multiplier. Analytic KG boost consistency was within 10⁻¹⁵. The uncorrected off-shell discrepancy after adding I remained .90430, and subtracting the predicted equation-of-motion remainder reduced it to .000306. For static transfer with only one nonzero spatial component, corrected KG error was .0000315 or less at n=128. Random stencil tests gave maximum divergence error below 2×10⁻¹³, staggered difference error below 3×10⁻¹⁴ and exact zero change of 00 and 0i.

**The initial uniform O(h²) rate forecast failed.** At n=512 the central carrier errors fell by a factor of four on doubling n. The unshifted folded families with ordinary unit-link slope fell by a factor near two. To see why, write Pₐ=Vₐ+h pₐ+h²dₐ. In λ the momentum-linear cubic contribution is 50h³[(1+κ)dₐ+κ sin Vₐ]pₐ on each ordinary weak axis. Recenter that axis by dₐ=−κ sin Vₐ/(1+κ), using the opposite adjustment for the matched carrier. Charged X,Y directions already have stationary band mass at the folded centers, so adjust only W there. This changes the preparation at O(h²) in lattice phase. The subsequent test kept the same targets and no fitted parameter. Both recentered neutral and charged families had error ratios within .001 of four for the final doubling. See folded.json.

A finite-spacing obstruction remains. For a neutral example in folded.py, swapping X and Y gives R250 flux entries .413539 and .406091 after undoing the permutation. Its two chosen paths XYZ and ZYX do not average over all permutations. An improvement preserving 0i cannot fix this defect. Cubic covariance here is a property of I itself. The smooth limit of the complete tensor recovers KG on free solutions. This does not supply a microscopic selection rule for I or any evolution law for gravity.

## Replay

Run sh replay.sh in this directory with Python 3 and a system LAPACK supported by R250. Results appear in results.json, folded.json and checks.json. SHA checks on the original core and source files identify the tested versions. The automated checks use tolerances for floating-point differences. Initial thresholds appear in protocol.md. The recentering design follows the observed failure and is recorded in follow.md. The optional separate.py reproduces the exploratory carrier split that motivated that follow-up.
