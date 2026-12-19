# Reconstruction from three labels

Use all spatial positions. Let Z shift the counter, and let a site i include X,Y,W,z. X and W neighbors preserve z. The two nearest Y neighbors have z±X. Every fifth neighbor preserves z. With K=K₀/d², H=1+K₀−K, κ=.04K and ρ=.04H, the update is

    qₜ₊₁(i)+qₜ₋₁(i) = aₜ qₜ(i) + κ Σ₁ qₜ + ρ Σ₅ qₜ + Φᵢ(qₜ),
    aₜ=2+.04[fₜ−6(1+K₀)].

The sums include six sites each. Φ includes the .04 factor in the nonlinear terms. Coordinates are periodic with spatial lengths divisible by five. The coefficient fₜ follows the known free four-tick cycle.

## Free recovery and shortest interval

Take six consecutive observations t=0 through 5 of the same three labels at all sites. First suppose Φ is known. At X nonzero modulo five the two Y neighbors traverse a five-cycle on the counter. Each of two missing labels has a visible neighbor on this cycle whose other neighbor is also visible. This holds both when the hidden labels are adjacent and when one visible label separates them. Center the equation at the corresponding neighboring Y site of that visible label. All terms except the chosen missing sample are available. Solve by division by κ. Do this at t=1 through 4.

At X divisible by five use the equation one step away at X+1, with the missing label as its center. At t=2 and 3 every term is now known except the X−1 neighbor. The fifth X steps keep the same X residue. This recovers the entire center pair, which determines the full free state. The argument is local with finite spatial range. It does not require a Fourier cutoff or a restriction to one harmonic.

For sharpness take q₂=0 and q₃ supported at a single X divisible by five, at one hidden label. Then q₁=−q₃. The two outer free fields q₀ and q₄ vanish at all visible labels since a single nearest hop from this seed cannot change z. Yet q₅ is visible by the six-sample reconstruction. Thus five samples can fail even to determine the next visible value. This minimality concerns the free update.

## Explicit nonlinear stability radius

Let R bound the absolute values in both six-slice records, E bound the maximum pointwise difference of all six full slices, and δ bound the difference on measured entries. The nonlinear force includes S=T Pq with P the counter average and T=I−L/[12(1+K₀)]. Both have norm 1 in the sup norm by nonnegative averaging. Thus |S|≤R and |q−Pq|≤2R. Their differences between records are bounded by E and 2E respectively. Spatial bond differences introduce at most another factor two. The function b(s)=s/√(1+s²) satisfies |b|≤R, |b′|≤1 and |b″|≤3R on the interval. Put Bf=6(1+K₀), Bs=6K. A uniform bound for the Lipschitz constant of Φ is

    ℓ=.04 { |γ| [(12 Bf+32 Bs) R+(6 Bf+24 Bs) R³] + 5 R⁴/d⁴ }.

Indeed the charged factor (bᵢ+bⱼ)Δc gives 16R per short bond by the product rule. The corresponding neutral term gives 8R per full bond. The variation of the squared gradients in the coefficient of b′ gives 4R per full and 16R per short bond. The derivative of b′ contributes at most 6R³ per full and 24R³ per short bond. The fifth-power stabilizer supplies the remaining term.

Let B=max |aₜ|+6κ+6ρ, c=(B+2−κ)/κ, and G=(B+ℓ)(B+ℓ+1)+1. The first substitution has error ≤cδ+ℓE/κ. The second has error ≤c²δ+(c+1)ℓE/κ. Extending the reconstructed center pair by two steps both ways costs at most G. Hence

    E ≤ G c² δ /(1−Q),     Q=G(c+1)ℓ/κ,

whenever Q<1. This establishes uniqueness on any set whose six-slice amplitudes stay below the chosen R. It gives a constructive iteration. Start with a proposed middle pair. Propagate it for two steps both ways, clipping values pointwise to [−R,R]. Evaluate Φ on the proposal. Perform both substitutions using the measurements and these fixed Φ values, then clip the recovered middle pair. At fixed observations the map contracts in the sup norm by at most Q. Noise in the measurements changes its fixed point by at most c²δ/(1−Q). Clipping leaves a valid true solution unchanged. There is no assumption of smooth spatial data.

The estimate deteriorates on refinement. For small R, κ scales like 1/d² and c grows like d², so the certified radius decreases roughly as d⁻⁴. This is a sufficient bound. The deterioration matters because this inversion depends directly on individual weak nearest hops.

## Sharp scaling of the six-tick inverse

Take the five-tick witness with a unit central impulse. Only two nearest moves can make it visible at t=5. The first changes X by ±1. The second changes Y and the counter by one in magnitude. Each of the four paths ends at a different position when the periods are divisible by five. At least one of the two possible new counter values must be visible, since only two labels are hidden and one is the initial label. The maximum six-record observation is therefore exactly κ². The center pair has unit norm. Any exact Lipschitz reconstruction of that pair has gain at least κ⁻², even near zero for the nonlinear model because its derivative there is the free evolution. The three-label algorithm has gain at most c²/(1−Q). At the certified R this also grows as d⁴.

For d≥1 and R≤.000005/d⁴, the constants obey B≤2.004, ℓ≤8.138×10⁻⁷/d⁴ and G<7.021. Using c+1=(B+2)/κ and K₀≥.208908 gives Q<.328. The certificate hence applies to all integer refinements. It does not bound the gain for observation times that grow with refinement.

## Why two labels can miss a free mode

A counter translation reduces any observed pair to {0,1} or {0,2}. In a Y period divisible by ten multiply a 5×5 matrix h indexed by X modulo five and z by (−1)ʸ. Keep W constant. The following rows give an integer witness.

    observations 0,1          observations 0,2
    0  0  0 −1  0              0 −1  0  1  1
    0  0  0 −1  0              0 −1  0  1  1
    0  0 −1  1 −1              0  1  0  0  0
    0  0 −1  1 −1              0  1  0  0  0
    0  0  0 −1  0              0 −1  0  1  1

The observed columns vanish. Direct addition gives h(x+1,z)+h(x−1,z)−h(x,z+x)−h(x,z−x)=0. Fifth and W moves multiply this spatial pattern by scalars. The span of the field is invariant under the free update at every time. Arbitrarily long free observations of these labels cannot distinguish the mode from vacuum. This alone does not imply ambiguity in future free observations.

For finite nonlinear records, the derivative at zero still annihilates the witness. The two signed perturbations ±A h therefore have visible difference of order at most A³. Any Lipschitz inverse near zero, or any Hölder inverse with exponent above 1/3, would bound the order-A state difference by a smaller order, which is impossible. The result holds for fixed finite windows and this observation map. It does not assert that a nonlinear two-label observer is exactly noninjective. If the spatial translations commute without counter permutations, all omitted labels are invisible to the free update because each evolves independently.
