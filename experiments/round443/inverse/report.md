# R443 | Can wave measurements predict nonlinear physics?

**Yes within a testable class of laws.** The complete linear response about one vacuum gives identical results for three different interactions in the twisted cell. Adding an independent test using signed backgrounds allows a homogeneous quartic law to be certified probabilistically, before the wave-mixing measurement. The conditional prediction passes a held-out phase and amplitude test. This is an observer with strong interventions and component-resolved acceleration readout. No passive one-detector reconstruction is implied.

## A sign test that turns an assumption into a measurement

Suppose the only local potential is a homogeneous real quartic V and the coordinates have canonical kinetic terms. Use a spatially uniform preparation. Normalize the known nonzero uniform vacuum to 1. Suppose every configuration of ±1 components is stationary.

* In each partial derivative, restrict the cubic polynomial to the sign cube. Products of distinct signs are orthogonal Walsh functions. Each coefficient of a product of three distinct signs must vanish separately. For any quartic monomial with at least three distinct indices there is a derivative leaving exactly three distinct indices. Hence all such monomials vanish.
* Among the remaining terms, Xᵢ³Xⱼ is the unique source of sign j in derivative i for i≠j. Thus its coefficient vanishes too. The only possibilities are Xᵢ⁴ and Xᵢ²Xⱼ².
* Write V=(X²)ᵀM(X²)/8 with symmetric M. At 1, stationarity gives M1=0 and the Hessian equals M. Therefore a fully measured linear operator and signed stationarity fix the entire law in this class. Conversely such an M gives stationarity at every sign.

A nonzero multilinear polynomial of degree at most d on signs is nonzero on at least 2⁻ᵈ of the cube. Freeze all but the variables of one maximal-degree monomial. Its coefficient survives and at least one assignment makes the polynomial nonzero. Thus any fixed offending quartic passes 128 independent sign tests with probability at most (7/8)^128 ≈ 3.8×10⁻⁸ when the full vector is read without noise. This bound does not certify an adaptively selected law or arbitrarily small terms under finite noise. The signs involve large displacements even if the final acceleration vanishes.

In the permuted 625-component experiment one random signed preparation gave acceleration RMS 0 under orig, 0.3302 under rev, 3.2761 under the added edge quartic. A harder perturbation, the product of four disjoint pair differences, evades all local tests through quadratic force order at 1. It was detected at 38/128 sign patterns against 40 expected. This last perturbation tests identifiability only, without a positivity assumption.

## Held-out tests

The simulator evaluates force by edge differences. The predictor uses a matrix inferred by symmetric probes and cancellation of the cubic bias. The simulator does not pass its graph or law to the predictor. The candidate list is known and the ordering randomized. This is a synthetic blind data interface, not an independent blinded research team. Labels for the dynamic readout are given explicitly.

| Law | RMS error of sign-even predictor at ε=1/64, three held-out 625-component profiles | Error exponent on halving |
|---|---:|---:|
| orig | 3.01–3.26 ×10⁻¹⁷ | roundoff |
| rev | 1.64–2.14 ×10⁻⁴ | 1.998–2.002 |
| orig plus fourth powers of edge differences | 1.63–2.16 ×10⁻⁵ | 3.000 |
| untwisted orig | 2.88–3.27 ×10⁻¹⁷ | roundoff |

Maximum difference of the three twisted Hessians was 1.53×10⁻¹⁴ or less. Residual scaling and graph connectivity identified all 12 cases. This classifies a short list after nonlinear measurements. Linear data alone cannot choose the interaction. The edge perturbation preserves graph permutations and global sign reversal but breaks independent sign symmetry.

For the wave test use X=1+εu+ε²v+…, u initially (1+0.5 cos(2πr/16)) cos(4πz/5+φ), v initially zero, all velocities zero. Predicted equations are

    ü = Δu − Mu
    v̈ = Δv − Mv − u(Mu) − M(u²)/2

with componentwise products. Compare ε²v to the part of X−1 even in ε, averaging over r and projecting by exp(2πiz/5) over counter z at x=1. The smooth spatial coordinate r is periodic. Only 25 independent cell components are required here because the y,w independent sector is invariant. Different sectors of the full 625 operator are exercised in the instantaneous test above.

| Law at t=2, ε=1/64, φ=0.43, h=1/8, dt=1/128 | Measured magnitude | Relative complex error vs orig prediction on its graph |
|---|---:|---:|
| orig | 4.461388×10⁻⁵ | 6.62×10⁻⁷ |
| rev | 2.43×10⁻¹⁵ | 1 |
| edge | 4.459261×10⁻⁵ | 4.77×10⁻⁴ |
| untwisted orig | 7.62×10⁻¹⁶ | zero predicted |

The orig signal divided by ε² exp(2iφ) was −0.18273844 with imaginary part below 3×10⁻¹¹ at positive phase. The negative phase gives the conjugate. The sign reversal in the readout matters because cubic terms also enter this counter channel. At ε=1/16,1/32,1/64 the relative complex errors in orig were 1.15×10⁻⁵, 2.69×10⁻⁶, 6.62×10⁻⁷. The edge modification gives the same leading quadratic signal and fails the cubic test. The untwisted cancellation relies on uniform x preparation.

The coarsest orig magnitude at ε=1/64 was 4.461712×10⁻⁵. Halving dt separately gave 4.461529×10⁻⁵, halving h separately gave 4.461635×10⁻⁵, halving both gave 4.461453×10⁻⁵. The fine-grid prediction and full simulation share the discretization, so their 6.62×10⁻⁷ discrepancy measures perturbation accuracy. It cannot be quoted as continuum accuracy.

## Reduced probe count

Here the observer is also told there are six unweighted neighbors and M=(6I−adjacency)/8. Knowing MA for a pattern A gives the sum of adjacent codes 6A−8MA. All tests retain full readout. Each pattern uses four preparations. 

* Random 128-bit patterns with 10⁻⁵ independent RMS acceleration noise yielded correct rounded sums but greedy decoding missed 1431–1471 directed edges of 3750. This strategy failed.
* Twelve noiseless patterns gave real and imaginary parts of the first six power sums of neighboring roots of unity. Newton identities and polynomial roots recovered every edge in 24 tests. Closely spaced roots can be ill-conditioned.
* Sixty patterns encode the first six powers of each sensor ID modulo prime 631 as ten signed bits each. Round the sum of bits after recoding to 0/1. Compute the six power sums modulo 631, then use Newton identities to recover the monic polynomial with neighbor IDs as roots. Evaluate at every ID. The division steps 1 through 6 are invertible. The prime here is a detector design choice, independent of the physical modulus. Maximum signed count error was 0.04878 with tolerance 1. All 8 permutations × 3 laws yielded all edges exactly at independent Gaussian RMS 10⁻⁵. The test contributes no noise guarantee for the large sign-flip experiment.

## Replay

Run `sh run.sh` in this directory with `PYTHON` pointing to Python with NumPy. See protocol.md, classification.txt, waves.csv, decoding.txt and prime.txt. Seeds 443–445. A lightweight CPU experiment only. The separated simulator and predictor implement dimensionless cell normalization, so the mean over components cancels between potential and kinetic terms.
