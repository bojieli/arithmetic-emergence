# R304 derivation and verification

## Exact update

Use the [R297 rule](../../round297/smooth/smooth.cpp) in the normalized oscillating variables. Let the spatial side be L, mesh and tick h=.2/n, N=5nL points per axis, D axes and five counter values z. Put K=.20890894205034952, A=1+K and α=3/D. Directed ±1 and ±5 steps have weights αK and α(An²−K), respectively. A y step of length s adds sx to z, with x the integer site index on the first axis. On counter character one this multiplies the transported neighbor value by exp(2πisx/5). Write δ for site minus transported neighbor, with no phase on neutral variables. The positive spatial Laplacian is ℒ=Σ wδ. Write P for normalized neutral adjacency, so T=I−ℒ/(12An²)=(I+P)/2 is self-adjoint, positive on nonnegative inputs and preserves constants.

The physical field equals gⱼ[a+Re(d exp(2πiz/5))]. The period-four g is (1,b,b,1), b=1+.04[.2 log(84.79318771573914)−.8]. Every charged update has a coefficient common to all counters, and the neutral force uses the average over counters. This makes the two-amplitude reduction exact on the specified initial data. For g=gⱼ define

    S=gTa,    f(S)=S/√(1+S²),    f′(S)=(1+S²)^(−3/2)
    M_i=Σ_{i→l} w[(δS)²/2 + g²|δd|²/4]
    B_i=Σ_{i→l} w(f_i+f_l)δS
    R=γ(B+f′M)−S⁵/n².

With p the neutral momentum and r the charged momentum, each tick gives

    p′=p+hg[−gℒa+TR]
    r′=r+hg² Σ w[γ(f_i+f_l)−1]δd
    a′=a+h p′/(g g_{j+1}),    d′=d+h r′/(g g_{j+1}).

Denote hᴰ times the spatial sum by ⟨·⟩. The initial data have a=p=r=0 and E=⟨Re(d*ℒd)⟩/4 using the charged ℒ. Hence ⟨M₀⟩=2E. The instantaneous integrated neutral kick is exactly

    ⟨p′−p⟩=hg[γ⟨f′M⟩−⟨S⁵⟩/n²]

because B is a divergence. At fixed lattice and time, the leading term as E→0 is a nonnegative quadratic function of the free charged field. Zero charged gradient implies vanishing charged field since the x,y loop rotates its phase by 2π/5. Zero charged field at two consecutive ticks would imply vanishing charged momentum and, by invertibility, zero charged launch. Thus this leading source cannot be shut off everywhere for the rest of the evolution. This argument supplies no uniform numerical lower bound on later kicks. The quintic can affect their sign at finite amplitude.

## First kick of a point preparation

For d₀=uδ₀ where δ₀ is one at the origin, zero elsewhere,

    E=(6An² hᴰ/4)u²,    u²=4E h^(2−D)/(.24A)
    M₀=(E/hᴰ)(I+P)δ₀,    p₁=γE h^(1−D)(I+P)²δ₀/2
    ⟨p₁²⟩/2 ≥ γ²E² h^(2−D)/8.

The bound uses the identity term and nonnegative remaining terms. These are launch and momentum norms. They need no nonlinear conservation claim. For D>2 the formal fixed-budget point sequence leaves the unit amplitude regime even at preparation. A smooth fixed-width launch has uniformly bounded M₀ at fixed physical volume as h→0 because the fifth differences are O(h), and the first neutral kinetic norm is O(h²). The alternating carrier of radius .4/√n has normalization u of order n^(D/4−1) from n² stiffness on volume of order n^(−D/2). It allows initial concentration with bounded u through D=4 at sufficiently small E. This makes a bound beyond the first tick relevant.

## Sustained concentration in bounded solutions

Fix a physical time t=mh and assume the physical field stays within the unit range through tick m. Then |ga|, |S|≤1, |a|≤1 and f′≥c=2^(−3/2). Define

    τ_j=Σ_{s<j} h/(g_s g_{s+1}),    ξ_j=1−τ_j/τ_m,    H=Σ_{j<m} h g_j ξ_j.

For a fixed spatial cutoff Φ=χ² and Q=TΦ, summing the momentum increments against ξ gives exactly

    ⟨Φ a_m⟩/τ_m=Σ_{j<m} h g_j ξ_j [⟨Q R_j⟩−g_j⟨Φ ℒa_j⟩].

Indeed each increment contributes to all subsequent drift steps. Self-adjointness bounds the magnitude of the time-integrated net force on this test by

    ||Φ||₁/τ_m + H ||ℒΦ||₁,

where ||·||₁ includes hᴰ. To control the positive underlying density separately set U=⟨QM⟩, F=⟨χℒχ⟩. Grouping both orientations of each edge gives

    |⟨QB⟩| ≤ 2√(2 U V),    V=hᴰ Σ_edges w(Q_i−Q_l)²/(Q_i+Q_l).

Zero denominators contribute zero. The quotient is at most twice the squared difference of the square roots. Since √Q is the Euclidean norm of a vector of translated χ values weighted by the square roots of the T coefficients, the reverse triangle inequality and translation invariance give V≤2F. Thus |⟨QB⟩|≤4√(UF)≤cU/2+8F/c. Combining the inequalities gives

    (γ c/2) Σ h g_j ξ_j ⟨Q M_j⟩
      ≤ ||Φ||₁/τ_m + H [||ℒΦ||₁ + ||Φ||₁/n² + 8γ F/c].

Take χ=1 on radius ρ. Since Q≥Φ/2 and ξ stays bounded below on the first half of the run, this controls the positive source there. Any fixed interval before t also works, with a constant depending on the distance to t. For D>2 take a smooth bump vanishing beyond 2ρ. Its mass is O(ρᴰ) and both derivative costs are O(ρ^(D−2)) when h≪ρ. For D=2 fix an outer radius R₀ below half the side. Use χ equal to a smooth function of log(R₀/r)/log(R₀/ρ), vanishing for arguments ≤0 and one for arguments ≥1. Take n→∞ first at fixed ρ. On smooth tests ℒ tends to −αAΔ by Taylor expansion. Since Δ log r=0 away from zero, the integrals of |ΔΦ| and |∇χ|² are O(1/log(R₀/ρ)) by polar integration. The mass tends to zero by dominated convergence.

It follows for every D≥2 that the limsup of the time-integrated positive source in shrinking fixed-center balls is zero in the bounded regime. The net force estimate separately excludes a finite-strength stationary point pulse of the R299 form. The argument includes cancellation by the divergence term and allows signed charged amplitudes. An arbitrary collection of counter modes also works by replacing g²|δd|²/2 by the counter mean of the squared physical charged difference. This fixed-cutoff result does not address an unbounded field or a response divided by E while E tends to zero.

## Data and replay

Run `sh replay.sh` using C++17, Python 3 and shasum. The two data files have one row per half-window. The second file contains D=4,n=8. The solver reflects the even initial envelopes in each axis, conjugating the first counter character on reflection of x or y to reverse the twist. Periodic size is divisible by ten. The independent `checks.py` evolves all real counter entries on an unfolded 20×20 torus for all three profiles and compares neutral integrated momentum, displacement fluctuations and gradients at both endpoints. It also verifies the first point kick. The triangular identity is checked at t=1.6 using Φ=1 and Φ=(1−r²/.35²)₊⁴. The raw momentum identity is checked at both times.

Columns in order are status, D, n, L, profile (0 point, 1 smooth, 2 alternating), E, γ, endpoint tick, launch amplitude and peak physical amplitude through that endpoint. Then come the half-window sum of hg⟨M⟩ divided by .8E, the shares of that sum within radius .1, exactly at the origin and outside radius .4, the half-window sum of hg⟨TR⟩ divided by .8s and its origin contribution with s=.032E. Remaining columns are cumulative ⟨p⟩/s, mean-subtracted ⟨a²⟩/s², ⟨aℒa⟩/s² and signed residuals divided by s for localized and uniform triangular identities (zero placeholders halfway) and mean momentum balance. All profiles use minimum-image radius.

## Extension for regular trajectories in D>2

A moving center with controlled velocities and accelerations allows a related estimate. Take Ψ_j(x)=b(τ_j) Φ(x−X(τ_j)) with b smooth, nonnegative, compactly supported in the interior time window and one on the interval of interest. Take X twice continuously differentiable with bounded first and second derivatives. Here Φ is the compact radius-2ρ bump above. Use Ψ_j directly in place of ξ_j Φ. Write δτ_j=τ_{j+1}−τ_j. A double summation by parts, with the boundary terms zero, gives

    Σ ⟨Ψ_j (p_{j+1}−p_j)⟩ =
    Σ ⟨a_j [(Ψ_{j+1}−Ψ_j)/δτ_j − (Ψ_j−Ψ_{j−1})/δτ_{j−1}]⟩.

The bracket is bounded pointwise by (δτ_j+δτ_{j−1}) times a local supremum of |∂²_τ Ψ|. For fixed ρ and sufficiently small h the support in x has volume O(ρᴰ) at each step and the supremum is O(ρ⁻²). Hence the whole expression is O(ρ^(D−2)). Every spatial estimate applies independently at each j with translated Φ and factor b. This proves vanishing integrated bond source in shrinking tubes around any such prescribed trajectory in D>2, including constant velocity in the effective time. A prescribed smooth trajectory in physical time can be included since τ_j equals a fixed multiple of jh plus O(h) uniformly. Enlarge the radius by a factor two before taking h→0. The argument gives no decay in D=2 for a general moving profile and no uniform result for velocities or accelerations diverging with refinement.
