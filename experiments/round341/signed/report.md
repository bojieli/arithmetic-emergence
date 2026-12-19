# A second receiver resolves this restricted ambiguity

In the R338 continuum experiment, an ambiguity at one receiver survives arbitrarily dense time sampling through t=32. Here a second receiver at W=8 resolves it even when negative Fourier coefficients are allowed. This is a statement about a common launch for each comparison, two nontrivial harmonic pairs, a bandwidth limit and calibrated detectors.

For each candidate we measure both fields relative to the origin at t=0. An extra receiver sees a single-frequency response multiplied by cos(8k). Small signed sums at the origin need not remain small under this frequency-dependent factor. Both receivers stay in the same transverse cell. Thus this test changes W without changing which counter dynamics they sample. The neutral harmonic cancels.

With nonnegative spectra the smallest possible maximum discrepancy is at most 0.8471 millionths at the origin alone. With the second receiver the numerical lower and upper estimates are 31.1555 and 34.9092 millionths. Allowing signed spectra with total variation at most two, the corresponding origin-only bounds are 0.4517 to 0.5178 millionths. With the second receiver they become 28.7191 to 30.9764 millionths. Thus uncertainty of one millionth per normalized reading permits midpoint ambiguity at the origin but leaves a substantial separation with both detectors. The lower estimates only use time samples every half unit from 0.5 through 32. The upper estimates include all intermediate times.

## Costs and limitations

At the origin the nonnegative example has relative mean gradient energy 2.498. The V=1.2 example reduces the discrepancy to at most 0.588 millionths at energy 2.722 with measured peak amplitude one. The V=2 example has gradient cost 3.353 and peak amplitude about 1.0713. In the two-detector V=2 example the cost is 3.664 and the peak about 1.406. Total variation is an upper bound on the amplitude. These examples concern extended gratings and zero initial velocity, without finite-energy localization, nonlinear propagation or independent unknown calibrations. Each compared rule receives the exact same profile. Allowing separate fitted profiles can shrink the margin.

## Bound calculation

A real signed spectrum with integral one and total variation ≤V can be written as (V+1)/2 times one probability measure minus (V−1)/2 times another. Equal extra masses may be added to both parts. For any weighted sum D of the differences at individual frequencies, with sample weights of absolute sum at most one, a lower bound on the peak discrepancy is

    (V+1) min D / 2 − (V−1) max D / 2.

A linear program chooses the sample weights. This inequality is evaluated separately on every one of 168 comparisons including both possible pair assignments. The search may stop early when a score exceeds the required threshold. A bound obtained under a larger V also applies to a smaller V. In particular the V=1.05 lower estimate sharpens the V=1 estimate. All original and nested estimates are in scores.txt.

Use R338's formula Y(t,k)=∫cos(t√(c²k²+μλ))dM(λ) for the 5×5 transverse Laplacian at each charged harmonic. Its frequency derivative of order m is bounded by (1+4μT²)(cT)ᵐ, where c²=α(1+K₀), μ=αK₀, T=32. This follows from the cosine shift integral given in R338. Multiplication by cos(8k) replaces cT by cT+8 via the product rule. Each probability difference costs at most a factor two. Analytic remainders use degree-12 Lobatto interpolation in Bernstein form with intervals .04 in k and .125 in t. With a derivative bound R Lᵐ the interpolation error is at most R(Lh)¹³ 2⁻²³/13! per interval of width h. For time derivatives use R=2V and L=√(4c²+8μ). This numerical calculation does not include directed interval rounding.

For selected upper witnesses, a direct 25-site complex-cell Taylor propagator checks every spectral column on the .025 grid at .125 time steps. The largest discrepancy from diagonalization was below 1.85×10⁻¹⁴. The peak of each candidate launch is estimated by local maximization on a half period, with a separate Bernstein upper estimate. The gradient cost is Σpⱼ²kⱼ²/(2p₀²+Σⱼ₍₊₎pⱼ²).

Run sh replay.sh with Python 3 for archived scores. FULL=1 sh replay.sh repeats the numerical searches and independent propagation in a temporary directory using NumPy and SciPy.
