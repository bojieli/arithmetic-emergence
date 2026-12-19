# Spectrum, completeness and accuracy

## Space and time

Let L be the positive weighted difference operator and λ its eigenvalue. A site contains five real counter values. The shift along Y by one at X=x advances the counter by qx modulo five. Use q=1 by default. Retain all sign conjugacies. The carrier alternates on both signs of every odd-length bond, so its spatial eigenvalue is C = 12(1+κ₀). Its four amplitudes U₀,U₁,−U₁,−U₀ are followed by their negatives. The logarithmic force is F(u)=u[−1+.2 log|u|]. F′ is even and thus four-periodic on the checker.

At the [exact marginal tuning](../../round110/axes/methods.md) write η = 1+.04F′(U₀), x = 1+η−.04λ and y = 1+1/η−.04λ. The four transfer matrices with first entries x,y,y,x and other entries −1,1,0 have product trace

    D(λ) = 2 + x²y² − (x+y)²,
    ω = arccos[D(λ)/2]/.8,   H = ω/ε,
    A = (ω²)′(0) = −D′(0)/.64.

To avoid cancellation, [spectrum.py](spectrum.py) sets u = 1−D/2 = t(M−2−t)[2M−(M+2)t+t²]/2 with t=.04λ and M=2+η+1/η, then uses θ=2 arcsin √(u/2). η and κ₀ are rounded separately in this calculation, with the exact marginal trace relation enforced. [equal.py](equal.py) independently solves the threshold equations to high precision. Carrying a fixed decimal detuning to arbitrarily small ε would define a different family.

Over 0≤λ≤C, xy>2 and x+y>0, so D′=−.08(x+y)(xy−2)<0. The minimum D(C) is above −2 by about .00019457. Therefore four-tick sampling gives a unique positive frequency between zero and π/.8. Eight-tick sampling identifies ω with π/.8−ω. Near λ=C the resulting apparent frequency has a lower bound (π/.8−ω(C))/ε. Thus bounded macroscopic frequencies must have λ=O(ε²) as ε tends to zero. The two frequency signs of a real wave do not add independent second-order fields.

## Folding in space

A wave on the infinite lattice is a five-periodic cell vector times exp(ik⋅x), with k in the reduced zone [−π/5,π/5)³. Use k=.2εp. Fifth hops give the scalar

    W Σᵢ 4 sin²(5kᵢ/2).

This term is nonnegative. The short-hop contribution Kℓ(k) is also nonnegative. Hence λ=O(ε²) forces k=O(ε) within this zone. This excludes other finite-frequency spatial branches. At ε=0 taken before rescaling, the fast components would be disconnected. Keeping K/ε² fixed retains their coupling in rescaled time.

For a neutral component take nᵢ=0,±1,±2 and ℓ(k)=Σᵢ 4 sin²[(kᵢ+2πnᵢ/5)/2]. At k=0 a pair (i,j) has multiplicity 3! 2^(i+j)/[i! j! (3−i−j)!]. For nonzero counter harmonic r and nonzero q take the five-site matrix with diagonal 2 cos(2πrq x/5+kᵧ) and cyclic neighbors exp(±ikₓ). The five choices of Y harmonic simply translate the X origin. The [characteristic equation](../../round110/axes/methods.md) for its eigenvalues t is

    t⁵ − 10t³ + [15−10 cos(2πrq/5)]t = 2 cos(5kₓ)+2 cos(5kᵧ).

The axial harmonic j then gives ℓ(k)=4−t+4 sin²[(k_w+2πj/5)/2]. The two signs of the counter and five translations yield ten components per axial index per transverse root. Complex conjugate pairs represent two independent real amplitudes. At fixed cell momentum this is a count of eigenvectors including multiplicity. In a real field the opposite cell momenta are related by conjugation. There are 625 real second-order field coordinates per cell.

At k=0 the roots t=(3−√5)/2 for r=1 and t=(3+√5)/2 for r=2 follow by using t²=3t−1 in the polynomial. They give 4−t=b,a respectively. The six resulting families have exactly the neutral levels specified in the [report](report.md). To exclude further coincidences the code brackets all five simple real roots separately for each sector, using rational signs at endpoints and rational bounds on √5. It constructs disjoint enclosures for the 34 merged levels and checks the exact total multiplicity. The Hermitian solver supplied the centers of candidate brackets only.

## Macroscopic predictions

For each fixed p the limiting λ/ε² is κ₀ℓ(0)+(1+κ₀)|p|² because 5h=1. The finite-dimensional fast mass matrix is Aκ₀ times the unit short-hop Laplacian on the 625-component periodic cell. All modes have a common scalar coefficient A(1+κ₀) for the continuum spatial Laplacian. This is the limiting linear dispersion, without a result about finite amplitudes, arbitrary growing momentum, or an interacting continuum theory.

The physical group velocity is h ω′(λ) ∇ₖ λ. The transverse derivatives use implicit differentiation of the characteristic polynomial. The root derivative with respect to kᵢ is −10 sin(5kᵢ) divided by the derivative of its left side. The axial short-hop derivative is 2 sin(k_w+2πj/5). Therefore a nonzero fast axial harmonic generally produces an O(ε) correction. The neutral fast harmonics can produce similar corrections in any direction. The smooth neutral and all charged j=0 components have no linear correction. Degeneracies at zero momentum are kept as separate labeled branches. Taking sorted eigenvalues instead could turn smooth crossings into artificial cusps.

For each sample the numerical residuals compare H² with E₀ = m²+c²|p|², and the full velocity vector with c²p/√E₀. The energy residual is |H²/E₀−1|, the velocity residual is Euclidean distance divided by c, and the transverse residual is |v−p(v⋅p)/|p|²|/c. The scan uses all 125 neutral labels plus 50 charged labels each repeated ten times. A full coordinate calculation builds the Hermitian 625×625 matrix using the counter shift on actual edges, with Bloch factors on all displacements. At three twists and four scale and momentum settings its sorted eigenvalues agreed with the cell formula to 2.23 × 10⁻¹⁴ absolute or better.

For a uniform spatial launch in a fixed counter harmonic the transverse projection is |Σᵢ aᵢ|²/5 for a normalized eigenvector a. The two odd eigenvectors under x→−x have zero overlap. A real charged launch also includes its conjugate. A neutral cosine at fast W harmonic one has two opposite Fourier components, both with ℓ=a, and has zero projection onto the uniform spatial average. A matched cosine receiver reads it. The counter-independent component must be measured separately from a charged Fourier component.

## Matched clocks

A weak uniform mean takes four values Φgₙ with g=(1,η,η,1)×2/(1+η). At first order in Φ the on-site derivative mixes the λ eigenmode with its checker partner C−λ. This mixing has no diagonal effect on a simple isolated eigenphase. The R114 charged stiffness changes to [1−2γ b(Φgₙ)]λ. Neutral stiffness is unchanged. After four ticks one must reverse the partner sign, so the isolated condition is D(λ)+D(C−λ) ≠ 0. Its zero at λ≈.0003057093 follows by bisection. Uniqueness for the relevant interval follows from the derivative bounds in [R110](../../round110/axes/methods.md).

Differentiation gives the charged response

    −∂Φ H/(γH) = 2λm₁/(θ sin θ),
    m₁ = .04[xy(g₀y+g₁x)−2(x+y)],    θ=.8ω.

In the neutral sector the response vanishes. [equal.py](equal.py) propagates the full coupled four-dimensional map at both signs of the prescribed Φ, including the exact saturation and both parity derivatives F′ evaluated at Uₙ±Φgₙ. For its symplectic transfer M after partner reversal, the two trace roots are tr(M)/2 ± √[(tr(M²)+4)/2−tr(M)²/4]. It follows the one nearest D(λ). With 64 decimal digits and Φ=10⁻⁵ ε² the largest absolute deviation from the charged derivative was 5.01 × 10⁻¹¹, falling to 1.26 × 10⁻¹¹ at half amplitude. At γ=0 the same system describes the neutral response and returned zero odd difference. The test prescribes the first-order background shape. Finite-mean nonlinear backreaction is outside this derivative test.

## Reproduction

Run sh replay.sh using Python 3 with a system LAPACK exposing the LP64 zheev_ interface. [eig.py](eig.py) calls the library through ctypes, using real and imaginary double pairs for complex entries. The replay checks the primary and matched-clock protocols, reruns both scripts and verifies spectrum.json (`spectrum.json`) and equal.json (`equal.json`). Byte equality can vary across math libraries. The hashes attest to local file consistency without providing a third-party timestamp.
