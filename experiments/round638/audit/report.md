# R638 | Audit of finite nonlinear group inference

**The joined [R627](../../round627/robust/report.md) and [R628](../../round628/response/report.md) guarantee passes independent checks.** It applies to real symmetric regular scalar models with the specified force law and complete detector coverage. The key distinction is between unknown *stable, bounded* gains and uncontrolled changes across trials.

The stronger result below allows **unknown source and detector gains, unknown ranks and uncertain positive frequencies simultaneously**. It still identifies the native abstract group whenever the native model is consistent with the observations. A narrow frequency envelope replaces the exact spectrum. An exact uniform simple zero mode, reset, the nominal time grid and controlled impulse ratios remain essential to this proof.

## Result and measurement conditions

Use six local initial velocities ±αj×10⁻⁶, j=1,2,3, on separate resets to X=1. Let α and each detector gain gᵢ independently lie in [.75,1.25], fixed over the six traces. Each detector reads gᵢ(Xᵢ−1) on t=0,2,…,160. Use all sites including the source. Assume a total error of at most 25×10⁻⁶/2ᵇ on each reading. A centered, ideal nearest-code converter with range ±25×10⁻⁶ and b bits meets this bound. A physical converter with additional noise must share the same budget. The following numbers already include both compatible models' errors.

| N | Assumptions | Doubled B₁ error | Doubled B₂ error |
|---:|---|---:|---:|
| 125 | R628 nominal, 24 bits | .00004494 | .00003760 |
| 625 | R628 nominal, 24 bits | .00022529 | .00016799 |
| 125 | Uncertain gain and frequencies, 24 bits | .00006397 | .00005361 |
| 625 | Uncertain gain and frequencies, 24 bits | .00033830 | .00027419 |
| 125 | Uncertain gain and frequencies, 23 bits | .00012467 | .00010435 |
| 625 | Uncertain gain and frequencies, 23 bits | .00066510 | .00053833 |
| 625 | R627 group exclusion radii | .002 | .000625 |

For 125 the B₁ radius .002 suffices alone. R628 nominal here uses α=1 and unknown detector gains. The last four experimental rows use R628's derivative-nulling weights. Every positive angular frequency must lie within 10⁻⁶ of a native positive frequency. Multiple levels may lie within a single window. Cluster projectors are sums over that window and commute with the candidate regular action. Nothing requires a positive level at every center or a fixed multiplicity. Exact rank recovery below determines the two needed ranks. The windows are disjoint.

**Scope.** When the native model fits, the recovered rows are within one error budget of native. Any compatible alternative is within a second budget and hence in the group exclusion radii. For arbitrary data, first compare the inferred ranks to native, then add the observed discrepancy from native to one error budget before using R627. If the test fails there is no classification by this argument. Two compatible general models far from native need not have the same group. Finite detector data alone do not certify that the candidate spectrum lies in the prescribed windows. Extra low or aliased high modes, gain drift, uncontrolled kick ratios, clipping and missing detector traces are outside the result. These are external controls, with no claim about how to build them inside the model.

## Independent spectral and readout certificate

[chain.py](chain.py) uses the integer Krylov construction from R616, separately from R600's radical spectrum. Rational isolating intervals for the roots of the exact square-free minimal polynomial of 8M, followed by 224-bit Arb balls, enclose all frequencies. The script checks the nominal and derivative-nulling integer weights from R628 on all spectral columns and verifies exact zero sums. The largest leakage is below 10⁻¹². This conservative value is used for every row. For derivative-nulling weights it covers the first derivative columns as well. If an actual frequency differs by u, the leakage for a row w is at most

    δ(w) = 10⁻¹²(1+|u|) + u² Σₜ |wₜ| t³/6.

This follows by twice differentiating the integral representation of sin(ωt)/ω. Since Σₖ |Pₖ(i,o)|≤1 by Cauchy–Schwarz, splitting levels within a window does not multiply the bound. The estimated ramp is positive because β=N(δ₀+ε‖w₀‖₁)<1, where ε is the gain-normalized signal error. For the normalized row Bⱼ=N Pⱼ(i,o)/rⱼ, transitivity gives |Bⱼ|≤1. The bound for one model is

    N[δ₀ + δⱼ/rⱼ + ε max± ‖wⱼ/rⱼ ± w₀‖₁] / (1−β).

The joint sample error matters here. A separate triangle bound loses useful margin near 23 bits.

**Rank inference.** Before dividing by rank, the band/ramp ratio estimates N Pⱼ(i,o). Its maximum over detectors is exactly rⱼ in noise-free projector data. This follows from constant diagonal rⱼ/N, attainment at the source, and the projector Cauchy–Schwarz inequality. An upper bound for the unnormalized estimation error follows by replacing the unknown maximum by N,

    N[δⱼ + Nδ₀ + ε(‖wⱼ‖₁+N‖w₀‖₁)] / (1−β).

The largest error is below .087 at 23 bits and .044 at 24 bits. Round the observed maximum to the nearest integer before normalizing. This also works for a zero-rank cluster, in which case one abstains if that rank was expected to be positive.

## Clipping and nonlinear error

I checked the mean and mean-zero Duhamel bounds in R628. The nonlinear expansion is correct with ordinary unweighted Euclidean norms. The bound on the mean includes a factor 1/N because each surviving term is a sum of products. Orthogonal mean removal does not increase the Euclidean norm. Complex amplitudes are legitimate because the evolution is polynomial without conjugation. Bounded positions imply bounded acceleration and velocity through the sampled interval. The same proof works at displaced frequencies by the independently verified bounds m=.359, Λ=1 or 1.4.

For radius R=5×10⁻⁵, I tightened the mean and oscillatory bootstrap limits to C=1.2TR/N and Y=3.5R. The maximum closure ratios are .891 and .982, both strictly below one. Schwarz's lemma then bounds the largest baseline-subtracted detector output by (C+Y)·1.25²·3×10⁻⁶/R. This gives 23.60625 and 17.84625 in units of 10⁻⁶ for 125 and 625. There is headroom for both extreme codes. R628's original bootstrap covers α=1, but it cannot simply be reused at α=1.25. The new one covers both unknown factors.

The odd extrapolation weights 3/2,−3/5,1/10 cancel the first two even powers. With zⱼ=(1.25j×10⁻⁶/R)² the Cauchy tail is bounded by (C+Y)/R times ∏ zⱼ/(1−zⱼ), using the common sign of the remaining weighted moments. This is below 4.47×10⁻⁸. The raw error multiplies by (11×10⁶/6)/.75² after division by the effective gain αgᵢ. The effective gain itself cancels in each channel's ramp ratio. Both clipping and quantization therefore require bounded gains even though their exact values can be unknown. An arbitrary additive offset may cancel algebraically after sampling, but can cause clipping before sampling. The range guarantee is for baseline-subtracted analog input. The large vacuum value 1 cannot be digitized directly at this range.

## Independent audit of the R627 obstruction

[groups.py](groups.py) reconstructs the first and second bins by exact quartic and quadratic projection from the integer graph. It uses a different grid of 10⁷ with every rounded entry, trigonometric constant and Fourier summand checked against Arb balls. The checked computations do not import the R627 programs. Results agree.

* The rank-ten linear-character alternative fails the fifth-root test unless all five characters are faithful on their joint cyclic image. Testing a generator of its order-25 subgroup suffices. Conjugation and taking a suitable power let all exponents be 1 modulo five. The best rounded worst mismatch is .01003432, well above .002 after allowing for rounding.
* The five near-one elements at 625 form a subgroup by the unit-vector displacement triangle inequality. If faithful, the cyclic eigenline action and class-three bound used by R627 are valid. In the diagonal case the support argument forces 250 small overlaps, against 180 available. In the cyclic case the flat-vector quadratic sums have modulus 0, 1/√5 or 1. The full central-orbit check includes the center and forces an overlap near modulus .741612, outside the .0832 perturbation allowance. Thus the five elements are indeed the kernel.
* The recurrence scan finds 30 ordered starts, exactly the rotations of six signed patterns. Its tolerance .00525 exceeds (2+.619)·.002 plus grid error. The bins differ by more than .006, so each of the other three samples has only one possible matched bin once the start is fixed. In detail the predicted sample for each accepted start agrees with the designated bin to grid precision because the start is the rounded exact rotated pattern. The projection argument gives complex error ≤.002/cos(π/10), with room for the rounded inverse transforms inside T=.00212.
* I loosened the Parseval cutoff to 25T. The error in the five squared magnitudes is at most 10T+5T². The weighted adjacent products cost at most 10T+25T² using Σp=1. The sum fits even the original 24T budget. The independent search tried 6,087,500 assignments, leaving the same 30 candidates. The scaled product argument uses arbitrary-precision integers. All five moduli exceed .012 or equal it, and the product has positive real part greater than 100 times the absolute imaginary part. The phase discrepancy is less than .90, excluding a nontrivial fifth-root twist.
* For the second histogram, possible nontrivial H pair totals are 0,1,5,6. Zero repeats the isolated maximum. Total five requires at least five cosets oscillating around 6, while the values below 14 alone miss the recurrence by .062306 and only three sites exceed 14. In totals one and six a unique linear character detects H up to conjugacy. If it has order at least 25 a primitive order-25 value is available. In case six its kernel contains the derived subgroup, which intersects H trivially and maps onto the order-five quotient commutator. Thus the derived subgroup is itself central of order five and the nonlinear pair must detect it. The independently computed recurrence gaps are .0841278 for total one and .0329432 for total six. These exceed .02 and .02619 even after 100 units of grid slack. A character of order five instead splits H as required.

## Replay and implementation

Run `sh replay.sh` in this directory with uv. The proof checks use SymPy, python-flint and NumPy. chain.txt (`chain.txt`) gives complete margins and groups.txt (`groups.txt`) records the finite searches. [decode.py](decode.py) implements exact integer arithmetic for the derivative filter and rational output ratios. The signed ADC differences receive integer weights 45,−9,1 before filtering, a common multiple of the extrapolation coefficients divided by nominal magnitude. This avoids floating-point cancellation concerns in the implementation.

On R628's saved native 24-bit records, the 625-site unnormalized maxima are 10.0000591 and 16.0000296. Rounded ranks are 10 and 16. The normalized sorted discrepancies are .00001541 and .00001269. The saved 125 records give ranks 10 and 14. See decode.txt (`decode.txt`). Those records are numerical integration checks. The finite precision theorem uses the analytic trajectory bounds directly.
