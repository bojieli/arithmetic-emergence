# Affine force eliminates one resonance and forces eventual exit in a closed finite box

The old low-frequency instability is absent on every four-tick periodic neutral background, including spatially varying ones. Periodically applied external forces can create other instabilities. An independent obstruction applies to a finite system left to itself. **At exact critical tuning every nonzero charged trajectory eventually leaves the unit affine region**, regardless of the initial mean or velocity. The theorem gives no evolution law beyond that boundary. It also gives no volume-independent lifetime for a localized source.

## Equations

Use the R118/field potential, R119 affine patch, h=.2, γ=.001, C=12(1+κ₀), unit edge weight κ₀ε² and fifth edge weight 1+κ₀−κ₀ε². Take ε>0 with positive weights and the connected periodic bipartite graph. L is its positive Laplacian. The carrier is σU where σ flips on every link and U=(A,B,−B,−A,−A,−B,B,A). In the unit tube the deviation d has a spatially constant on-site slope aₙ=.2 log|Uₙ|−.8. Let P average over the five counters and write Q=I−P, T=I−L/C, D=Q+TP. The definitions below use normalized spatial averages ⟨·⟩.

    w=Qd,  S=TPd,  v=Dd=w+S,  b(s)=s/√(ε²+s²)
    Mᵢ(v)=½ Σⱼ cᵢⱼ(vᵢ−vⱼ)²
    (L_b v)ᵢ=Σⱼ cᵢⱼ(b(Sᵢ)+b(Sⱼ))(vᵢ−vⱼ)
    δ²dₙ/h² = aₙdₙ − Ldₙ + γ[TP(b′(S)M(v))+D L_b v].

Here δ² is the centered second difference. The checker is killed by T. The interaction terms are the two derivatives of the same potential −γΣᵢb(Sᵢ)Mᵢ(v). At exact tuning η=1+h²a₀ and 1+h²a₁=1/η. Then

    g=2(1,η,η,1)/(1+η),    δ²gₙ/h²=aₙgₙ.

Every homogeneous deviation mg inside the tube is a free solution. There is no linear correction from a varying on-site slope inside this patch.

## Charged stability under every four-tick neutral profile

Projecting onto Q gives an exact equation linear in w for any specified neutral history. P annihilates the charged contribution from the derivative of b, and L_b preserves each counter sector. The effective spatial operator satisfies

    Kₙ=L−γ L_b,      .998 L ≤ Kₙ ≤ 1.002 L.

Take a finite charged subspace of dimension N, with no zero spatial mode. For a four-tick periodic neutral profile define H(θ)=−δ²/h²+aₙ on four temporal samples with phase e^(iθ) across the ends. Its lowest periodic eigenvalue is zero with vector g. Its next periodic eigenvalue is at least 50−max|aₙ|. At θ=π the lowest eigenvalue is 14.5826143119659. One can obtain this number from

    x=1+η−h²λ,   y=1+1/η−h²λ,    tr₄(λ)=(xy)²−(x+y)²+2.

The first root of tr₄=−2 is the lowest antiperiodic eigenvalue. It is bracketed between C and 14.59, where the trace decreases through −2. On [0,14.59] its derivative has sign −sign((x+y)(xy−2)), negative throughout. The margin over 1.002 C is .04669319275.

At θ=0 the Hermitian space-time operator H(θ)⊗I−diag(Kₙ) is negative definite on g⊗space, positive definite on its orthogonal complement as a restricted quadratic form, and has exactly N negative eigenvalues. At π it is positive definite. Continuity requires at least N zero crossings in (0,π), counting kernel dimensions. Each independent null vector gives independent initial data of a four-tick transfer eigenvector with eigenvalue e^(iθ). Complex conjugates supply another N. These 2N vectors exhaust the transfer dimension. All multipliers therefore have unit modulus and no Jordan block. No assumption of simultaneous spatial diagonalization is needed.

For homogeneous backgrounds εΦg the two partner traces use λ and C−λ with λ multiplied independently each tick by 1−2γ b(εΦgₙ). The folded discriminant is the square of half their sum. The checker mixing responsible for R118's negative discriminant is identically zero. All 24 earlier new-law peaks, including 20 accessible to charged waves, are stable in results.json (`results.json`). The comparison uses the same means. The old law required a homogeneous holding force.

## Longer temporal periods provide counterexamples under applied forcing

An externally imposed neutral deviation dₙ can always be maintained by adding the residual of the displayed recurrence as a fixed neutral force. The force does not respond to a charged perturbation. The following is a test of sensitivity to that prescribed history.

* For Sₙ=εΦ cos(2πmn/900), ε=1/64, tune the vacuum four-tick trace to 2 cos(4πm/900). This places the drive at twice the oscillation frequency. For m=1 and 224 the spatial eigenvalues are .00030461429 and 14.50679880. Both lie on continuous charged axial bands. The full 900-step product gives growth per tick 1.739×10⁻⁷ and 4.351×10⁻⁵ respectively at |Φ|=.1. With |Φ|=.01 the rates are 1.745×10⁻⁸ and 4.367×10⁻⁶. Both signs agree. Zero amplitude and raising the drive by one harmonic give zero growth. These are band calculations. Exact finite axial commensurability was not imposed.
* For S=εΦ(−1)^j cos(2πmn/P) along axial coordinate j, take neutral displacement 1.5S since its spatial eigenvalue is C/3. The axial part of L_b vanishes because opposite endpoints cancel. Its transverse part couples the axial constant and alternating modes with coefficient 2b(εΦ cos(2πmn/P))λ in the basis of transverse eigenvalue λ. Choose ε so that λ=.21591825714206947 ε² and the two vacuum frequencies at λ and λ+C/3 sum to 2πm/P. Searching P=8800,…,9200 in steps of four for near-target λ with |sin(Pω_low)|>.75 gives P=8872, m=631 and λ=.00029485788. The 4×4 transfer gives negative reciprocal discriminant −4.858×10⁻⁸ and rate 1.531×10⁻⁸ per tick at |Φ|=.1. At .01 the rate is 1.536×10⁻⁹. Static, detuned by one harmonic, and zero controls all remain stable. This pair exists already on the finite torus.

The products use 52-digit decimal arithmetic with binary64 harmonic values and target frequencies. The last digits of near-zero discriminants are sensitive to those inputs. Driven growth does not establish spontaneous production of a drive.

## A finite-volume theorem for the unforced system

Let mₙ=⟨dₙ⟩, rₙ=mₙ/gₙ, and form the discrete Wronskian

    Wₙ=gₙmₙ₊₁−gₙ₊₁mₙ=gₙgₙ₊₁(rₙ₊₁−rₙ)
    Wₙ−Wₙ₋₁=h²γ gₙ ⟨b′(Sₙ)M(vₙ)⟩ ≥ 0.

The spatial divergence has zero sum. T preserves the mean and is a stochastic averaging matrix, so |S|≤1 and b′≥ε²/(1+ε²)^(3/2)>0 throughout the tube. If the initial W is zero, **one positive increment forces finite exit**. Once Wⱼ>0, r increases by at least Wⱼ/max(g)² per tick, and it cannot exceed 1/min(g). This bound holds for any constant lift of r. Returning charge cannot reverse the sign of a past increment.

An initially negative W needs a stronger argument. Suppose all future slices stay inside the tube. Bounded r and monotone W imply W increases to zero through nonpositive values, and r has finite total variation. Since Σ|Wₙ| is finite, summing the tail of the increment identity yields

    Σₙ₌₁^∞ n ⟨vₙ,Lvₙ⟩ < ∞.

Let u denote d orthogonally projected off the spatial constant and the neutral checker. On this finite subspace DLD has a strictly positive gap. Indeed D is identity on charge and T on the neutral sector. The graph is connected with simple checker eigenvalue C. Consequently Σ n‖uₙ‖²<∞. This also implies Σ_{j≤n}‖uⱼ‖=O(√log n) by Cauchy–Schwarz.

To exclude even decay toward a homogeneous solution, write Yₖ=(u₄ₖ,u₄ₖ₋₁). The checker part of d drops out exactly. Freeze r at r₄ₖ for one four-tick cycle and linearize at r₄ₖg. Its transfer F(r) is block diagonal in spatial eigenmodes. The charged stiffness is λ(1−2γ b(rgₙ)). Neutral stiffness is λ[1−2γ b(rgₙ)(1−λ/C)²]. All these modes are strictly elliptic by the preceding count applied to each positive scalar λ. On the compact parameter range there is a smooth uniformly positive metric H(r) preserved by F(r). For each 2×2 block F use

    J=(F−½ tr(F) I)/√(1−(tr(F)/2)²),   H=I+JᵀJ.

Since J²=−I, J preserves H and is skew in this metric, so F preserves H. The variation of r costs a summable change of metric. Smoothness on the bounded tube gives, with constants depending on the graph and ε,

    ‖Yₖ₊₁−F(r₄ₖ)Yₖ‖ ≤ const ‖Yₖ‖ Σ_{j=4k}^{4k+3}(‖uⱼ‖+|rⱼ₊₁−rⱼ|).

Indeed each projected force vanishes at u=0 for every mean, its derivative differs from the frozen one by O(|rⱼ−r₄ₖ|), and its remainder is O(‖uⱼ‖²). The intermediate pairs are bounded by a fixed multiple of ‖Yₖ‖ over these four steps. Thus the fractional loss of norm per cycle is at most a constant times the displayed sum including metric variation. Eventually that loss bound is below 1/2. Taking logs and summing gives

    ‖Yₖ‖ ≥ c exp(−c′√log k)

for a nonzero starting pair, since reversibility forbids hitting two exact zero projected slices. This contradicts weighted square summability. Hence u vanishes identically. The only bounded forward possibilities in the tube are a constant multiple of g and an independent checker oscillation at λ=C, combined subject to the tube constraint.

The conclusion includes any periodic or returning compact excitation in a finite box. In infinite volume the simple W identity with total sums still excludes a charged periodic solution with uniformly summable deviations and no boundary flux. A spreading wave or a long-range static tail can escape those hypotheses. The finite-volume proof uses a spectral gap that can vanish as volume grows. It yields no general infinite-volume exclusion.

## Decimal detuning and compact sources

For stored decimals A=84.79318771573914 and κ₀=.20890894205034952 regenerate B=A+h²(f(A)−CA). For x=1+h²a₀, y=1+h²a₁ the lowest temporal eigenvalue is

    p=[(x+y)/2−√(1+((x−y)/2)²)]/h² = −2.02659923×10⁻¹⁶.

Use η=x−h²p in g. The increment identity now includes h²p gₙmₙ. Its sign is indefinite. A trajectory bounded forever therefore has only a time-average constraint

    limsup average ⟨v,Lv⟩ ≤ |p|/(γ min(g) min(b′)).

This is 5.7422×10⁻¹³ per site at ε=1. By the [charged gap](../../round113/filtered/gap.md), scaled by ε², the corresponding space-time RMS charge is at most 1.631×10⁻⁶. At ε=1/64 the same loose bound rises to .003973. A constant lift can contribute a small restoring term here. It cannot cancel an arbitrary positive mean source. These estimates concern exact arithmetic with decimal coefficients. Actual binary roundoff need not obey the identity exactly. detune.txt (`detune.txt`) also checks a fixed decimal B and rounded slopes.

The independent full recurrence in [escape.cpp](escape.cpp) launches +a,−a on two counters at one site on consecutive equal slices, with optional homogeneous lift. At a=.4, ε=1 on 10³×5, the peak first exceeded one at tick 13817 with mean .92678. The local dipole returned to .10003 at tick 5941 after the first 100 ticks. Halving a extended the exit time to 28357. Lifts of +.25g and −.25g gave 12346 and 15665. Doubling axial length gave 19913 and using ε=1/8 on the original box gave 7305. Zero coupling and zero charge controls stayed inside through 30000. Across all records the maximal discrepancy between W and cumulative positive source was below 9×10⁻¹⁴. Every run stopped at first exit or the cap. A single volume comparison cannot determine the large-box scaling.

Replay with `sh replay.sh` in this directory. The protocols and output hashes check the registered inputs and local repeatability. Last-bit hashes may depend on compiler and math library.
