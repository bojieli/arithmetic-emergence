# More readings along W do not always recover the missing distinction

The R348 localized pulse has W profile exp[1−1/(1−(W/20)²)] cos(ΩW) inside |W|<20 and zero outside. The launch remains a transverse grating. Here the receiver may move anywhere along W, but must remain on the original transverse cell. The two charged harmonics have the same initial normalization at the source. Each comparison uses identical W launches.

At Ω=8 the prediction that following W=ct would restore separation was **wrong**. For 01214 and 01414 compared to 01234 the continuous upper estimates on this path are 1.232 and 1.985 millionths. Both fall below the two-millionth threshold. A fixed W=32 also fails. At W≈36.36 and t=32 the 01414 difference does reach 2.026 millionths, just above threshold. Independent direct integration gives the same value. For 01214 the whole space-time upper estimate remains 1.313 millionths. The untested freedom to move transversely is important.

At Ω=16 both alternatives have peak differences below 2.81×10⁻⁸ everywhere in W and for every time through 32. At Ω=32 both upper estimates are below 3.75×10⁻¹⁰. These are comparisons of finite time histories with fixed absolute error per normalized reading. They do not imply indistinguishability at higher precision or outside this observation interval.

## Bounds and checks

Periodize on side 120. Since 20+cT<60, compact support and finite propagation make the centered copy valid on the entire affected region. The numerical evolution uses cosine frequencies up to 56 and N=2¹⁸ spatial samples. For a Fourier coefficient at k the cell contribution is the difference of the two spectral averages of cos(t√(c²k²+μλ)). Interpolate in t on intervals of length 1/64 at 13 Lobatto nodes. For each time-polynomial Bernstein coefficient sum absolute weighted Fourier coefficients. This bounds the amplitude for every W. The analytic time interpolation allowance for derivative scale D and width h is twice the retained absolute coefficient sum times (hD)¹³ 2⁻²³/13!, with D=√(c²k_max²+8μ).

Add the discarded discrete coefficients and a derivative bound on the Fourier tail beyond Nyquist, including aliasing. For the envelope e exp(−1/Q), Q=1−z², its mth derivative in z equals the envelope times Pₘ/Q²ᵐ. Use P₀=1 and Pₘ₊₁=Q²P′ₘ+(4mzQ−2z)Pₘ. Six integrations by parts after frequency shifting by the carrier give the tail used in continuous.py. The original unwindowed centered region is sufficient by finite propagation.

The adaptive refinement for Ω=8 uses cutoff 40 and retains cancellations between modes. Evaluate each time-polynomial Bernstein coefficient at a spatial mesh of 2048 points. For spatial step Δ the error of linear interpolation is at most Δ²/8 times the sum of k² times the absolute spatial coefficients. The moving-path estimate multiplies each time waveform by cos(ckt), increasing its derivative scale to D+ck_max. The same rounding caveat applies throughout. These calculations include analytic truncation allowances but do not certify floating point roundoff.

An independent causal Bessel-kernel quadrature in validate.py checks the sampled maxima. Run sh replay.sh for archived scoring. FULL=1 sh replay.sh reruns the numerical calculations using NumPy and SciPy.
