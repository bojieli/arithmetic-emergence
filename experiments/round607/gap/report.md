# R607 | Finite discrimination through one nonlinear port

**Twenty short experiments, with one scalar displacement read per experiment, suffice to reject every real symmetric Abelian translation-invariant isospectral candidate at both N=125 and 625.** This is conditional on exact preparation, inputs, timing, the native spectrum and the original force prescription. The sufficient absolute endpoint accuracy is 3×10⁻¹³. A variant using a clamp takes 18 observations and tolerates 9×10⁻¹⁰ absolute error in normalized force. Both require strong local displacements. Neither proves a practical small-impulse threshold for R601.

I first tried to bound R601's harmonic observables directly. For each pair of nonzero bands I fixed one nonzero native triple's candidate count to an admissible even integer, allowed the remaining mass to be distributed continuously and checked the best fit. No single-tone interval or distinct-pair two-tone convex hull rejected all counts for that entry. These are floating exploratory relaxations (search.py and hull.py). The following method instead uses the much larger nonlinear response away from the vacuum.

## A graph inequality independent of the frequency assignment

Write D=4 or 6, d=D/8, W=D I−8M. The unit vacuum requires M1=0. Transitivity and the spectrum fix the diagonal of M to d, the squared norm of the off-diagonal row w of W to D and the normalized fourth trace p of W to 28 or 82. These follow by counting native walks, or direct matrix multiplication on the integer graph. In particular p=D(3D−3)−8. For an Abelian candidate the entries w are paired under inversion because the group has odd order, giving |wⱼ|≤√3.

For every such candidate

    B = Σ wⱼ²(wⱼ−1)² ≥ .001.

Indeed round the entries to the nearer 0 or 1, with translation-invariant ties, to obtain adjacency A. If B<.001 the row error δ in Euclidean norm is ≤2√B<.064. Each individual error is then below .064, so the distance to the other value is at least .936. Thus δ≤√B/.936<.034. Since |√deg(A)−√D|≤δ the integer degree equals D. The normalized fourth trace of A counts length-four closed walks per vertex. There are D(2D−1) backtracking walks plus at least D(D−2) nonbacktracking commutators from ordered pairs of distinct, non-opposite steps. Hence it is ≥p+8. Both operator norms are ≤D, using the supplied spectrum for W. The normalized Frobenius norm of A²−W² is therefore ≤2Dδ, contradicting √(p+8)−√p>2D·.034. The native row has B=0. Signed, dense Abelian alternatives are included.

## Open-loop protocol

Start each run at rest with X=1 except X₀=x=√(1+2z/s). Apply the constant force F=xdz/s to site 0 for time √s, using the dynamics X''=−X M(X²)/2+F e₀ with pointwise products. Record just X₀ at the endpoint. Use z=2,4 and the following values of 100000s for both.

    1200 1165 1065 913 725 525 338 185 85 50

Define the measured η=(X₀−x)/(sx). For each z take its interpolation value at s=0 using the weights cᵢ=∏ⱼ≠ᵢ sⱼ/(sⱼ−sᵢ). Denote 32 times this value by Y(z). Use

    gₖ(z) = (z/2)ᵏ Σₗ≥₀ (−3dz)ˡ / (2k+2l+2)!
    G(z,w) = Σₖ≥₁ gₖ(z) wᵏ⁻¹
    α = ∂w G(4,1) / ∂w G(2,1)
    J(w) = G(4,w)−αG(2,w)
    score = Y(4)−αY(2)−D J(1).

Scores below 3×10⁻⁸ select native, higher scores select Abelian within this binary hypothesis test. α≈3.94131128513418 or 3.84652699457178 for 125 or 625. Both sizes use the same nodes. The largest x is √16001 and the largest drive is about 759,000. The precision bound assumes the nominal inputs exactly, including the initial displacement. It excludes ordinary actuator calibration uncertainty.

## Why one detector suffices

Set τ=t/√s, X₀=x(1+sη), X_hidden=1+y, m=M[1:,0]=−w/8, H=M[1:,1:], P=y+y²/2, L=mᵀP. With zero initial data and dots denoting τ derivatives the exact equations become

    ÿ = −(1+y)[m(z+(z+s/2)(2sη+s²η²))+s H P]
    η̈+3dzη = −(1+sη)L−d[sη+(z+s/2)(3sη²+s²η³)].

At s=0 the hidden entries are independent, 1+yⱼ=cosh(τ√(zwⱼ/8)), understood by power series for either sign. Thus −32L=Σ wⱼ[cosh(τ√(zwⱼ/2))−1]. The oscillator equation for η filters each monomial τ²ᵏ with the kernel sin(√(3dz)(1−τ))/√(3dz), giving exactly

    32η(1;0,z) = Σ wⱼ² G(z,wⱼ).

The choice of α makes J′(1)=0. On |w|≤1.733 the rational estimates in open_cert.py give J″>.00012. Specifically the k=3 term contributes 2(g₃(4)−αg₃(2)), and all k≥4 together cost at most Σ(k−1)(k−2)1.733ᵏ⁻³ 2ᵏ/(2k+2)!. The coefficients gₖ(4)−αgₖ(2) are positive there by the first two alternating terms. All series tails used in the code after k=11 have successive absolute ratio below .01. Thus the ideal score is zero for native and ≥.00006 B≥6×10⁻⁸ for every allowed alternative.

## Uniform finite-time error certificate

On complex |s|≤.06 the trajectory stays within ‖y‖₂≤R=1.1 and |η|≤1 until τ=1. To verify this, move z m y to the left in the hidden equation and use its diagonal oscillator Green function. The time integral of the absolute kernel is bounded by (cosh√h−1)/h<.54 with h=4·1.733/8. The scalar η oscillator has integral ≤1/2. Use ‖H‖≤1.5, ‖m‖≤2.45/8 and ‖P‖≤R+R²/2. The resulting bounds for y and η at any prospective first exit are 1.009 and .577 respectively (U,V in open_cert.py). Polynomial ODE dependence therefore gives an analytic continuation throughout this disk. No physical complex drives are required.

Cauchy's interpolation remainder at zero for any function bounded by one there is ≤∏ sᵢ/(.06−sᵢ). Multiplying by 32(1+α) bounds total interpolation error by 1.12×10⁻⁹. Worst-case amplification of independent or adversarial η errors is ≤3287 by the absolute sum of the interpolation weights. An endpoint error ≤3×10⁻¹³ gives |Δη|≤8×10⁻¹² since sx≥√(.002). Together these consume less than the half-gap. The certificate uses exact rational inequalities. The score can be evaluated with the series to higher precision as needed.

## Clamp option

Instead hold X₀=x throughout and measure the final holding force divided by x, subtracting dz/s to get L. Use the nine values of 10000s below at both z=2 and 4.

    280 270 240 197 145 93 50 20 10

Here Y=−32Σ cᵢ Lᵢ, gₖ(z)=(z/2)ᵏ/(2k)! and α≈4.27033867125925. The hidden equation uses η=0. The same argument gives disk radius .13 with ‖y‖≤1.1, |32L|<17. The corresponding curvature exceeds .007, ideal gap ≥3.5×10⁻⁶, interpolation error <1.23×10⁻⁸ and normalized force noise gain <1805. Threshold 1.75×10⁻⁶ works even with deterministic 9×10⁻¹⁰ absolute errors on F/x. The maximum F/x is approximately 3000. This version needs a reaction measurement or calibrated feedback.

## Replay and numerical controls

From this directory run `sh replay.sh` with NumPy and SciPy. The certificates separately run in standard Python via `python3 open_cert.py`. The graph and explicit Abelian comparator come from R600. The scripts use only CPU. Raw input and scalar output values are in open.csv and runs.csv.

| N | Open native, direct ODE | Open explicit Abelian | Clamp native, tighter tolerance | Clamp explicit Abelian |
|---|---:|---:|---:|---:|
| 125 | −5.46×10⁻¹⁰ | .000320194 | 1.35×10⁻¹¹ | .01884743 |
| 625 | 3.83×10⁻¹⁰ | .000312822 | −1.64×10⁻¹¹ | .01884743 |

The direct displacement ODE and the rescaled open-loop system agree to 1.43×10⁻¹³ in raw endpoint position. Running both caught a missing local restoring term during development. The analytic bound is independent of these solver checks. The explicit comparator has B≈3.313, much larger than the guaranteed minimum. These experiments test whether the original force exposes a non-Abelian graph under trusted controls. They cannot identify a unique graph, exclude arbitrary nonlinear alternatives, or establish that such an actuator can be constructed internally.
