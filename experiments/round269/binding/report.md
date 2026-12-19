# Binding with a propagating tensor in the dilute limit

The R250 diagonal contraction only tested a coefficient. Here we let the envelope choose its dimensions and include the momentum of the moving field. At the finest spacing the largest relative error against universal slowing in the optimized Gaussian binding rate is 0.00132%. More importantly, **the limiting slowing of the lowest binding energy follows without a Gaussian hypothesis** in the stated envelope theory. This is a conditional result about a reduced equation. The tensor, reciprocal coupling and action convention are imposed.

## From field propagation to binding

Consider a weak carrier on an isolated charged band with frequency E, rest frequency m, gradient v and positive momentum Hessian H. Use fixed wave action. A packet of density ρ translating at v carries the leading stress Eρ times the outer product of (1,v/c) with itself in orthonormal coordinates, with c the neutral slope at the same resolution. This follows from the R250 diagonal stress, which bounds.py independently evaluates. Corrections with gradients of the packet are higher order in the dilute limit. This approximation assumes a single carrier and a slowly varying envelope. The regular contact terms in R268 do not carry the singular long-distance pole.

For subluminal motion, define β=v/c, Γ=(1−|β|²)⁻¹ᐟ², M=I−ββᵀ. The Fourier time dependence is fixed by ω=v·q. Solving the massless equation on unbounded space gives the denominator c² qᵀ M q. It also follows from eliminating the field momentum in the moving functional E_total−v·P_total. For a canonically normalized wave component the momentum variable π has terms

    (π² + c²|∇φ|²)/2 + π v·∇φ.

Completing the square leaves π=−v·∇φ and the remaining spatial quadratic form c²M. For the linear tensor we use the gauge-fixed propagator on conserved sources. There is no assumption that all tensor components are independently positive scalar fields. Contracting the two equal stress directions yields 2(1−|β|²)²−(1−|β|²)². The corresponding reduced energy at fixed total wave action, omitting a positive constant common to a carrier at rest and in motion, has terms

    T = ½ ∫ (∇ψ)* H ∇ψ
    V = −g (E/m)² C ∫ |ρ̂(q)|² / (qᵀ M q) d³q,
    ρ = |ψ|²,    C=(1−|β|²)².

The constant g contains the coupling, reference mass and Fourier factors. The exchange uses the same source and receiver vertex, with the one-half in the eliminated field energy absorbed in g. This is an infinite-space decaying Green function, free of any subtraction of the positive periodic mean. A flat periodic simulation requires separate constraints. No sixth-power screening, radiative reaction, nonlinear tensor stress or shape dynamics enters this calculation.

## A shape-independent bound

Let L=M⁻¹ᐟ². Transform coordinates to x′=Lx with ψ(x)=√Γ a(x′). The normalization is fixed. The transformed Hessian is LHL and the strength multiplying the ordinary inverse Laplacian is b=Γ(E/m)²C. Let R be the rest Hessian and let d₋ and d₊ be the minimum and maximum eigenvalues of R⁻¹ᐟ² LHL R⁻¹ᐟ². The transformed kinetic energy lies between d₋ and d₊ times the rest kinetic energy for every shape.

For any fixed normalized shape shrink its size by s. The two terms become s²T and −sb|V₀|. Minimizing over s gives −b²|V₀|²/(4T). Comparing to rest and taking the infimum over shapes therefore gives

    Γ b²/d₊ ≤ |binding in motion| / (|binding at rest|/Γ) ≤ Γ b²/d₋.

This comparison requires a finite negative infimum in the chosen dilation-invariant domain. In three dimensions it holds on normalized finite-kinetic-energy envelopes. For example Cauchy–Schwarz and the translated Hardy inequality bound the Coulomb potential of unit density by twice the gradient norm. The latter inequality follows by expanding the square of ∇a + x a/(2|x|²) and integrating by parts. The energy is bounded below by a positive quadratic minus a linear function of that norm. Dilating any smooth nonzero test shape yields negative energy. The comparison does not by itself prove existence or stability of a traveling profile. At total action N, the kinetic term scales as N and attraction as N², so the optimized energy scales as N³. The derivative with respect to N gives the same moving-to-rest ratio for a stationary binding phase on this branch.

In the relativistic limit E/m→Γ and H→(c²/m)M/Γ. Thus d₋,d₊→1/Γ and b→1/Γ. Both bounds converge to one. The familiar contraction of the longitudinal coordinate was a change of variables here. It was not imposed on the optimizer. In the numerical panel the extremal bounds ranged from 1.00000001 to 1.00001967 at refinement 512. The bound is analytic, its tabulated endpoints use floating-point arithmetic.

## Independent numerical work

The code differentiates the magnetic band and transfer angle analytically. The characteristic determinant det(σI−A) depends on X,Y through 2cos(5X)+2cos(5Y). Its derivative in σ at the lowest root is the product of four signed gaps. Implicit differentiation gives the gradient and Hessian in band.py. The largest discrepancy against centered, extrapolated frequency derivatives was below 6.2 × 10⁻¹⁰. All 72 Hessians were positive.

A Gaussian density with covariance Σ gives a kinetic trace proportional to tr(HΣ⁻¹) and an attraction proportional to

    I = ∫₀^∞ dt / √det(Σ+tM).

After the linear change set W=LΣL, so the transformed denominator contains W+tI₃. For given eigenvalues the best orientation pairs the largest covariance with the largest Hessian eigenvalue. Indeed the trace is a weighted sum with doubly stochastic squared rotation entries and attains its minimum at the ordered pairing by the rearrangement inequality. The code optimizes three free eigenvalues Sᵢ in those axes. In common dimensionless units, dᵢ here are eigenvalues of (m/c²)LHL. We minimize Σdᵢ/Sᵢ−3b I(W,I₃), choosing the rest reference radius by units. Newton iteration in log variances solves

    dᵢ = 1.5 b Sᵢ² ∫₀^∞ det(W+tI₃)⁻¹ᐟ²/(Sᵢ+t) dt.

This positive solution is unique. The integral on the right decreases with every Sⱼ and is homogeneous of degree −3/2 in all S. Solving for log Sᵢ on the left by taking the square root of the inverse integral defines a contraction with absolute row sums 3/4 in log coordinates. A boundary with any S→0 has diverging kinetic term dominating the Hardy bound. Escape of a variance to infinity with the others bounded away from zero makes the attraction vanish by dominated convergence. An interior negative minimum therefore exists. We check all three directional residuals, the Hessian sign and the dilation identity 2T+V=0.

The code also differentiates I with respect to a speed parameter at fixed shape and vertex. This isolates the explicit propagator contribution to the field momentum. For the first band along W at nominal .9c the value of β ∂β log I was 2.84210. Direct angular integration of the momentum term, a differentiated determinant integral and finite differencing agreed within 1.3 × 10⁻⁸ in units of I. This is a check of the propagator term, not a measurement of the full momentum in interacting microscopic dynamics.

## Controls

Across both lowest bands, three directions and nominal .4c, .8c, .9c, the largest fractional binding errors at refinements 8,32,128,512 were .05500, .003370, .0002104, .00001315. Corresponding width ratio errors were .01427, .0008944, .00005592, .00000350. The width compares longitudinal RMS size with the quadratic mean of the two transverse sizes, divided by its own rest value and by 1/Γ.

At nominal .9c for the first band along W, replacing the propagator by an instantaneous field gave .30382 times the desired binding. Retaining propagation and replacing the stress by an energy-only source gave about 767 times the desired binding. The tensor case gave 1.000010. These numbers refer to the small binding correction to a carrier, never to its full frequency. The scale-free calculation assumes the action is sufficiently dilute for each case.

Run sh replay.sh in this folder with R250/stress available. The Gaussian and field checks follow protocol.md. The shape-independent bounds followed the numerical study. The R268 finite-transfer corrections do not change this leading dilute limit.
