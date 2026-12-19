# A second return separates carrier dynamics from the launch

The arithmetic test had a failure. Two different loop rules could produce the same eight local readings using slightly different radial profiles of equal energy. A second time series from the same site can remove this ambiguity in the linear smooth model. It also changes the observational assumptions. The observer needs the sum over labels and temporal sampling throughout the interval.

## A common spatial signal

At a site with five labels, record R(t), the field on the launch label, and S(t), the sum on all labels. The carrier grating occupies x and y multiples of five, at label zero. Assume a common scalar envelope and zero initial velocity. A y step shifts the label by f(x mod 5). There are 3,125 possible lists and 20 give a constant nonzero difference f(x+1)−f(x), the target class. Summing the label removes every such shift.

Each squared cell mass a=αK₀λ gives an operator on time histories,

    TₐG(t)=G(t)−t∫₀ᵗ [a J₁(√(a(t²−s²)))/√(a(t²−s²))] G(s) ds.

At zero argument use the continuous factor a/2. The free-wave history G is the same for all components. For a radial envelope F it equals F(ct)+ct F′(ct). More generally spherical averaging about the observation site commutes with the spatial Laplacian, leaves the center value unchanged and reduces to this same formula for the spherical mean. Thus a radial envelope need not be specified. The assumptions of a common grating, isotropic smooth wave operator and point receiver remain important.

Let T_f denote the weighted average of the Tₐ over the spectrum of the cell Laplacian at the launch site. Let N denote the corresponding average after summing over labels, which selects the trivial label frequency. Then R=T_f G and S=N G. The kernel of N−I is continuous on a bounded triangle. Its iterates satisfy a factorial norm bound, so the Volterra equation S=N G has a unique solution for continuous S on a finite interval. This guarantees uniqueness, with no useful numerical accuracy guarantee.

## A direct identity avoids solving the inverse

On the input cos(ωt), the scalar operator gives cos(√(ω²+a)t) by the Klein–Gordon solution. Thus TₐTᵦ=Tₐ₊ᵦ. The cosine basis spans a dense subspace of continuous functions on a bounded interval, and the operators are bounded there. Consequently the identity holds on all continuous histories, and all spectral averages commute. A candidate rule g must satisfy

    D_g = N R − T_g S = 0.

In continuous time this distinguishes the target from every other rule whenever G(0) is nonzero. Indeed, if the first unequal moments of the two cell Laplacians occur at order j, the Bessel series gives leading difference

    (−1)ʲ (αK₀)ʲ Δ[Lʲ]₀₀ G(0) t²ʲ / (2j)! + o(t²ʲ).

Applying N changes only higher orders. For the target the first differences in R302 occur at j=4,6,7,8 across the 84 alternative rooted representatives. These high powers also explain why short noisy recordings are difficult. This is a conditional result about the rule class and the smooth response. It does not infer the cellular structure from unrestricted observations.

## Sampling and calibration

We evaluated D for the target on eight output times 4,8,…,32. The inputs are two time series over the full interval. We divided each series by its own nonzero initial value. The predicted smallest negative maximum absolute residual for a Gaussian launch of width 18 was .00343533 for 01224 by direct spectral composition. We fixed threshold .00171767 before sampling. Composite trapezoid integration at 257 and 1,025 samples per channel rejected the target. At 4,097 samples all Gaussian classifications passed. The target residual was .00027759, the nearest negative .00340661, and the narrow-shell mimic of R316 gave .02266627.

The discrete inverse had maximum absolute row sum 158,052 even at the finest spacing. Reconstruction errors in G reached 1.51 for the Gaussian and 1.42 for the mimic. The direct residual's row bound for two input channels was 6.939. The observed margin .00144008 thus preserves all recorded decisions under post-normalization additive errors up to .000207 per sample. This bound concerns the fixed rule and recorded cases, excluding uncertain clock phase and arbitrary unknown shapes at finite sampling.

Independent overall gains cancel on normalization. Equal and opposite gain perturbations on opposite label pairs cancel by reflection. Raising the gain of all four nonzero labels by 10% gave target residual .01067 and a false rejection. Suppressing those labels to .01 gave .10261. A single distorted sum can mix the counter components. Resolving two additional label-pair traces is investigated in R320.

Run sh replay.sh for the archived decisions. FULL=1 sh replay.sh requires NumPy and SciPy to recompute the spectral design and sampled tests. The largest inverse norm is highly sensitive to floating point and is retained as a conditioning diagnostic.
