# Identifying a loop rule with unknown channel gains

At one spatial site, record the launch label and two averages over opposite label pairs. With these three traces we can test a constant nonzero commutator even when the gains on the two side channels are unknown. The continuous-time argument is exact for the assumed smooth linear equation. A sampled implementation requires enough temporal resolution and signal on both side channels.

## Algebraic test

A positive y step shifts the internal label by f(x mod 5). An x step leaves the label alone. The unit-square shift f(x+1)−f(x) is constant and nonzero for exactly 20 of the 3,125 functions. The target grating is initially nonzero on x and y multiples of five and on label zero. The common spatial envelope is unknown, the initial velocity is zero and the launch value is nonzero. At the origin the two values on each pair ±j coincide by simultaneous reflection of y and the label. Denote the three ideal traces by R₀,R₁,R₂.

Each trace is a weighted sum of time operators Tₐ acting on the same free spatial signal, with a a squared cell mass. On a cosine of frequency ω the operator returns the cosine at frequency √(ω²+a). Thus TₐTᵦ=Tₐ₊ᵦ on cosine functions and then on continuous histories by density and boundedness. The integral formula is given in R318. The signed spectral weights Hⱼ of the cell Laplacian L are the matrix elements of its spectral projections from the launch site to label j at that site. In particular the moment of order k is [Lᵏ]ⱼ₀. The common factor αK₀ multiplying each eigenvalue cancels at fixed moment order.

Summing over labels removes the rule. The neutral measure N=H₀+2H₁+2H₂ is identical for all f. Let A be the label-zero measure of the target. Unknown constant gains can be absorbed into two coefficients. Exact consistency for a candidate is

    N * H₀ = A * (H₀+β₁H₁+β₂H₂).

Here * is convolution under addition of squared masses. If a first unequal moment exists at order k, the history difference has leading term equal to that moment difference times (−αK₀)ᵏG(0)t²ᵏ/(2k)!, so the full continuous traces cannot coincide for any common spatial profile with G(0)≠0.

We computed integer moments on the 125-state cell and used exact rational elimination on the resulting two-column equations. A convolution moment is Σ binomial(k,j) mⱼ nₖ₋ⱼ. For the target the unique ideal pair is (2,2). Of the 84 other rooted representatives, five fail at order 4, four at order 6, 71 at order 7 and four at order 8, even when fitting arbitrary real coefficients. This is a finite comparison of a specific family of periodic rules.

## Finite records and gain calibration

The three channels share units set by the initial reading of R₀. We fit the two coefficients at times 4,8,12,16 using the full preceding traces in the integrals. At 20,24,28,32 we require the largest consistency residual to be at most .00171767, fixed in R318. The test times are later points in the same histories, so these are not independent random samples.

With 257 equally spaced samples per channel and composite Boole quadrature, the Gaussian target has residual .00010879 and the nearest full-rank negative .00333956. The R316 equal-energy radial mimic gives .02349490. For unit gains the fitted target coefficients are 2.00010 and 2.00027. Simpson quadrature also separates the recorded examples. Trapezoid quadrature rejects the target on the three coarser grids, including 1,025 samples, then passes at 4,097. Higher sampling or a more accurate quadrature can matter as much as the underlying dynamics.

The five constant rules have zero ideal side responses. The two-coefficient fit abstains on that rank deficiency. With known nonzero gains the exact vanishing of side responses contradicts a true target, but in finite noisy data a missing channel can look similar. With an actual missing channel every test is rank deficient. Exchanging the side pairs is equivalent to exchanging the fitted coefficients. The noise calculations below use the canonical pair order.

## Cost of poor calibration

Scaling the pair gains to (.17,3.1) or (.001,1) preserves the full-rank noise-free decisions. The largest fitted matrix condition number among tested full-rank records rises from 67.3 to 626 and 34,214 respectively. At the coarsest Boole grid the sufficient uniform additive tolerances in normalized observed units fall from 2.88×10⁻⁶ to 1.02×10⁻⁷ and 1.16×10⁻¹¹. These are conservative lower bounds for the recorded examples.

For training matrix M, fitted vector x, residual r and least singular value s, bound matrix and right-hand errors by d and e. Provided d<s, the change in x is bounded by

    (e+d||x||)/(s−d) + d||r||/(s−d)².

This follows by writing the perturbed least-squares solution with the pseudoinverse, using Mᵀr=0. We propagate this bound through the later rows and compare with the observed decision margin. See noise.py. Rapid gain drift, launch-reference errors, nonlinear dynamics and unknown carrier patterns are outside this guarantee.

Run sh replay.sh for the exact moment calculation and archived checks. FULL=1 sh replay.sh with NumPy and SciPy regenerates the sampled traces and noise bounds.
