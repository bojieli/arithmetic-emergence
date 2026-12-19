# R446 — A tensor can be inserted. Can this matter source it?

**Two different failures.** The canonical scalar model supplies no propagating linear tensor around the uniform vacuum. Adding a symmetric metric field and imposing four coordinate constraints permits two propagating tensor polarizations but leaves their speed free. In the fourth-order lattice model an additional problem occurs even at infinitesimal momentum transfer. An energy-normalized, regular symmetric stress with the usual soft conservation law would assign a momentum to each wave that resonant scattering fails to conserve. The mismatch goes away in the continuum.

## 1. Minimal extension

The full canonical graph Hessian, reconstructed from the three right hops, has one zero eigenvalue, followed by 0.129194001357. All fields transform as spacetime scalars, including the zero mode. Both orig and rev share this linearization. Its conformal control gives zero null response by contracting a null tangent twice into η.

Now **supply** a symmetric field h=(A,Bᵢ,Cᵢⱼ)=(h₀₀,h₀ᵢ,hᵢⱼ), with matter speed set to one. The calculation assumes translation invariance, spatial isotropy and parity, two derivatives, a real symmetric quadratic action and a flat background. At momentum p=(ω,k) require K(p)G(p)=0, where Gξ=p⊗ξ+ξ⊗p. This gauge law is a new assumption. No boost invariance was imposed. Let t=tr C, q=k·B, r=Ck, s=k·Ck. We used the 17 terms

    (ω², k²) × (A², At, t², B², tr C²)
    q², sA, st, r², ωAq, ωtq, ωB·r.

SVD on 30 Gaussian four-momenta finds rank 15 at relative cutoffs 10⁻⁸ through 10⁻¹². The smallest positive singular value is 10.184. With the positive TT kinetic coefficient normalized to 1, the surviving form is

    ω² (tr C² − t²) + k² (−2At + bt² + 2B² − b tr C²)
    − 2q² + 2sA − 2bst + 2b r² + 4ω(tq − B·r).

Substitution of the four gauge vectors annihilates this expression's bilinear form for arbitrary b. The independent ω² and k² coefficients in the transverse traceless sector give squared speed b. At 40 additional directions and seven positive b values the on-shell nullity was six. Quotienting out the four gauge directions left exactly the transverse traceless plane. Detuning the frequency by ±1% gave four null directions. These are pole tests, not a nonlinear constraint analysis. The branch with vanishing TT kinetic coefficient was excluded by normalization.

## 2. Static predictions

Couple directly to conserved stress. Solve Kh=−T with a unit static dust source in the pseudoinverse gauge. For k along z set Cxx=Cyy=c, Czz=0 and B=0. The static quadratic form reduces to k²(−4Ac+2bc²). Thus k²c=1/2 and A=bc. A null ray perpendicular to k samples A+c, whereas slow matter measures A. This is a linear exchange ratio normalized by slow attraction, equivalent to 1+γ for a static weak metric. No ray tracing was used.

| Squared tensor speed b | k²A | Null / dust |
|---:|---:|---:|
| 0.5 | 0.25 | 3 |
| 1 | 0.5 | 2 |
| 2 | 1 | 1.5 |

Four additional b tests verified 1+1/b and the pole identities within 10⁻⁹. Requiring the same cone as the matter fixes b=1 in this family. A separate conformal scalar with fraction f of the attractive dust force changes the ratio to (1−f)(1+1/b), assuming independent linear exchange. Matching 2 then requires b=(1−f)/(1+f). Exact common speed plus the desired ratio requires f=0 at the scale probed. Merely adding a luminal tensor while keeping the full unscreened canonical force fails this test.

## 3. How well does the lattice source obey the constraints?

In continuous time, use the separable fourth-order spatial difference dispersion from R430 (h is the gradient grid step). Define

    d(k)=2 sin(kh/2) √(1+sin²(kh/2)/3) / h
    E²=m²+Σ d(kᵢ)².

Use an on-shell scalar stress vertex sym(u⊗v)−η(u·v+m²)/2 with contravariant incoming and outgoing effective momenta u,v, signature −+++. It is conserved at the effective difference v−u. A single derivative on the tensor field, however, sees d(k'−k), which generally differs from d(k')−d(k). For 80 randomly chosen mode pairs at each of three gaps, measure the relative Frobenius norm projected on gauge directions. This agrees with the least-squares residual of Kh=−T. At m²=0.129194 it is 7.02×10⁻⁴ at h=.4 and 1.12×10⁻⁸ at .025, last order 3.9993. The massless and m²=.172746 cases give the same order. The pair-dependent control gives residuals below 10⁻¹⁵ RMS, but cannot define a common tensor wavevector. Artificially using two different gaps with this vertex gives median residual ≈0.068 even in the continuum.

## 4. Can modifying the momentum save the source?

A more general test dispenses with that vertex choice. Suppose the symmetric source is regular at zero momentum transfer, its integrated 00 component assigns energy E per unit wave action, and the derivative in its Ward identity has the usual first-order soft limit. For transfer δk, the energy change is v_g·δk+O(δk²). Conservation for every direction forces Tⁱν=v_gⁱT⁰ν in the forward limit. Symmetry then fixes the one-wave momentum

    Pᵢ = E ∂E/∂kᵢ = sin(hkᵢ)(4−cos(hkᵢ))/(3h)
       = kᵢ − h⁴ kᵢ⁵/30 + O(h⁶).

An additive conserved charge of separated waves must balance in an allowed resonant scattering process. Construct 500 equal-mass quartets in the infinite spatial lattice with equal total k and equal total energy by changing relative momentum direction and solving for its magnitude. This samples continuous momenta below the zone edge without aliasing. Zero total k forces the desired cancellation by oddness, so it is a weak control.

Use orig expanded around X=1, the invariant 25-dimensional x,z block and a real lightest eigenvector u of unit Euclidean norm. Overall cell normalization is suppressed consistently. The potential is (2φ+φ²)ᵀ M(2φ+φ²)/8. The cubic derivative on two external legs is B=(M+2m²I)u² and the fourth derivative is D=3(u²)ᵀ M u². The script checks both by polynomial differences to 10⁻¹⁵. The resonant four-wave coefficient up to an overall convention is

    D − Σ_channels Bᵀ [M + (Σ d(Kᵢ)² − Ω²) I]⁻¹ B.

Here K and Ω are the pair sums with outgoing waves reversed. This includes all three exchange channels. Excluding intermediate denominators within .01 of zero leaves 472 of 500 at each spacing. All retained coefficients exceed 10⁻⁶ in magnitude, median about .025. The maximum energy and ordinary wavevector mismatches are below 10⁻¹⁵.

| h | RMS ‖ΔP‖ all 500 | Median ‖ΔP‖ retained | RMS convergence order |
|---:|---:|---:|---:|
| .8 | .005146 | .002218 | — |
| .4 | .0003416 | .0001432 | 3.913 |
| .2 | 2.169×10⁻⁵ | 9.024×10⁻⁶ | 3.977 |
| .1 | 1.361×10⁻⁶ | 5.651×10⁻⁷ | 3.994 |
| .05 | 8.517×10⁻⁸ | 3.534×10⁻⁸ | 3.999 |
| .025 | 5.324×10⁻⁹ | 2.209×10⁻⁹ | 4.000 |
| continuum | 9.049×10⁻¹⁷ | 6.206×10⁻¹⁷ | — |

This is perturbative evidence against a regular symmetric, energy-normalized conserved source with **additive asymptotic charges** on this grid. Ordinary crystal momentum is conserved in these processes. Its failure to equal the momentum demanded by the soft identity is the obstruction. Long-range dressing, singular vertices, extra fields carrying momentum, or a changed soft transformation law require separate analyses. No claim about every discrete theory follows. The fourth-order gradient is a particular simulation operator. For a different dispersion repeat the group-velocity test.

## Replay and next decision

From this directory run the two scripts with Python and NumPy. The tested interpreter was ../../round408/clocks/.venv/bin/python. Outputs are results.txt and quartets.txt. CPU only. No queued jobs.

For a proposed new microscopic geometry first derive its soft conservation law. Test it against generic nonzero-total-momentum scattering before paying for light-bending simulations. The present tensor was inserted. Nothing here generates it from Heisenberg transformations or evades the continuum limitation in R429.

## Addendum — a single reproducible counterexample

Take incoming momenta (3/4,0,0), (1/4,0,0) and outgoing (1/2,±r,0). Define a=[(E₁+E₂)/2]²−m²−d(1/2)². Solve d(r)²=a by the positive small root, implemented at the end of quartets.py. At h=.4 this gives r=.15396503, energy residual zero to print precision, exchange-corrected coefficient −.13762256. The x component of the candidate charge mismatch equals P(.75)+P(.25)−2P(.5)=−.0001480941. Its sign is exact since P''(x)=4h sin(hx)(cos(hx)−1)/3 < 0 throughout this positive interval for 0<h<4π/3. In the continuum the same family has finite nonsingular coefficient −.13751516 and a positive limiting r=.15401303. By continuity there are violating resonant processes arbitrarily close to the continuum. This removes any dependence of the sign test on the random sample.
