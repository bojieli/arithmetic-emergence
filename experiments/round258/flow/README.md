# R258. Can energy in a finite neighborhood bound the centered flux?

**No fixed same-time neighborhood suffices for the R250 neutral one-dimensional density and centered current.** On an even ring of N sites, set m=max(26,r+6) for a radius r in sites. For every N>max(170,4(2m−1)), there is a real free solution with

    ρ(x,0)=0 at all |x|≤r,       J(0,0)≠0.

Consequently |J(0,0)|≤C Σ_{|x|≤r}ρ(x,0) fails even if C depends on the lattice size. The same argument rejects any bound using only the neighborhood densities that vanishes when all those densities vanish. It covers the sequence ε=100/N and even radii growing proportionally to N with limiting fraction below 1/8. The explicit examples have tiny currents. This theorem concerns exact locality of this energy assignment, without a lower bound on transport on physical scales.

## Definitions

Use the neutral sector, constant in both other spatial directions, and the normalized stroboscopic displacement y of R250. Let Δ=.2ε, H=4Δ and let n count strobes. Put K₀=.20890894205034952, k=K₀ε², j=1+K₀−k, both positive, and use L with Fourier symbol

    λ(q)=2k(1−cos q)+2j(1−cos 5q).

Its spectrum lies in [0,4(1+K₀)]. Write η=1+.04(.2 ln(84.79318771573914)−.8), c=2+η+1/η, t=.04λ and

    f=.02(c−2−t)[2c−(c+2)t+t²],
    z=1−λf=cos θ,
    R=√[f(1+z)].

Thus 1−z²=λR² and R>0 throughout this interval. Functions of L act by Fourier multiplication. Define independent real initial variables

    X=R y,       P=(y₊−y₋)/2,

where subscripts ± mean n±1. The stroboscopic recurrence y₊+y₋=2zy permits arbitrary X,P by inversion of R. The R251 normalization from physical displacement to y is also invertible, and the four-step transfer has nonzero upper-right entry. Therefore these are genuine free initial data. They need not be compact in the original microscopic variables. The construction can subtract the spatial mean of X if the constant mode is to be excluded. This changes no density or current used below.

Let ∇ consist of the four differences to neighbors ±1 and ±5 multiplied by √(k/2) and √(j/2) respectively. Then ∇*∇=L. The exact density implemented in R250/flow.py is

    ρ=(P²+|∇X|²)/(2H²).

The evolution follows directly from the recurrence,

    X±=zX±RP,        P±=zP∓LR X.

Hence ρ(x,1)−ρ(x,−1)=2C(x)/H² where

    C(x)=−(zP)(x)(LR X)(x) + (∇zX)(x)·(∇RP)(x).

Let F_{x+1/2} be the mean of the two adjacent half-time face currents. R250 conservation gives

    F_{x+1/2}−F_{x−1/2}=−[ρ(x,1)−ρ(x,−1)]/8,

since Δ/(2H)=1/8. The centered flux J(x,0) averages these two faces. The divergence equation alone leaves a spatial constant undetermined. We fix this by using disjoint spatial Fourier supports of X and P. Every spatial frequency is then a standing wave in time. More explicitly the centering times ±1/2 swap under reversal P→−P, and the flux changes sign. In the R250 kernel the spatial-temporal entry is odd when both temporal signs are reversed, while the two centering cosines are even. Thus the centered flux is bilinear in X and P. Its spatial average vanishes for disjoint support closed under sign reversal. This argument uses the specified centered current. An arbitrary added constant would invalidate the reconstruction.

## Half-period construction

Write N=2M. Select integers a,b between m and M−m and take the periodic unit impulses

    X=δ_a+δ_{a+M},       P=δ_{−b}−δ_{M−b}.

The half-period translation leaves X unchanged and reverses P. They therefore occupy only even and odd Fourier indices respectively. The centered flux is antiperiodic across M, with zero spatial average. On the central neighborhood P and ∇X vanish. As z is degree four in L, z has radius 20 and ∇z has radius at most 25. Thus C(0)=0, and both adjacent face currents at the origin coincide. Antiperiodicity also follows from the antiperiodic divergence and zero mean.

Let G=L z R and denote its real symmetric periodic convolution coefficients by G_d. Sum C from 1 through M. In the gradient term only the impulse at a contributes to ∇zX, whose entire support lies inside this half. Its sum is the full inner product ⟨∇zδ_a,∇RP⟩=G_{a+b}−G_{M−a−b}. In the other term only −δ_{M−b} contributes to zP on that half, producing G_{M−a−b}+G_{a+b}. Consequently

    Σ_{x=1}^M C(x)=2G_{a+b},
    −2J(0,0)=F_{M+1/2}−F_{1/2}=−[2/(8H²)] 2G_{a+b},
    J(0,0)=G_{a+b}/(4H²).

The nonlocal square root R is essential. Although the four-tick recurrence uses finite spatial shifts, the chosen positive density assigns energy to X and P rather than directly to the unfiltered displacement.

## Why a nonzero coefficient must exist on each sufficiently large ring

All integer separations d∈[2m,N−2m] occur as a+b. Suppose every corresponding G_d were zero. Then the N samples of G(q) coincide with a Laurent polynomial of degree at most 2m−1 in w=exp(iq), where degree denotes maximum absolute exponent. Its square coincides at all N roots of unity with the Laurent polynomial

    G(q)² = λ z²(1−z²).

That polynomial has degree at most 85 because z is quartic in λ and λ has degree five in w. The difference of the two polynomials has degree at most D=max(85,2(2m−1)). Multiplication by w^D yields an ordinary polynomial of degree at most 2D<N. The N distinct zeros would force an identity on the punctured complex plane.

But the right side has a simple zero there. To see it set u=1+η−.04λ and v=1+1/η−.04λ. Then

    2(1+z)=(uv−2)²−(η−1/η)².

The first positive λ* with uv−2=η−1/η lies between 14.582614311965 and 14.582614311967, as certified in R251. It is a simple crossing because η>1 and u+v>0. At that point λ≠0 and z=−1. Along q=π+iτ the spatial symbol rises from 4(1+K₀) to infinity as 2k(1+cosh τ)+2j(1+cosh 5τ), with strictly positive derivative at the unique crossing. The resulting w=−exp(−τ) is finite and nonzero. A Laurent polynomial square cannot have a simple zero there. This contradiction proves the stated finite-ring result. Perturbing P by an arbitrarily small generic pulse also makes the local density positive while keeping a nonzero limiting current, so requiring a strictly positive denominator does not rescue a finite linear bound.

## Numerical certification

Run sh replay.sh in this directory with standard Python 3. The script uses no third-party dependencies and regenerates verified.json. For N=800 the sampled constructions have a=b equal to 30,35,60,110. With r=4,25,50,100 respectively the certified centered fluxes are approximately 1.65971×10⁻¹⁵, 1.64613×10⁻¹⁷, 1.58103×10⁻²⁷, 1.46145×10⁻⁴⁷. The archive includes five additional tests at N=200 and 400. The zero-density condition is exact by support.

The certificate expands G(5s) in s=λ/5 through degree 385. On the complex disk |λ|≤10, |t|≤.4, 4<c<4.01, so |f|<.52 and |z|<6.2. The linear and quadratic factors of f are nonzero there by the triangle inequality. Both factors uv−2±(η−1/η) have positive real roots greater than 10, by their explicit quadratic formulas. Thus R has an analytic branch in this disk, |R|<2 and |G|<200. Cauchy bounds on |s|=2 imply operator error at most 200·2⁻³⁸⁵ since ||L/5||≤1. This also bounds every omitted matrix entry.

In verify.py the logarithm uses 165 terms of an atanh series and an exact rational geometric tail enclosure. The Taylor coefficients are computed by solving R²=f(1+z) recursively, with integer interval arithmetic in units 10⁻¹⁵⁰. The sign transformation (−1)^x makes L/5 entrywise nonnegative on each even ring because both edge lengths are odd. Power recursions use lower and upper rounded integers. Summation restores the sign and adds the Taylor tail before multiplying by 1/(4H²). All archived lower and upper endpoints have the same nonzero sign within each case. These interval claims rely on exact Python integer arithmetic and the stated analytic bounds.

A separate 135-digit Decimal reconstruction forms the two neighboring densities and cumulatively sums the face divergence, fixing the spatial mean to zero. It reuses the midpoint R kernel from the same Taylor computation but does not assume the half-line sum formula. The largest relative discrepancy from the certified midpoint is below 4×10⁻⁸⁹. This cross-check tests the algebra while sharing the same kernel evaluation.

The argument does not address spacetime neighborhoods, other local improvements, bandwidth-restricted preparations, nonlinear currents, or a bound with an explicitly permitted tail from energy outside the neighborhood.
