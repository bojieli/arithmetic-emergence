# R570 — A sharp causal bound can coexist with unequal speeds

**The sharp limiting influence speed can be one while the principal speeds of two entire sectors are .909535 and .740098.** A stable homogeneous range-six lattice realizes all three values with the original interaction, all 625 finite fields, the primitive signed axis symmetries and a scalar inertia. Even its leading spatial tensors are isotropic. This extends [R551](../../round551/cosets/report.md) and [R556](../../round556/radius/report.md) by fixing the fastest signal to the uniform branch and controlling the full nonlinear exponential cone.

There are two ways to recover equality without any fixed range restriction. One uses a smaller sign symmetry than the independent signs of [R484](../../round484/cone/report.md). Another uses a one-sided static energy test and a sharp causal bound. Each requires additional information beyond the arithmetic interaction.

## A range-six law

Write Uᵢ for right X,Y,W hops in the extended twisted graph. Their fifth powers are straight spatial shifts by 5h without counter action. Write Dᵢ=(Uᵢ⁵−I)/(5h). Use kinetic energy ‖Ẋ‖²/2 and

    G = Σᵢ Dᵢ* C Dᵢ,      C = (6I + U_W + U_W*)/8,
    V = ⟨X,GX⟩/2 + ⟨X²,M X²⟩/8.

Take M to be the primitive graph Laplacian divided by eight. The original local force remains X M(X²)/2. C is between I/2 and I, and its quadratic form is a sum of squares since C=I/2+(I+U_W)*(I+U_W)/8. Both energy contributions are nonnegative. This gives linear stability around every periodic sign vacuum X=s, s²=1, since the interaction Hessian there is diag(s) M diag(s). It does not guarantee an amplitude bound uniform in h for arbitrary data.

There is one real field per vertex, with no change to the multiplication law. Left translations, signed reversals of the primitive axes with induced counter transformations, X–Y exchange and global sign reversal all survive. W is distinguished by commuting with both X and Y. No primitive signed automorphism exchanges W with either. Independent residue signs fail. The expanded stencil has 21 endpoints, including both signs of offsite coefficients. It is outside the positive-pair class. Its radius is exactly six by the step X⁵W.

The Fourier symbol in dimensionless microscopic spatial momentum q is scalar on counter labels,

    h² G(q) = Σᵢ bᵢ(q)²,    bᵢ = (2/5) sin(5qᵢ/2) φ(q_W),
    φ(t) = √[(3+cos t)/4].

At every folded zero q=2πm/5 the entire symbol and its first derivatives vanish. All 625 fields are finite. The limiting coefficient in every spatial direction is C on the residue labels. Its eigenvalues are φ(2πj/5)², where j labels the W frequency. The limiting wave speeds are

| W charge | fields | squared speed | speed |
|---|---:|---:|---:|
| 0 | 125 | 1 | 1 |
| ±1 | 250 | .827254 | .909535 |
| ±2 | 250 | .547746 | .740098 |

The vacuum Hessian M commutes with C, so these are also the limiting principal speeds around X=1. Uniform and counter-active lightest excitations both have W charge zero. Comparisons confined to that band could falsely suggest universality.

## Nonlinear near-unit bound

A limiting principal tensor alone would leave unresolved faster high frequencies of the full lattice. The following proof adapts [R562](../../round562/causal/report.md), with a different Fourier factor and accuracy order. In particular the bound is for continuous time. It is conditional on bounded amplitudes and allows lattice tails.

For any real unit n write sᵢ=sin(5qᵢ/2), cᵢ=cos(5qᵢ/2), L=Σ sᵢ²nᵢ². Then

    ∂ₙ b = φ (cᵢ nᵢ)ᵢ + (2/5) φ' n_W s,
    |∂ₙ b|² ≤ φ²(1−L) + (4√3/5) φ |φ'|√L + (12/25) φ'²
              ≤ φ² + (24/25) φ'² ≤ 1.

The cross term uses |Σ cᵢ nᵢ sᵢ|≤√(3L). Complete the square in √L and use φ'²=u(1−u)/(16φ²), u=sin²(q_W/2), φ²=1−u/2≥1/2. Hence no real free group speed exceeds one.

For complex z in the unit disk, b(q+zn) is analytic and its Euclidean norm is at most (2√3/5) cosh(5/2) √[(3+cosh 1)/4] < 4.6. The square-root argument has strictly positive real part there. The real-axis Taylor coefficients are real. Cauchy bounds on the odd terms beyond first give, for d=hλ≤1/2,

    |Im b(q+i d n)| ≤ d + 4.6 d³/(1−d²) ≤ d(1+7d²).

For any complex vector B, |Im √(Σ Bᵢ²)|≤‖Im B‖. The weighted free frequency is thus bounded in imaginary part by κ=λ(1+7h²λ²). With the weight exp(λ n·r), take two solutions bounded by A over the interval of interest. The primitive M has ordinary infinity norm at most 1.5 and weighted ℓ² norm at most .75+.75 cosh(.5). Thus the weighted force difference is at most 2.35 A² times the weighted field difference. This estimate allows the twisted Y shift because the shift is a permutation with known spatial displacement.

Writing Ω²=κ²+2.35 A², the weighted cosine and sine bounds followed by the positive Volterra comparison of R562 give

    ‖X(t)−Y(t)‖λ ≤ cosh(Ωt) ‖X(0)−Y(0)‖λ
                    + sinh(Ωt) ‖Ẋ(0)−Ẏ(0)‖λ / Ω.

For initial differences supported in n·r≤0, the norm at n·r≥R is bounded by exp[−λ(R−v t)] times initial displacement norm plus t times initial velocity norm, with the exponential multiplying both. Here

    v = Ω/λ ≤ 1+7 h²λ²+1.175 A²/λ².

Taking λ=h^(−1/2) in fixed units gives v→1, with decay length √h. This is a weaker convergence rate than R562's higher-order stencil. It does not match that stencil's subleading dispersion.

Sharpness follows by linearizing about zero, where the interaction derivative vanishes. At each fixed h the finite-difference estimate divided by the initial amplitude passes to the free derivative as that amplitude tends to zero. For smooth compact initial velocity identical on the counter labels, G is a second-order consistent approximation of −Δ. The free solution converges in volume-weighted norm on fixed time intervals by the sine bound ≤t and the truncation error. A compact smooth velocity bump just behind a plane with broad transverse plateau has continuum response beyond any fixed slower front by the one-dimensional wave formula on the interior. This contradicts a uniform slower exponential estimate with diverging λ and bounded prefactor. Hence the optimal limiting upper speed is exactly one.

## Replacing the cutoff with one symmetry

In centered coordinates t=z−xy/2 over the field of five elements, require the quadratic transport law to respect the single periodic sign mask

    s(x,y,t,w)=−1 if t+w=0, and +1 otherwise.

The orig potential already respects this transformation. A right step with residue (a,b,c,d) changes t+w by c+d+(xb−ya)/2. The mask is preserved at all starting sites exactly when a=b=0 and c+d=0. Homogeneous convolution commuting with this sign mask must therefore be supported on those residues. W reflection is a primitive symmetry and supplies the second mask t−w=0, requiring c−d=0 as well. Thus every allowed step has identity residue. This gives an exact scalar transport symbol at all ranges. At the continuum level the same proof applies to every translation-invariant constant quadratic coefficient.

This selection rule only needs left translations, W reflection and one additional sign generator. Exact binary elimination finds rank 201 for the group of masks obtained by products, translations and reflection. Independent signs would have rank 625. The mask and its reflected translates separate all 625 labels. With the first mask alone they distinguish 125 and allow shifts along the remaining central line. The primitive signed point group adds no further masks since t changes only by sign. A sign chosen from the interaction's symmetries is still an extra assumption on transport.

## Replacing the cutoff with a static inequality and a causal upper bound

Let B(n) be the real symmetric leading squared-speed matrix in a fixed spatial direction for scalar unit inertia. Assume the observed uniform mode saturates a sharp upper speed of one, so B(n)1=1 and B(n)≤I. This can follow from a uniform causal estimate with continuum convergence by testing freely linearized waves in every polarization. Merely fitting one packet does not give the upper bound.

Use a smooth amplitude envelope times a periodic sign vacuum s. The orig potential is identical for every choice of s. The leading directional gradient cost relative to the uniform envelope is sᵀB(n)s/N, N=625. Suppose **reversing a single residue never lowers this cost**. This is a static one-sided condition, required only on this probe family. If D=I−B(n), then D≥0, D1=0, and for s=1−2eᵢ

    1−sᵀB(n)s/N = 4 Dᵢᵢ/N = 4 Tr D/N².

Translation invariance supplies the second equality. The one-sided condition now forces Tr D=0 and hence B(n)=I. Testing all directions recovers the common tensor. For matrices quadratic in the direction, six suitable directions suffice in three dimensions. Under the sharp upper bound the one-sided test is already equivalent to equality, so it cannot supply independent evidence unless measured or justified statically.

In the constructed counterexample a single flip costs .9984 relative to one, despite the slowest speed being .740098. Independent random signs give mean ratio Tr B/N=.75 and an observed .750150 over 4096 draws. The latter test is better conditioned for average splitting. Equality of static energies for constant sign vacua is automatic and gives no constraint on envelope gradients.

## Replay

Run sh replay.sh here. [check.py](check.py) expands the stencil, verifies its moments and signed spatial symmetries, evaluates finite h branches, samples 150000 directions and momenta for the real and weighted inequalities, compares static probes, and counts the sign-mask orbit rank by binary elimination. Results (`results.txt`) include the sampled weighted speed 1.000690 at hλ=.025. The proofs provide the uniform bounds. The simulations check formulas and do not integrate trajectories.
