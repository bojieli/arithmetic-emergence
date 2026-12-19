# Why a cyclic counter can mimic a continuous conservation law

Under a weak-field hierarchy, n labels suppress the absolute rate of change of a particular angular quantity to order n for odd n. For five labels that means fifth order in the wave amplitude. The proof uses cyclic translation symmetry. The multiplication loop is unnecessary, and a large second harmonic weakens the protection.

## Define the observable before measuring the power

The [microscopic law](../../round365/cone/report.md) with the [R366 kinetic extension](../../round366/binding/report.md) has c(q)=exp(tanh q+½ tanh²q). Write Q=∫₀ᑫ du/c(u) and P=c(q)p. This transformation preserves the canonical form since dQ∧dP=dq∧dp. It turns the kinetic term into P²/2. For odd n let Qᵣ and Pᵣ be Fourier coefficients around the label, dividing the forward sum by n and using exp(−2πirz/n). Take signed representatives from −(n−1)/2 through +(n−1)/2. At each positive r define

    Jᵣ = 2 Im ⟨Qᵣ conj(Pᵣ)⟩,     J = Σ r Jᵣ.

Here brackets average over spatial sites. With the symplectic form averaged over all sites and labels, J generates rotation of each Fourier amplitude by exp(−irθ). The kinetic term is invariant. The potential need only be invariant at θ=2π/n. The instantaneous rate, called torque here, follows by substituting P′=−c(q)∂V/∂q and Q′=P in the definition. J is signed and can vanish for standing waves. It is not energy, positive occupation, or an exactly conserved number.

## Why the order follows from label arithmetic

Expand the analytic energy at the zero field on a finite periodic graph. Every monomial has a signed index sum S divisible by n because cyclic relabeling leaves the energy unchanged. Continuous rotation multiplies it by exp(−iSθ). Terms with S=0 drop out of the derivative. Every remaining term has |S|≥n. If each component of index r≠0 is O(a^|r|), the term is O(a^Σ|r|) and Σ|r|≥|S|≥n. Neutral fields can be included locally within the analytic domain. Thus dJ/dt=O(aⁿ).

For pure first-harmonic initial data, analyticity of the finite-dimensional flow at any fixed time and cyclic covariance preserve this order hierarchy. A product of j unit characters cannot reach a signed representative with |r|>j. A second harmonic supplied at order a² also obeys this counting. No uniform bound on the constants over a binding time growing with packet size follows from this proof.

For five labels, the combination 1+1−2=0 transfers between J₁ and J₂ at fourth order under that hierarchy. The weighted J cancels it. The combination 1+2+2=5 survives the derivative. If the second harmonic is itself O(a), this last product is already cubic. For an initial J proportional to a² one expects relative changes at fixed duration of order a³ or smaller in the hierarchical case. That prediction requires a nonvanishing leading J.

## Tests on cloudml

The [primary protocol](protocol.md) used all degrees of freedom of a periodic 10×5×4×5 system. We computed Hamiltonian derivatives with sparse graph operators and also evolved q,P with an adaptive eighth-order integrator through t=1.5. We reconstructed Q by ten-point quadrature. This time test uses the same graph force as the derivative; it checks scaling through evolution, not an independent implementation. Trials use ten deterministic seeds and five amplitudes with the same patterns at each scale. Slopes use the ratio of median absolute measurements at .01 and .005.

| Preparation | J₁ rate | J rate | J₁ change | J change |
|---|---:|---:|---:|---:|
| Second harmonic O(a²) | 3.988 | 4.990 | 4.002 | 4.995 |
| Second harmonic O(a) | 3.001 | 2.995 | 3.037 | 2.973 |

All median slopes met the specified tolerance. Individual slopes varied, including 3.14–4.01 for the first row's J₁ rate and 2.94–3.58 for the second row's J change. The raw rows in order1.txt and order2.txt are seed-major with descending amplitude, then the four signed observables in table order.

## Did the multiplication loop cause it?

The [follow-up](odd.md) changed the label count and retained the same numerical stencil. In the first sweep the slopes at .08 to .04 with the multiplication loop were 2.982, 4.578, 6.371 and 8.207 for 3,5,7,9. The last three missed the .4 tolerance. With the loop removed the results were 2.988, 4.555, 6.155 and 8.196. The same amplitudes multiply unbounded Gaussian patterns, so peak fields vary with the sample.

We then divided each pattern by its maximum absolute entry and halved the peak from .10 to .05. The slopes were 2.992, 4.945, 6.946 and 8.910 with the loop and 2.980, 4.942, 6.905 and 8.894 without. The smaller .025 endpoint is reported separately and can approach floating-point cancellation. These supplemental results support the asymptotic prediction without replacing the original failures. Nine is composite. Nothing here distinguishes primes.

This explains a suppression mechanism, not the measured numerical size of a long-time charge deficit. Damping, boundary flux, choice of canonical coordinates and strong harmonics all matter for that comparison. Reproduction uses bash remote.sh. See primary output (`results.txt`), counter sizes (`odd.txt`), bounded fields (`bounded.txt`).

## Removing the relevant symmetry

The [label control](break.md) multiplies the squared-gradient term by exp[γ(z) tanh q]. Set γ=0 for the original, γ=1 for a symmetric modification and γ=cos(2πz/5) for explicit breaking. The extra multiplier first changes the energy at cubic order, preserving all free waves. In the primary hierarchical ensemble the combined median torque exponents were 4.990, 5.027 and 3.005 respectively. A fourth-order finite difference of potential energy under continuous rotation of Q agreed with the analytic torque within 1.1 × 10⁻¹⁵ absolute at the largest amplitude. See results (`control.txt`).

The algebraic distinction is testable. Changing the multiplication loop retained the power in the weak limit, whereas making the interaction depend on the absolute counter label changed it. This supplies evidence for cyclic covariance as the relevant cause. It does not establish a unique type of nonlinearity.
