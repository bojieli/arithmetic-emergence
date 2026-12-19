# Why a change of twenty sites can alter the gain by three orders of magnitude

The alternating carrier is periodic at exact tuning. A small launch error makes its amplitude oscillate slowly. This changes the coefficient experienced by a weak spatial perturbation. A wave near half that slow frequency can grow through parametric resonance.

## Calculation before measuring gain

Use the recurrence in [the long-wave study](../infrared/report.md). Let M(λ) be the product of its eight two-by-two tangent step matrices over the tuned orbit, advancing the current and previous amplitudes. Each step has first row (2+h²(0.2 log|U|−0.8−λ), −1), second row (1,0) and determinant one. Write θ(λ) = arccos(trace M(λ)/2). The amplitude perturbation itself follows λ = 15. The target phase per eight ticks is θ(15)/2 = 0.01349258578 radians. Inverting the trace gives λ = 0.00007350698. The nearest allowed period divisible by ten for a single cycle is 3680.

For each M use the eigenbasis with columns (z,1) and (conjugate z,1) at positive and negative phase. The positive-mode coordinate of (x,y) is (x−conjugate(z)y)/(z−conjugate(z)). Decompose the carrier perturbation (A,A) into those coordinates. Evolve twice its positive-frequency part through eight steps to get a complex sequence w. Its real part gives the carrier derivative in the initial block. Each subsequent block multiplies w by exp(iθ(15)) to linear order.

Differentiate the spatial transfer matrix along w. Only the upper left element of each step changes, by 0.2 h² w/U. Project the derivative acting on the negative spatial eigenvector onto the positive one. Half its magnitude is 9.167269 per block per unit fractional amplitude. The factor one half comes from taking the real part. Near twice the spatial phase, this term accumulates coherently. Rotating out the fast phase and retaining this resonant term gives a two-mode generator with diagonal entries ±iδ and conjugate off-diagonal entries of magnitude g, where δ = θ(λ)−θ(15)/2 and g = 9.167269 |ε|.

The generator squares to (g²−δ²)I. With s² = g²−δ², the predicted log maximum gain over m blocks is asinh(|g sinh(ms)/s|). This follows because the determinant-one evolution in conjugate coordinates has largest singular value equal to the sum of the absolute diagonal and off-diagonal entries. It is a first-order averaging approximation at times of order 1/|ε|. It is not an exact infinite-time stability theorem.

## Two prospective checks

We evolved the exact tangent equation on the detuned nonlinear carrier for approximately eight predicted growth times. At scaled offsets 0, ±0.5 and ±1.5, the largest absolute error in log gain divided by eight across both detuning signs was 5.16%, 1.73%, 0.596% and 0.179% at 100, 30, 10 and 3 parts per million. The two smallest passed the prespecified 5% criterion. The 100 ppm result exceeds that tolerance. These measurements use optimal phase-space gain, which need not equal the amplitude produced by a particular launch.

We then used the full nonlinear reduction with a 10⁻⁶ sine on both slices. At three parts per million, 2,327,120 ticks gave peak sine amplification of 1,146 and 1,625 for positive and negative offsets at period 3680. At 3660 the corresponding values were 1.003 and 1.414. At 3680 with exact tuning the gain was 1.0035. All 13 predictions for the physical sine agreed to within 0.41% relative. This is an unforced perturbation with identically zero spatial mean. It tests sensitivity of this particular discrete orbit, independently of the point-source profile.

A volume test should therefore specify the allowed wave numbers and duration. Increasing N can admit or miss a narrow band. In particular the first mode of a 7360-site box differs from that at 3680, but its second mode exactly recovers the same wavelength. The result does not imply that every long wavelength grows.

Run theory.py, run.py and nonlinear.py using Python 3. The last uses the C++17 integrator from the sibling infrared folder. See [phase-space predictions](protocol.md) and [physical amplitude predictions](nonlinear.md).
