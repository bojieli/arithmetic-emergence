# R628 · Recovering the projector histograms from finite local measurements

**A local velocity impulse and 81 displacement samples per site suffice under the R614/R616 regular scalar hypothesis with the native spectrum.** An unknown gain at every site cancels against the common zero-mode drift. For a bounded error of 10⁻⁷ in the gain-normalized linear impulse response, the worst normalized entry errors at 625 sites are below 3.084×10⁻⁶ and 2.300×10⁻⁶. The bound survives arbitrary permutations of each histogram separately.

There is also a uniform finite-amplitude result for the full original pointwise force. Six signed pulses with precise ratios and bounded readout error give worst **doubled** normalized errors below .000229 and .000171. These fit inside the [R627](../../round627/robust/report.md) reported identification radii .002 and .000625. The factor of two permits comparing any two models consistent with the same bounded-error record when the native model is one of them. The group conclusion depends on R627's regularity and separation result.

This is a conditional measurement protocol and a numerical simulation. We assume a spatially uniform cell, real displacement, known inertia, common time standard, constant vacuum direction, known spectrum and ranks, exact impulse site and separable local channels. The protocol does not establish that an internal observer has this equipment. It cannot infer arbitrary unknown couplings, or recover a row from only the source's own return.

## Measurement

Let M be the symmetric squared-frequency operator and Pⱼ a distinct-level projector. The simple zero mode is constant. For a velocity kick at o and zero initial displacement, the linear unit response at detector i is

    Yᵢ(t) = t/N + Σⱼ₊ Pⱼ(i,o) sin(ωⱼt)/ωⱼ.

Use samples at t=0,2,…,160. The first sample can be the pre-pulse baseline. Each channel reads cᵢ + gᵢ[Yᵢ(t)+eᵢ(t)], with fixed unknown offset cᵢ and positive gain gᵢ including any common impulse factor. Bound |eᵢ(t)| by ε. Assemble the temporal columns 1, t and sin(ωⱼt)/ωⱼ. The 125 and 625 cells have respectively 14 and 34 distinct levels including zero. No eigenvectors enter the filter. Take the three inverse rows for the ramp and first two sine coefficients. Divide each positive coefficient by the measured ramp coefficient and then by its band rank. This yields

    Bⱼ(i) = N Pⱼ(i,o)/rⱼ,    r₁=10, r₂=14 or 16.

Only B₁ is needed on 125 sites. On 625 sites retain the two histograms separately. The rank and constant-mode normalization are essential. Stable site labels are needed during a trace, after which they can be discarded. Gain can differ between sites and between independent histogram acquisitions.

For a symmetric square forcing pulse of known duration h<4 centered on t=0, use a **pre-pulse** baseline in place of the midpoint reading. Every later sample lies after the pulse. Divide the recovered band coefficient by sinc(ωⱼ h/2), where sinc(z)=sin(z)/z. The zero ramp is unchanged. Numerical quadrature for h=.125 and .5 gave errors below 7×10⁻⁹ after correction. This extension is for the linear design. The finite nonlinear proof below uses velocity initial conditions.

One detector can instead be held fixed while the source visits every site in separate reset trials. Reciprocity of the linear response exchanges source and detector, and the ramp normalizes trial amplitudes. A 625-site numerical check reached 7.46×10⁻⁷. Equivalently a smaller detector array can cover disjoint subsets on repeat runs. All require complete spatial coverage or other information. The source diagonal itself is known exactly by transitivity, so one may omit it and insert Bⱼ(o)=1. A missing **other** entry can be imputed by zero row sum at a worst-case cost up to N−1 times the remaining error. Two missing values cannot be separated by their sum alone.

## Linear certificate

The [filter certificate](certify_rows.py) rounds each temporal weight to an integer divided by 10¹⁸, replacing its first weight to enforce exact zero sum. It evaluates the columns using R600's outward integer intervals and radical spectrum. Sines and cosines are enclosed by dividing phase by 1024, using Taylor through order 32 with absolute remainder ≤1/33!, then doubling ten times. Duplicate level enclosures are unioned. Thus floating-point least squares only proposes weights. The integer filters themselves are verified.

Write w₀,wⱼ for the ramp and band weights, and δ₀,δⱼ for maximum absolute leakage from the design columns including error from 1 on the intended column. Cauchy–Schwarz and orthogonality give Σₖ|Pₖ(i,o)|≤1. Transitivity gives |Bⱼ|≤1. If N(δ₀+ε‖w₀‖₁)<1 the error of the ratio obeys

    |ΔBⱼ| ≤ N (δ₀ + δⱼ/rⱼ + ε max± ‖wⱼ/rⱼ ± w₀‖₁)
              / (1 − N(δ₀+ε‖w₀‖₁)).

The maximum over ± bounds all possible Bⱼ by convexity while retaining the common sample errors. Sorting cannot increase the max discrepancy. These are exact-arithmetic bounds for the supplied filters. Ordinary floating-point readout should allocate extra margin and avoid subtracting a large hardware offset after quantization.

| N | Samples | Max leakage | B₁ bound | B₂ bound |
|---:|---:|---:|---:|---:|
| 125 | 81 | 3.72×10⁻¹⁵ | 6.15×10⁻⁷ | 5.14×10⁻⁷ |
| 625 | 81 | 5.28×10⁻¹⁵ | 3.09×10⁻⁶ | 2.30×10⁻⁶ |
| 125 | 49 | 4.81×10⁻¹⁴ | 6.61×10⁻⁷ | 5.69×10⁻⁷ |
| 625 | 49 | 1.21×10⁻¹⁴ | 3.86×10⁻⁶ | 3.35×10⁻⁶ |

The certificate (`certificate.txt`) uses ε=10⁻⁷ for this table. Shortening to 25 samples on 625 sites produced an adversarial B₂ error .00123. This particular fit is inadequate at that horizon. There is no minimality claim.

The optional derivative-nulling filter also suppresses the frequency derivatives of all positive columns. For an absolute frequency shift ≤10⁻⁶, the second derivative of sin(ωt)/ω is bounded by t³/3, by differentiating the integral of cos(ωs). Adding this Taylor remainder and derivative leakage bounds B₁,B₂ errors by 8.00×10⁻⁶ and 6.85×10⁻⁶ at 625 sites with the same ε. A common time-scale error can be treated as a frequency shift after absorbing its overall scale into the gain. Numerical 100 ppm time dilation shifted the ordinary estimate by .00134 and the derivative-nulling estimate by 4.15×10⁻⁶. The latter is empirical at that larger perturbation. Arbitrary unsynchronized jitter is different. The absolute unit-response time derivative is ≤1, so a jitter budget adds directly to ε.

## Uniform bound for six physical initial kicks

This stronger variant was developed after the initial numerical protocol. It applies specifically to the original law

    X″ = −X ⊙ M(X⊙X)/2,     X(0)=1,     X′(0)=a eₒ.

Take complex a with |a|≤R=5×10⁻⁵ and T=160. Decompose X−1=c1+y, with c the mean and y mean-zero. Use the ordinary Euclidean norm, unweighted, on y. Let C=2TR/N, Y=4R, m=.359 and let Λ=1 on 125 sites or 1.4 on 625 sites. The radical intervals certify positive frequencies ≥m and ‖M‖≤Λ. The linear mean-zero propagator for the forced oscillator has norm ≤1/m. Under |c|≤C, ‖y‖≤Y the nonlinear acceleration after moving My to the left is

    −(2c+c²)My − (1+c)y⊙My − (1+c)M(y⊙y)/2 − y⊙M(y⊙y)/2.

The first and third terms have zero mean. Using ‖u⊙v‖₂≤‖u‖₂‖v‖₂ and bounding sums of products by Cauchy–Schwarz gives

    |c| ≤ TR/N + T²Λ [(1+C)Y² + Y³/2]/(2N),
    ‖y‖ ≤ [R + TΛ ((2C+C²)Y + 1.5(1+C)Y² + Y³/2)]/m.

Relative to C,Y these bounds are respectively .5321,.9443 or better at 125 sites and .5449,.9156 or better at 625. Thus a first exit cannot occur, velocities remain bounded, and the analytic polynomial evolution is holomorphic in a through the required interval. These [rational checks](guarantee.py) use only spectral bounds and the constant kernel.

For each coordinate at each sample, let f(a)=Xᵢ(t;a)−1. Then |f|≤C+Y on the disk and f(0)=0. Schwarz's lemma gives |f(a)|≤(C+Y)|a|/R. Use six reset kicks ±a for a=(1,2,3)×10⁻⁶. Even with detector gain 1.25 the largest deviation is below 25×10⁻⁶. The measurement range is for a baseline-subtracted channel.

For each magnitude form S(a)=[f(a)−f(−a)]/(2a). Estimate f′(0) with weights (3/2,−3/5,1/10) on the three S values. These cancel the first two even powers in the odd quotient. With zⱼ=(aⱼ/R)², the higher weighted moments are coefficients of

    Σⱼ wⱼ/(1−zⱼs) = 1 + (∏ zⱼ)s³ / ∏(1−zⱼs).

They have a common sign. Cauchy's coefficient bound therefore gives absolute truncation error ≤(C+Y)/R × ∏ zⱼ/(1−zⱼ), below 1.52×10⁻⁸. This avoids inferring an error bound from convergence curves.

Allow an absolute readout error at each signed sample of 25×10⁻⁶/2²⁴ (about 1.49×10⁻¹²), with gain in [.75,1.25]. This is a 24-bit-equivalent **total** error budget, not an assumption about typical instrument resolution. The odd extrapolation multiplier Σ|wⱼ|/aⱼ is 11×10⁶/6. Dividing by the minimum gain and adding the analytic tail gives ε<3.7×10⁻⁶. Constant additive bias cancels, but stability across all six pulses, accurate relative magnitudes, polarity reversal, reset, timing and isolation are demanding. The bound leaves no unallocated instrument noise beyond its stated budget.

| N | Worst doubled B₁ bound | Worst doubled B₂ bound | Native 24-bit simulation B₁ error | B₂ error |
|---:|---:|---:|---:|---:|
| 125 | .00004546 | .00003804 | .00000202 | .00000130 |
| 625 | .00022819 | .00017015 | .00001359 | .00001017 |

The simulated 625-site micro-kicks narrowly miss the original 10⁻⁵ numerical retrieval target at 24 bits. With 28 bits the same run gave 7.75×10⁻⁷ and 6.22×10⁻⁷. Both 24-bit doubled worst-case bounds fit the R627 identification tolerances. See finite.txt (`finite.txt`), guarantee.txt (`guarantee.txt`) and certificate.txt (`certificate.txt`). The ADC checks used round-to-nearest and independent positive gains.

## Discriminating controls and practical sensitivity

Controlled isospectral tests (`tests.txt`) scrambled the detectors independently for the two histograms. At 625 sites the response of the source detector alone agreed to 6×10⁻¹⁴ across all candidates. This is exact in the linear model because diagonal entries of a projector are fixed by its rank. The native versus alternative normalized histogram distances were

| Candidate | B₁ | B₂ |
|---|---:|---:|
| Abelian R600 | .481215 | .174693 |
| R614 carry into Z | .127255 | .073028 |
| R614 nonsplit carry into W | <2×10⁻¹⁴ | .056532 |

The W lift demonstrates the need for the second band. Site-resolved estimates remained below 7.5×10⁻⁷ in all noisy comparator runs. The first-band adversarial sign pattern yielded 2.995×10⁻⁶ at 625 sites, near the linear upper bound. A missing-entry sum test reached .00178 under coherent errors. This is a weakness of that imputation rule, not an impossibility result about partial measurements.

The larger-pulse experiment (`nonlinear.txt`) used amplitudes .0025, .00125 and .000625 with signs and extrapolation weights (1,−20,64)/45. The measured larger-pulse native B₁ error after 24-bit quantization over ±.00625 was 4.48×10⁻⁶ or less. Timestep refinement used RK4 at 1/8,1/16,1/32,1/64. Without polarity reversal a single .000625 impulse at 625 sites produced error .0240. Odd differencing at the same amplitude reduced this to .0000138. The three-amplitude extrapolation gave 3.83×10⁻⁹ before quantization. The larger-pulse result is empirical, outside the analytic disk. It should not be used to certify arbitrary alternatives.

## Replay

Run `sh replay.sh` here using the shared environment or set PYTHON to an interpreter with NumPy and SciPy. The script regenerates filters, bounds, wave responses, controls and ADC examples. [finite.py](finite.py) supplies the six-kick combination, with raw integer records in finite125.npz and finite625.npz. [retrieve.py](retrieve.py) takes a headerless CSV with N detector rows and either 49 or 81 impulse-response columns spaced by 2. Its output contains the two independently sorted normalized rows. For example,

    python retrieve.py quantized625.csv sorted.csv

The quantized CSV demonstrates larger native pulses. For the rigorously bounded design load finite625.npz, call `finite.combine(q*adc)`, then `retrieve.recover`. No unknown-site mapping is needed. The reference tests use R600 graphs and radical intervals and the R614 carry construction. All experiments were local CPU runs.
