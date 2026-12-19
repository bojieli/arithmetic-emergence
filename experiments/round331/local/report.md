# Which properties of a gravitational source can separate experiments determine?

A neutral four-tick wave admits a finite-range cubic coupling to an independently supplied tensor. Two distinct changes are needed for the tests here. The spatial double curl controls a central detector in a narrow wave cone. A trace subtraction controls conservation when matter recoils in a prescribed nonlinear completion. The latter vanishes on pairs of freely propagating waves. Neither test fixes a unique interaction.

## Variables and locality

The raw wave y obeys y₊+y₋=2z y. Set h=.2/n, H=4h and use dimensionless phases. Its kinetic symbol is F(p)=2(cos p₀−z)/H². This choice discards the frequency-dependent normalization of the previous continuous-time generator. The positive free invariant below need not generate evolution. The free tensor uses the same wave dispersion in the transverse sector. The scalar is a counter average and lacks electromagnetic polarization.

law.py specifies the mixed fourth-order spatial symbol λ with short and fifth links. Write C=12(1+κ), z=1−λf, f=.02(M−2−λ/25)(2−λ/25)(M−λ/25), M=2+η+1/η. Real sine and cosine filters L,D have squared norms λ,C−λ. The complementary fifth-link identity with t=4sin²(5x/2) is

    4−t(1+a sin²5x) = (4−t)[1−4a+a(4−t)(4+t)/4].

Each negative cross term in λ gives a positive square in C−λ. Put u=C−λ. The coefficients r of f(1+z) in u are positive for these numerical constants, checked directly in coeff(). The 4,441 entries

    V = (z, {√r₂ⱼ L uʲ}, {√r₂ⱼ₊₁ (L ⊗ D) uʲ}),  j=0,…,3

have squared norm z²+λf(1+z)=1. Thus there is no square root of a spatial operator in these filters.

Let d be the staggered transfer 2sin((p−q)/2) divided by H in time and h in space, s its spatial part. J takes the divided differences of V along the two coordinate orders XYZ and ZYX and averages them, so Js=V(p)−V(q). Define A=JᵀJ/H². The spatial part of j is the same divided difference of 2(1−z)/H², with j₀=−2sin((p₀+q₀)/2)/H. Then d·j=Fp−Fq. Let g be the diagonal metric in law.metric, Xv=s×v, U=(s,−d₀I), and w the product of squared five-site moving-average symbols. Embed the last two terms below in the spatial block.

    4T/w = jjᵀ − UᵀAU + (sᵀgs)g − (gs)(gs)ᵀ − α X(A−g)Xᵀ
    dᵀT = w(Fp−Fq)jᵀ/4.

The final trace adjustment is separate. For free legs the density is

    2H² T₀₀ = w [sin p₀ sin q₀ + Vtail(p)·Vtail(q)].

This is a Gram kernel followed by convolution with nonnegative triangular weights. The action pairs the raw tensor with T. Each divided difference of a Laurent monomial is a finite geometric sum up to a half-link phase. λ has degree at most 15 per axis, V at most 65, A at most 130 per leg and g at most 63. Including transfer factors, bounds of 224 sites for constant α and 480 for the determinant variant below suffice. These loose bounds are independent of box size. support.py checks a single 1,024-point off-shell slice of all ten components after removing staggering. The polynomial argument establishes locality. A single Fourier slice alone could miss aliasing. Equal-component limits in pull use fourth-order numerical differentiation. On 180 random pairs with four choices of curl, free-density and scaled divergence errors stayed below 4 × 10⁻¹⁵.

## A failed forecast and a new detector test

The first proposal α=1 failed. At n=128 in direction (0,.6,.8), the center amplitude was .001578 versus .009130 with α=0. In canonical coordinates divide each spatial tensor index by √gᵢ. Pulling back a canonical double curl gives the middle matrix det(g) g⁻¹(A−g)g⁻¹. Hence use α=g₀, the common gᵢ at zero transfer. Mode 3 instead multiplies the pulled-back matrix by det(g)/g₀³ to clear denominators. Both follow-up variants were specified after seeing the first failure.

The normalized constant reduced that first signal to 3.45 × 10⁻⁹. A fresh direction (20,12,9)/25 gave .003740 without curl and 1.52 × 10⁻⁹ with it. Two of five directions were already near zero. At n=128 the worst relative arm discrepancy was 1.009 × 10⁻⁵. The 10 by 20 quadrature and shrinking cone of angle .28/n use the R317 detector, with the raw denominator here. The center is an absolute amplitude. double.py estimates dispersion from .7 and 1.4 at n=8,16. In the fresh direction the extrapolated leading coefficient is −2.88 × 10⁻⁷, implying a limiting arm discrepancy of about 6.03 × 10⁻⁷ under that estimate. Finite-n corrections remain. No precision claim beyond the numerical tests is intended.

## Reactions from the same coupling

Project onto two complex scalar modes x,y and a transverse traceless tensor mode b. With P=xy*, let W=a−rΔ²/H² where Δ² is the centered second difference and a+r d₀² the projected stress. Add 2γ Re[b* WP] to the sum of free actions (|u₊−u|²−2(1−z)|u|²)/H². Self-adjointness of W gives forces proportional to W(b)y, W(b)*x and WP. A trace correction has zero contraction in this sector.

In 72 runs the largest finite-difference gradient error was 3.47 × 10⁻¹¹. The two phase charges drifted by at most 2.71 × 10⁻¹⁴. Omitting either reaction gave second-charge drift above 10⁻⁷ in every case. The full charge contains a cross kinetic term. This is a three-mode truncation over time 32 and excludes other generated momenta. These charges are not measurements of energy.

## Virtual scalar lines and the conservation test

At fixed smooth momenta in canonical units the unadjusted vertex differs from the continuum matter vertex by η(Fp+Fq)/4 to leading order, η=diag(−1,1,1,1). For example T₀₀ tends to [(p₀+q₀)²−|p−q|²]/4. Subtract wη(Fp+Fq)/4 in canonical coordinates, equivalently use diag(−1,g) in raw coordinates. This keeps finite support, free density and transverse measurements. It changes the off-shell divergence identity by the divergence of the subtraction. A factor F on a virtual scalar cancels a propagator 1/F. Its contribution can survive refinement.

constraint.py uses R304's supplied matter contact and gravitational self-interaction. The score divides the norm of the total divergence by the transfer norm times the sum of separate source norms. Across 64 signed configurations per resolution, the worst two-species score at n=128 changed from .291 to .00001003. The original third comparison disables curl only in recoil. initial.py records that same convention for new samples. holdout.py then matches the curl on all vertices in all four combinations. These are repeated analyses of the same 48 seeded geometries, with no exclusions. Minimum recorded denominator magnitude was .00228.

With curl, the median two-species residual at n=32,64,128 was .11415, .11424, .11427 before trace adjustment and .00003179, .000007947, .000001987 after it. The other two groups used incident tensor polarizations. Both corrected medians ended below .00000230. Removing curl everywhere still gave second-order decay. Omitting one recoil left medians above .016. The three groups share inputs. These are deterministic diagnostics, not independent observations of nature.

A different choice of field variables could redistribute terms between recoil and contact. This comparison holds contact fixed. The next test should transform both together and compare observable scattering, then derive contact and tensor terms from one constrained local action. Finite-spacing gauge closure, the uniform mode, dynamical detectors and a common charged coupling remain open.

## Replay

Run sh replay.sh. Frozen design notes and their hashes document the successive hypotheses, without external timestamps. scores.txt gives extrema for action.txt columns 5–18 in zero-based order (variation, two charges, incomplete charge, peak, iterations, residual, three changes from free motion, two control drifts and two control amplitude changes). The detector rows show four center amplitudes and the mode 2 arm error. Source rows list group, mode, three medians, final maximum and omitted-recoil median. Modes 0,1 have curl and 2,3 omit it in the complete holdout. Modes 1,2 subtract the trace.
