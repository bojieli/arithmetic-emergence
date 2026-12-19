# At finite spacing, exact arithmetic can give an unusable detector

The measured response carries information about the square-loop rule after only a few ticks. Extracting that information accurately is a separate numerical problem. The exact finite-step transform amplifies errors by about 10¹⁵ at time 32. Restricting the calculation to the physical spectral band makes it useful on a low-frequency grating. Other launches can still defeat the classifier.

## Finite recurrence

The positive y step adds f(x mod 5) to a label mod 5. The target has a constant nonzero square-loop shift. Take a grating repeated every five sites transversely, with a common arbitrary profile in W for all occupied labels. Assume the two initial time slices coincide. Transform the labels into harmonics r=0,1,2. The other two harmonics are conjugates. For one W eigenvalue x and horizontal cell eigenvalue λ the normalized time sequence is

    P₋₁=P₀=1,
    Pₙ₊₁(x)=(aₙ−x)Pₙ(x)−Pₙ₋₁(x),
    observed mode = Pₙ(x+b),     b=.04 K₀ λ/d².

Here aₙ is the known period-four coefficient and x includes the .04 time-update factor. The polynomials P₀,…,Pₙ have distinct degrees and nonzero leading coefficients. Write Pₙ(x+b)=Σⱼ C_b(n,j) Pⱼ(x). Substitution gives

    C_b(n+1,j) = C_b(n,j−1)+C_b(n,j+1)
                +(aₙ−aⱼ−b) C_b(n,j)−C_b(n−1,j)
                +δⱼ₀ C_b(n,0).

The starting rows at n=−1 and 0 are both the unit row at zero. Use zeros outside each row. Polynomial translation immediately gives C_b C_e=C_{b+e}. Spectral averages of these triangular matrices commute exactly.

After normalizing each harmonic by its initial value, the traces have form Yᵣ=T_{f,r}G for the same longitudinal sequence G. The neutral operator N=T_{f,0} is independent of f. Thus the true candidate satisfies N Yᵣ=T_{f,r} Y₀. A first unequal moment of order k in the comparison measures gives an exact discrepancy at tick k proportional to

    (−.04K₀/d²)ᵏ Δmomentₖ G(0).

The leading term follows directly from the degree of Pₖ. R326's integer calculation finds such a difference by tick seven for every incorrect nonconjugate channel assignment. The size falls as d⁻²ᵏ if the tick number stays fixed. The experiment instead holds physical duration fixed and observes more ticks under refinement.

## Numerical conditioning

The full polynomial transform is constrained at every value of its argument. Physical W modes with one horizontal shift satisfy

    0 ≤ x+b ≤ .04[4(1+K₀)+8K₀/d²].

For each output at 4,8,…,32 we fit a causal row on Chebyshev nodes in this interval, using the singular-value cutoff 10⁻¹¹ of the largest value. We tested its response on an independent interlaced grid. This check measures error at sampled points. It neither proves a uniform bound between points nor controls arbitrary cancellation by large signed spectral weights.

At d=1,2,4,8 the largest exact-transform absolute row sums are approximately 1.27–1.30×10¹⁵. Applying those rows in double precision to the spectral grid produces maximum errors .094 to .222. The regularized rows give norms 39.51,16.12,8.38,5.77 and maximum errors below 1.39×10⁻¹⁰. We froze these rows before scoring the profile panel. The exact rows falsely reject the true rule on the width-12 Gaussian at every resolution.

## Detector performance and hidden assumptions

The regularized test uses the threshold fixed in R326, .00246484. For each rule the smaller of the two possible shared harmonic assignments is used. A residual below .9 times threshold accepts the affine hypothesis, above 1.1 times threshold rejects, with abstention between or on missing channels.

At every d the unmodulated Gaussian gives one correct acceptance and 84 correct rejections on the representative panel, with no abstentions. A fixed label mixture multiplying that same profile gives the same result. The largest measured target residual is 1.16×10⁻¹⁰. With only the neutral channel occupied all 85 abstain.

The same profile times cos(2.8W) gives 15 false acceptances and six abstentions at d=1. At d=2,4,8 there are 29 false acceptances and 25 abstentions among 84 negatives on each mesh. A small consistency error can mean that multiple rules agree to the chosen accuracy. R332 tests a margin against those alternatives.

Putting only 5% of the launch on an adjacent label with half the Gaussian width makes the true target abstain at d=1 and fail on the three finer grids. At 25% it fails everywhere. Adding .15h times the common Gaussian to the preceding slice rejects the true rule at every spacing even when both slices use the same label. The standing-launch transform cannot remove unrestricted predecessor data. R330 tests time reflection as an extra observation.

This report concerns the linear finite-step experiment. The nonlinear trials are separate. Run sh replay.sh to score archived results and FULL=1 sh replay.sh with NumPy and SciPy to recompute the operators and profile panel. The full-polynomial errors are expected to be sensitive to numerical implementation.
