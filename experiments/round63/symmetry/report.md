# One evolution with a spatial phase reference

**A single trajectory suffices for a calibrated distributed detector whenever its projected signal is nonzero.** A full transverse CPU simulation recovered 285 of 285 products across five odd moduli at 20 ticks after the second write. The same projection returned zero before the first interaction. The algebra fixes the direction of the signal and leaves its strength undetermined.

## Exact identity

Let p≥3 be odd, θ=2π/p and ω=exp(iθ). The periods of (x,y,z) are (p,p²,p). X adds one to x and Y adds (1,x) to (y,z). Use a background uniform in these three coordinates. Supply B proportional to cos θ(z−by) and later A proportional to cos θ(ax+y/p). Background and write envelopes may vary with a fourth coordinate w. Define the raw joint reading at fixed w and time by

\[
S_{ab}(\ell)=\sum_{x,z}\cos(θz)U_{ab}(x,p\ell,z),\qquad
D_{ab}=p^{-1}\sum_{\ell=0}^{p-1}\omega^{-\ell}S_{ab}(\ell).
\]

No background or solo field is needed. A alone preserves uniformity in z. B alone preserves translation by p in y, which the second projection annihilates. The raw joint reading thus equals the connected one after these two projections.

Consider the permutation
\[
 T(x,y,z)=(x-b,y+pab,z-by).
\]
It is well-defined on the three periods, commutes with X and Y, and hence with their long steps. Composing the (a,0) initial data and writes with T gives exactly those of (a,b). The y ramp acquires +ab precisely where the x phase loses it. Pointwise nonlinear forces commute with this permutation. Induction through the two-level recurrence gives \(U_{ab}=U_{a0}\circ T\). On the sampled planes z is unchanged modulo p, x is merely permuted, and ℓ shifts by ab. Consequently

\[
 S_{ab}(\ell)=S_{a0}(\ell+ab),\qquad D_{ab}=\omega^{ab}D_{a0}.
\]

At b=0 simultaneous reflection (x,y,z)→(−x,−y,z) interchanges each X and Y step with its inverse and preserves both cosine writes. With symmetric stencils this makes the reference sequence even and \(D_{a0}\) real. The sign need not be constant. For nonzero D the residue is

\[
 \tfrac{p+1}{2}\operatorname{round}\left[\frac{p}{2π}\arg(D^2)\right]\pmod p.
\]

The factor inverts two for every odd modulus, including composite ones. For even p this sign-insensitive projection cannot distinguish residues separated by p/2. A spatial sum of squares over w retains the same phase and avoids cancellation of opposite real coefficients. The numerical study below uses one w-independent slice.

## CPU experiment and a strength prediction

Run `python3 run.py` here with Python 3 and a C++17 compiler. The stencil evolves all p⁴ sites per input using doubles and supplies raw complex readings to the Python scorer. No field is inferred from another input. The exact invariant sector uniform in w sets axial differences to zero. The other long steps are Xᵖ, which is the identity, and Yᵖ, which moves y by p while preserving z. With δ denoting centered second differences, the H=1 recurrence is

\[
 u_{n+1}=2u_n-u_{n-1}+.04\big[.25(δ_X+δ_Y)u_n+δ_{Y^p}u_n+f(u_n)\big],\qquad
 f(u)=u(.1\log\max(u^2,10^{-100})-1).
\]

Set both initial levels to one, add B of amplitude .01 to the current level at n=0 and A of amplitude .01 at n=2. A post-write tick is n−2 and Δt=.2. Use the same decoder for all inputs and abstain at |D|≤10⁻¹².

There is a useful prediction independent of phase covariance. With equal small write amplitude ε, the uniform values before the first two updates are q₀=1, q₁=.96, and q₂=2q₁−1+.04f(q₁). Put

\[
 g_j(x)=2+.04f'(q_j)+.02(\cos θx-1),\qquad G(x)=g_1(x)g_0(x)-1 .
\]
At b=0 the linear B response at n=2 is ε G(x)cos θz. Before this time it is independent of y, so the long Y step contributes zero and the short Y term gives the displayed cosine. At the first tick after A the only mixed term to quadratic order is the onsite second derivative. Projecting gives

\[
 D_{a0}=\epsilon^2\frac{.008}{q_2}\frac p4
 \sum_x G(x)\cos(θax)+O(\epsilon^3).
\]

G contains only frequencies 0,±1,±2. Higher residues therefore lack this order of response. The largest relative discrepancy on the predicted nonzero coefficients was 2.55% for p=3 and below 0.49% for each other modulus. For p=5, a=2 the prediction was 5.674×10⁻¹⁰ and the measurement 5.701×10⁻¹⁰. The expansion assumes a positive uniform background near these early ticks and does not apply to the blank.

|p|Correct at tick 1|Correct at tick 20|Nonzero products correct at tick 20|Minimum magnitude at tick 20|Correct at tick 20 with threshold 10⁻⁴|
|---:|---:|---:|---:|---:|---:|
|3|9/9|9/9|4/4|5.23×10⁻⁵|3|
|5|25/25|25/25|16/16|1.00×10⁻⁴|25|
|7|35/49|49/49|36/36|9.67×10⁻⁵|35|
|9|45/81|81/81|60/60|2.39×10⁻⁶|63|
|11|55/121|121/121|100/100|1.67×10⁻⁶|77|

Across the eight sampled times the maximum absolute residual against the real-reference phase identity was below 2.7×10⁻¹⁵. At tick 60 all 285 also passed the higher threshold. Magnitudes use unnormalized sums over x,z. A threshold sweep measures sensitivity to a cutoff only. For additive complex error, the distance from an ideal point to its nearest angular decision boundary is |D|sin(π/(2p)).

## Calibration and controls

At p=5 and tick 20 the blank with both initial levels zero and the variant dropping the long Y term each gave 25/25. Linearizing by deleting the logarithmic term or removing the y ramp produced 25 abstentions each. The flat graph gave five correct and twenty abstentions. For a nonzero a on that graph, x translation can absorb an increment p in y while leaving B untouched, eliminating this Fourier component.

* Adding one phase index to A shifts every answer to ab+1 without changing the ideal magnitude. It is exactly translation of the whole experiment by p in y. The test gave 0/25 against ab and 25/25 against ab+1.
* Reading at y=pℓ+1 gave 15/25. Using x=0 alone or dropping the ℓ=0 plane gave 9/25 each. Omitting a plane allows a constant solo contribution to leak into the Fourier coefficient. Even the linear control then scored 9/25, the number of zero products.
* Multiplying both writes by a Gaussian of width p in the minimum-image y coordinate yielded 9/25. Already at tick zero the minimum magnitude was 0.0746, evidence of failed background rejection. A large amplitude alone does not validate a product.

The spatial ramp and the synchronized comb of p detector planes provide the phase reference. One readout per pair requires p³ field samples and a lattice of p⁴ sites in this sector. The long Y step actually couples these planes. There is no need to insert the product in the source, and no independent phase scans are required. A common phase origin, a prescribed twisted graph, global preparation, and a collective Fourier measurement remain explicit resources. The test establishes neither a local autonomous observer nor longitudinal transport, storage, or guaranteed signal strength at arbitrary modulus.

In `results.json` each raw row contains a,b followed by four real-imaginary pairs for the full detector, one-site y offset, omitted plane and x=0 detector. The error column compares to the ideal twisted symmetry and is intended only for controls that preserve it. The numerical sweep is deterministic and exploratory.
