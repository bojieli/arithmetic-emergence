# R490. Ellipticity changes the internal mode of a collapsing cloud

An initially nonrotating Gaussian in orig concentrates even after opening the fivefold internal y direction. A small y perturbation grows, mainly through the **counter-neutral k_z=0 mode**. Circular motion preferentially excites the **k_z=±2 pair** and the y variation becomes macroscopic earlier. Neither kind of transfer destroys the concentration on the intervals observed. No claim of absolute stability follows.

## Test

This is the R481 W=100 unpinned, radially symmetric initial cloud evolving with all 125 fields in the w-independent sector. With u the positive lowest k_z=2 Harper mode of unit component RMS, take

    X−1 = a uₓ exp[−r²/(2W²)] cos(4πz/5)
    P   = η m a uₓ exp[−r²/(2W²)] sin(4πz/5)

with m=.41562694, and a matched to energy 18.242752486263 before adding the small transverse seed. The initial ellipticity η labels the ratio of velocity amplitude to m times position amplitude. It is not measured later or assumed constant. No preformed neutral field or uniform background pin is present. R481's strict zero-charge result was for y-independent standing waves. At η=0 a cosine y perturbation also preserves the simultaneous reflection x,z→−x,−z, which pairs contributions to both integrated counter sine charges with their negatives. The charges need not vanish separately at each x.

Perturb the field deviation by the factor 1+10⁻⁶cos(2πy/5), leaving momenta fixed. As in R470 the diagnostic D is the square root of the integral to r=100 of the cell-mean squared nearest-y difference in r(X−1), plus that in rP/.4, summed with weight h. It detects internal modulation and does not use a charge threshold. Fourier analysis of this perturbation uses the y=1 projection of those fields and decomposes it into k_z components. Each reported share is a ratio of integrals of squared norm. This decomposition omits y=2 content during saturation. A w run instead evolves the y-independent 125-slice, suppressing y degrees of freedom exactly.

The R470 nonlinear code uses the original forces, a fourth-order radial stencil, leapfrog h=1 dt=.1 at baseline, and a cubic absorber beginning at radius 600 with width 600 peak .08 as in R481. The outer ghost uses a zero derivative of r(X−1). Samples are every 10. Threshold times have that resolution. Slope diagnostics in analysis.txt are descriptive, with time-dependent backgrounds, never fitted as stationary lifetime or Floquet exponents.

## Results

Core concentration occurred first in every Gaussian launch. E50 passed 25% of initial energy at t=1000 or 1010. The subsequent y response separates strongly at equal initial energy. Final energy fractions average the 201 samples from t=48000 through 50000 inclusive. The native comparison ends at 20000. Its R466 preparation is centrally concentrated from the start, with a static tail and higher harmonics.

| η or control | peak D / initial D | first 100× | first 10000× | first D>1 | late E50/E₀ | late E100/E₀ |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 49.9 | — | — | — | .633 | .675 |
| .001 | 49.9 | — | — | — | .633 | .675 |
| .1 | 1087 | 39490 | — | — | .609 | .688 |
| .5 | 1.73×10⁶ | 19330 | 33720 | 45710 | .606 | .673 |
| 1 | 3.02×10⁶ | 16400 | 28350 | 38450 | .635 | .698 |
| native .394592 | 2.45×10⁶ | 5450 | 9970 | 13620 | .979 | .993 |

The rotating Gaussian reaches D>1 later than the equal-energy native solution. Its D peaks at 4.78. With half the seed it reaches D>1 at 40050 and peaks at 4.81. The early peaks in t=28000…30000 are proportional to the seed to 0.002%. The threshold delay of 1600 is of the size expected from amplification by a factor two over the measured local log slope ≈.0004. A definite late growth constant is not warranted. R470 at half dt finds the native threshold at 13724.

The unseeded η=0 run had identically zero y differences. Multiplying the seed by 1000 gave gain 49.79 instead of 49.90. All sampled η=0 launches have the same late mean E50/E₀ to four decimals. Perturbations in the second y mode and first w mode peak at 2.13 and 2.00 times their initial D. Their finite-time null results do not exclude later instabilities.

## Which direction grows?

With η=0 the fraction of y=1 power in k_z=0 is .0072 in the first 10000, .914 during 20000–30000 and .856 during 40000–50000. In the final 5000 alone it is .911. Above 99.8% of this late k_z=0 signal lies along the x-constant eigenvector, a mode of squared gap μ=(5−√5)/16 at y=1. It is counter-neutral and massive. It differs from the spatially uniform massless dilaton. At η=.1 the last 10000 yield .991 k_z=0 with .99998 of that in the lowest mode. At η=.5 and 1 the k_z=±2 pair instead carries .991 of y=1 power in the last 10000, with >.9999 of that pair in their lowest Harper modes.

The odd seed replaces the perturbation's cos(4πz/5) by sin(4πz/5) at η=0, leaving the unperturbed cloud unchanged. It grows at most 1.76-fold. The selection effect has an exact linear explanation. Let R reverse x,z simultaneously. R preserves the graph, the standing background and its Hessian. The sine perturbation is R-odd and cannot linearly reach the R-even neutral mode. For ψ=uₓcos(4πz/5), n=cos(2πy/5), p=nψ and X=1+Aψ, the even perturbation has

    ⟨n,H(X)p⟩/⟨n,n⟩ = A [μ + ⟨p,Mp⟩/⟨n,n⟩] = .315650408 A.

Here Mψ=μψ, Mn=μn and H(X)=diag(X) M diag(X)+diag(M X²)/2. The quadratic A² term vanishes by counter averaging. verify.py confirms the projection by finite differences and tests reflection commutation. The symmetry rule controls access to the channel, not its growth rate.

## Limit of the weak orientation theory

orient.py and parity.py extend the R482 projected weak calculation to coefficients for both rotating senses. Work on the 125-dimensional cell. In the positive temporal harmonic take a sum of the ±2 spatial counter multiplets with y=0 weights (1±η)/√[2(1+η²)]. Other x eigenstates are omitted. For complex amplitude a formed from these two and their y-shifted ground modes, b=|a|², g=a², define

    G=M+2μ, H=M/2+μ
    125 E₄ = bᵀ(M−G M⁺ G)b/2 + g†[M/4−H(M−4μ)⁻¹ H]g.

Identity matrices are implicit and M⁺ omits the massless mode. This is the adiabatic zero-radial-momentum expansion of R482 extended to both counter senses. The two independent phases in the ±2-only quartic follow from the fact that no nonzero signed sum of four such labels is a multiple of 5. For the two pure y=0 components a₊ and a₋ the coefficients of each |a±|⁴ are .445037 and of |a₊|²|a₋|² is −.644377. Subtract the two phase rates given by derivatives in squared amplitude, assigning their mean to the added k_z=0 mode so its pair coupling is time independent. Inspect the rotating-frame Hamiltonian linearization J Hessian/(2m). Its eigenvalues carry an additional positive radial overlap factor omitted here.

At η=1 this reproduces the R482 y=1 positive coefficient 2.24006. At η=0 the counter-neutral pair has positive coefficient .12988. The k_z=±2 subspace has positive coefficient .60764, but the cosine seed does not overlap it in this approximation. In fact the sine seed, which **does** overlap it, stayed small in the nonlinear experiment. At η=.1 the neutral subspace has only imaginary eigenvalues in this approximation, yet grows in the full experiment. These discrepancies rule out treating the weak result as an explanation of measured rates or even as a channel predictor here. The small denominator min|eig(M)−4μ|=.02243 is comparable to 4|μ−.405²|≈.035. sensitivity.py varies this denominator alone, finding sign changes in the qualitative stability verdict. This is a conditioning check. The radial profile, slowly varying background and radiation must be treated to derive predictive exponents.

## Convergence and timing limits

Independent spatial and time refinements to h=.5 or dt=.05 and a distant absorber at 1200 of width 1400 with peak .01 were run through t=20000. Rotate reaches 100× gain at 16400, 16390, 16400 and 16410 respectively for base, space, time and distance controls. In the common 18000–20000 window, excluding the right endpoint, the corresponding peak D values are .0006403, .0006402, .0006357 and .0006375. For η=0 they are 2.918, 2.918, 3.688 and 3.009 in units of 10⁻⁶. The standing neutral fraction in this transition window changes from .435 to .630 after halving dt. Its timing is less reliable than that of the circular instability. The mean E50 fraction across these four tests ranges from .60628 to .60657 for η=0 and .61641 to .61829 for η=1. No late threshold beyond t=20000 is mesh-converged by these tests.

From t=2000 to 50000, every tenth time unit sampled, E50/E₀ stays above .4739 for η=0 and .4352 for η=1. Changing η affects which channel amplifies more clearly than whether substantial energy remains localized. The equal-energy comparison does not hold angular momentum or initial potential fraction fixed. Only one cloud width and spatial symmetry class are tested.

## Direct neutral excitation

A second experiment injects the y=1 perturbation with the same initial envelope and x profile as above but constant in z. Its lowest uniform-x projection is nonzero. The initial seed coefficient is again 10⁻⁶. At η=0, h=1, dt=.1, D reaches 100 times its starting value at 20780. The same event at h=2 takes 20780 with dt=.1 and 21190 with dt=.2. This directly confirms a growing perturbation that the odd seed missed. It does not require an initially rotating source.

At the coarser h=2, dt=.2, by t=50000 D amplifies by 41986 with η=0, or 42007 on halving the seed. The last 2000 units of y=1 power are 97.6% counter neutral for η=0 and 98.8% for η=.1. Even with this neutral seed, the corresponding k_z=±2 fractions at η=.5 and 1 are 98.3% and 97.7%. Thus the qualitative channel change is insensitive to which of these two seeds is used.

The coarser run reached D>1 at t=62190 for η=0, 71130 with half the seed and 57760 for η=.1. At t=100000 their final E50 fractions averaged .602, .601 and .607, with E100 fractions .653, .653 and .664. The final neutral share of y=1 motion varied widely across runs after the disturbance grew large. These are not converged saturation times. Halving dt at h=2 moves the η=0 10000-fold threshold from t=42940 to 53690. Peak D is then .904 by t=75000, short of unity. At h=1, dt=.1 the 10000-fold threshold is also 53690, peak D is .914, and E50/E₀ averages .635 in the final 2000. The energy fraction never falls below .4739 after t=2000 in this refined test. The substantial growth, concentration and early 100-fold timing are stronger evidence than the exact late mode fractions.

For the η=0 direct run at h=2 and dt=.2, timing.py reruns the trajectory with stride 2 at radii 10,30,50. This resolves both the y=0 initial counter cosine projection and the x-uniform y=1 counter-neutral projection. Independent Hann-weighted fits to these signals in 2000-unit windows from t=10000 to 50000 show frequencies near .405 and relative phases between .975 and 1.005 radians (using the exp(+iωt) demodulator, displayed endpoints rounded). The ratio of fitted projection norms rises from 7.3×10⁻⁶ to .027. That ratio uses the actual cosine projection weights and is not an energy fraction. The phase later drifts to −.990 radians in the final window. The early phase relation supports coherent mixing. The finite frequency precision and lack of a periodic background preclude identifying a Floquet exponent from this test.

## Reproducibility

Use sh replay.sh with the R481 binary file for the native comparison on cloudml3. All Gaussian starts are generated independently in run.py. The .npz archives in data are lossless transcriptions of the ASCII traces. For local analysis alone run sh local.sh with the round408/clocks NumPy/SciPy environment or equivalent. The first seven columns are t, D within 100, D over the whole sphere, field norm, E50, E100 and E200. The next five columns are powers in the five counter sectors of the selected transverse mode, then five projections and five complex phases as in R470. The lowest-mode projectors in modes.h are valid for the y=1 runs only. Disregard the projection columns for w and y₂, neither of which was used for the lowest-mode comparisons. Stride 10 aliases the carrier. frequency.txt explicitly presumes the frequency lies between .35 and .45 and is exploratory only. The documented results use norm envelopes and energy integrals rather than fitted carrier frequencies. Data in analysis.txt are grouped in blocks of 10000. The numeric columns after slope give D maximum, mean energy fractions at 50/100/200, counter 0 and ±2 fractions, and respective lowest-state projections. A threshold time −1 means it was never exceeded.

## Propagation caution

dispersion.py checks the vacuum channel count near a representative .405 carrier. A vacuum eigenchannel of squared gap λ can propagate harmonic j on the radial mesh only if 0≤[2sin(jω dt/2)/dt]²−λ≤16/(3h²). At h=2 all tested fourth and fifth temporal harmonics fail that condition while h=1 permits them. Even when the lower harmonics agree on which channels are open, comparing exact late saturation, losses or frequencies across grids requires more than a core-energy check. The direct-neutral long coarse run tests mechanism and numerical sensitivity. It cannot determine continuum late flux.

timing.txt.gz stores the stride-2 diagnostic in compressed ASCII. Decompress it then run timescore.py for time-results.txt. Its header is inherited from the evolution code and should be ignored. The ten actual columns are t followed by (carrier cosine, neutral cosine, carrier sine) for each of r=10,30,50. The fitted frequencies are angular frequencies. late_summary.py reads the data archives and prints the direct-neutral comparisons.
