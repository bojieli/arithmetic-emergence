# Can a product and a moving clock count spatial dimensions?

**The joint test cannot select three dimensions.** The same evolution can be embedded in arbitrarily many additional commuting directions. For the ideal logarithmic force, the extension can be localized with finite squared norm in every added direction. This preserves the clock and arithmetic measurements under the original axial aperture. A detector with a fixed aperture in every direction introduces a separate dependence on dimension.

## What counts as an axis

The [single-trajectory detector](../../round63/symmetry/report.md) uses a finite cell of 5 × 25 × 5 states labelled x,y,z. The y step adds x to z. The [joint experiment](../../round66/joint/report.md) adds a long w cycle for motion. The x,y periods stay fixed under axial refinement. Consequently there is already an exact representation with **one extended direction** w and a 625-component field at each site. The detector still needs access to many cell components. Interpreting x,y as short spatial directions instead gives three spatial coordinates before the extension. This freedom of description preserves the underlying cell graph.

Appending k commuting lattice directions allows 1+k extended directions with the same cell, or 3+k spatial coordinates when counting x,y. Constant replication in each added coordinate is exact for any pointwise force including the numerical floor, since every added difference vanishes. On infinite extra axes this would cost infinite norm. A stronger result addresses that limitation.

## Exact tensor extension

Write the centered recurrence as δ²_t u = A u + F(u), with A the original spatial differences and F(u)=u(α log u²−1), α=0.1, F(0)=0. On each extra axis let

    B g(j) = ¼[g(j+1)+g(j−1)−2g(j)] + g(j+5)+g(j−5)−2g(j).

Use microspacing 0.2 as in the coarse joint study. Let g be a positive solution of B g + αg log g² = 0. Define G(j₁,…,jₖ) as the product of the k profiles and U = G u. Prepare both initial slices and both writes with the same multiplier. The new spatial operator is A + ∑ Bᵢ. The identity

    F(Gu) = G F(u) + αGu ∑ log g(jᵢ)²

cancels all added spatial terms. Induction gives U=Gu at every tick, including through zero crossings. This argument works for any time step and any original A acting independently of the added coordinates. It asserts an invariant family of preparations. It gives no transverse stability theorem, no guarantee for noisy or unshaped writes, and no common cost of preparation at different dimensions.

### Existence even on the infinite lattice

On cycles of length n>10 minimize

    C(v) = ⟨v,−Bv⟩ − α ∑ vⱼ² log vⱼ²     subject to ∑ vⱼ²=1.

Use 0 log 0 = 0. Compactness gives a minimum cₙ. Replacing v by |v| can only lower its difference energy. Choose a nonnegative minimizer and move its maximum to zero. The objective is continuously differentiable including at vanishing components. Lagrange multipliers and the inner product with v give

    −Bv − αv log v² = cₙ v.

At a zero, all neighbors must vanish, a contradiction by connectivity. A unit point mass gives cₙ ≤ 2.5, and both parts of C are nonnegative on the unit sphere. Since the entropy is at least −log(max v²), one has v₀ ≥ exp(−cₙ/(2α)). Thus gₙ=exp(cₙ/(2α))v solves the stationary equation with gₙ(0)≥1 and squared norm at most exp(25).

Center the cycles and take a pointwise convergent diagonal subsequence as n increases. Each fixed finite interval retains the same norm bound. The limiting sequence is in ℓ², has value at least one at zero and satisfies the local equation by continuity. Connectivity again gives positivity. It tends to zero at infinity and has finite difference energy. Multiplying the equation by g shows the log term is absolutely summable since g and Bg are in ℓ². Tensor products therefore give finite extra norm and energy for every fixed finite k. This existence argument does not identify a unique profile or prove convergence of the computed branch to this particular subsequence.

### Certified periodic example

The numerical solver uses the even subspace on the cycle and variables q=log g. For neighbor offsets s=±1,±5 and weights w=¼,1 respectively the equation becomes

    Rᵢ(q) = ∑ wₛ [exp(qᵢ₊ₛ−qᵢ)−1] + 0.2qᵢ = 0.

Newton iteration starts from the continuum Gaussian estimate qᵢ=0.5−0.05(0.2i)²/1.01 on the half cycle. A separate rational check in certify.py proves a root on the 150-site cycle. Round q and a proposed inverse P of its Jacobian to integer multiples of 10⁻¹⁵. Use Taylor degree 39 with remainder bounded by 27·3⁴⁰/40! for exponent arguments of magnitude at most three. Each rounded exponential has absolute error at most 10⁻¹⁵. This adds at most 2.5×10⁻¹⁵ to the residual bound and 5×10⁻¹⁵ to the infinity-norm Jacobian bound. All certificate comparisons use exact rational arithmetic.

In a sup ball of radius r=10⁻¹⁰ every argument stays below three in absolute value. The mean value theorem bounds the Jacobian change by 2·2.5·27·2r ≤ 300r. The computed bounds are ‖P‖∞ < 42.916, ‖R‖∞ ≤ 8.35×10⁻¹⁵ at the center, and Lipschitz constant < 1.29×10⁻⁶ for q ↦ q−PR(q) throughout the ball. The center displacement plus that constant times r is below r. The map contracts into itself and P is invertible since ‖I−P DR‖∞ < 1. Thus a root exists in this ball. The certificate concerns the ideal equation on this cycle.

Cycle lengths 150, 300 and 600 gave peaks 1.6558010 to seven decimal places, squared norms about 76.08268 and squared mass fraction 0.978282 within ±5 physical units. The 150-site minimum was 0.00006722. These checks support localization on the measured scales. Only length 150 was certified.

## Which observations survive?

A fixed finite average over added coordinates gives the mean field a positive constant multiplier. A single transverse site or an ℓ² matched weight also works. On infinite extra axes a volume-normalized average tends to zero by Cauchy–Schwarz and cannot recover a clock. Its interpolated positive zero crossings do not shift. The complex projected product D at each w gains the factor G. Integrating D² and |D|² over the new coordinates multiplies both by ∑G². The phase, local fraction and comparisons to identically shaped blanks, launch and mirror controls are unchanged. An absolute noise or amplitude threshold needs its own calibration.

The no-write energy center used in the original study can also be preserved. At each w, summing the new gradient energy over the added axes gives ⟨G,−∑ Bᵢ G⟩u² = α∑G² log G² u² by summation by parts. This cancels the extra logarithmic potential in the original energy convention. All other terms including the centered kinetic diagnostic acquire ∑G². The circular energy center therefore stays fixed relative to the base record. No assumption of exact discrete energy conservation is required.

For an extra box |0.2jᵢ|≤5 the measured fraction of total projected intensity becomes the original axial fraction times 0.97828173ᵏ. The projected phases and ratios among similarly windowed controls still agree. At k=32 this factor alone falls below one half, so this particular aperture cannot satisfy a majority requirement even at perfect axial retention. A ball of fixed Euclidean radius would be a different test. The extra mass, peak amplitudes, detector extent and number of samples are distinguishable resources.

## Independent evolution and projected replay

1. **Direct CPU evolution.** The C++ program evolves the full 625 × 150 site field alongside a separately evolved 625-site field. It makes no factorization during propagation. The original axial coordinate is constant as in the round 63 symmetry test. The two 0.01 writes at ticks 0 and 2 are multiplied by the stationary profile in the extension. At 20 ticks after the second write, 25/25 decoded, maximum absolute field discrepancy from the tensor prediction 6.1×10⁻¹⁵. For (a,b)=(1,2), all 600 successive readings decoded. Maximum field discrepancy was 3.17×10⁻¹⁴ and the 19 positive mean crossing times differed by at most 2.28×10⁻¹⁴ time units. This test measures clock preservation in a stationary experiment.

2. **Moving-record replay.** Apply the proved observable transformations to the archived coarse round 66 joint records, recompute speeds, crossings, phase decisions and the 61 required spatial comparisons, and compare with the archived answers. For k=0,1,2,4 the 45,000 moving product readings per extension all decoded. In increasing speed order 0.25, 0.35, 0.45, the numbers of pairs passing the clock were 25, 0, 0 and the joint counts were 15, 0, 0. Restricting added coordinates to the box above left those joint counts unchanged. The largest clock-error change was 1.12×10⁻¹⁶ or less. The records share a common source and the replay is an algebraic consistency check. No full moving field with extra axes was simulated.

3. **Numerical cutoff.** The source code uses log max(u²,10⁻¹⁰⁰). This breaks exact nonconstant separability for tiny inputs. For one isolated force evaluation the difference from ideal F is bounded by 2α·10⁻⁵⁰/e by maximizing x log(10⁻⁵⁰/x). Thus the extra factorization residual per force evaluation is bounded by (1+G) times this quantity for an exact profile. This is a local bound only. The CPU experiment used the floor. The moving replay assumes the ideal scaling of the stored data. Uniform replication stays exact even with the floor.

Run `python3 run.py` here with Python 3.10+ and a C++17 compiler. The replay reads samples.txt (`../../round66/joint/samples.txt`) and results.json (`../../round66/joint/results.json`). Local results.json includes the rational center, profile, independently evolved readings and all replay summaries. Two CPU runs produced identical files. This is an exploratory counterexample study.
