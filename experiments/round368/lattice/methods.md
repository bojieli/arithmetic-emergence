# Microscopic test

## Evolution

Each real site has coordinates (x,y,w,z), with three periodic axes of side N and five internal labels z. N is a multiple of ten, with center (N/2,N/2,N/2). The generators X,Y,W increment x,y,w by one. Y also increments z by x modulo five. The two other generators preserve z. For each generator U define

    L_U = ∑ⱼ aⱼ (2−Uʲ−U⁻ʲ)/8
    G_U1 = (U⁵−1)/5
    G_U2 = (2−U⁵−U⁻⁵)/√300.

The absolute shifts j=(1,4,6,9,11,14,16) have a=(73920,13860,−9240,−2464,2016,264,−231)/78125. L=∑L_U, and G runs over all six rows. Exponents wrap periodically. In units with lattice spacing and the long-wave propagation speed both one, use

    c(q)=exp[tanh q+(tanh q)²/2],  v(q)=exp[tanh(4 tanh q)/2],
    F(q)=∫₀^q du/c(u),  Q=F(q),
    H=∑ [P²+qLq+v(q)∑(Gq)²]/10,
    q̇=c(q)P,
    Ṗ=−c(q)[Lq+∑G†(v(q)Gq)+v′(q)∑(Gq)²/2].

The label average in H and the canonical inner product are both normalized by five. P is conjugate to Q with this convention. Setting c=v=1 gives the free control. No projection or feedback enters the force. The test uses three spatial axes, the five-label extension and specific Hamiltonian coefficients as inputs.

For a step h, kick P by h times this force evaluated at q, with an initial half kick. When damping is active solve the additional velocity term −σP by implicit midpoint within each kick. Drift q by RK4 for q̇=c(q)P at this fixed half-step P. Integer-time P is the average across the full kick, or the exact input P at t=0. Diagnostics use q and this synchronized P. The combined step is second order. This is a numerical approximation to a continuous-time Hamiltonian. No exact time-discrete symmetry is presumed.

With boundary code 1 freeze all sites at r≥R_b=N/2−16 to their initial value with zero momentum. At smaller radii use σ=σ₀[max(0,(r−R_b+D)/D)]², D=1.25R, σ₀=.5 or .2. At r≤R_b−D the force has no damping. At all tested dynamic sponge sizes the charged matter taper ends inside R_b. The scalar tail remains nonzero in the frozen exterior on prepared runs. This holds a reference potential and can affect later phases. Code 0 is periodic and undamped everywhere. The energy change includes the pinned sites' share of interaction energy in the diagnostic. Export is integrated via hσP² at each full kick. Integer-time endpoint quadrature and numerical integration errors cause a small energy-balance mismatch. Damping is an exterior intervention and a measured loss does not by itself prove propagating radiation.

## Initial data and observation

The radial envelope u(ξ), normalized by ∫u²dξ=1, solves the ground branch of

    −u″−2 Wu=−3b u,  W(ξ)=∫u²(ρ)/max(ρ,ξ)dρ

by self-consistent tridiagonal diagonalization with zero endpoints, mesh .01 and outer radius 64. The raw fitted b=0.10851313728, RMS=4.635189789, residual norm 6.4×10⁻¹² after iteration. Use b=.108513 and ℓ=R/4.63519. The cell frequency m=.3594356706798569 is the square root of the smallest eigenvalue of H₁ in dress.md. Its normalized positive eigenvector v=(.81558409,.39410980,.10994889,.10994889,.39410980). With A=4π/(m³ℓ), tB=2mℓ²/b,

    ψ(r)=√[A/(4πℓ³)] u(r/ℓ)/(r/ℓ),
    s(r)=−m∫ρ² ψ²(ρ)/max(r,ρ)dρ,
    a(r,x)=√(10/m) ψ(r) v(x mod 5),
    q=s+a cos(2πz/5),  P=ma sin(2πz/5).

At r=0 use the first tabulated u(ξ)/ξ. Multiply ψ by cos²[π clip(r/R−3.5,0,1)/2] and restore the normalization ∫4πr²ψ²dr=A. Tabulate both profiles on a physical radial mesh .01 and interpolate linearly, continuing s with −mA/(4πr) outside the table. The unseeded launch sets s to zero only in the initial data. The periodic domain does not impose a Poisson equation during evolution. The initial P sign selects the positive-frequency exp(−imt) carrier. See dress.md and chirp.md for altered initial data.

All reported counter coefficients are normalized by five and use exp(−2πirz/5) in the forward transform. Here the index r denotes label harmonic, and elsewhere r denotes physical radius. For each positive harmonic r=1,2 define

    A_r = m |q_r|²+|P_r|²/m,   I_r=2 Im(q_r conjugate(P_r)),
    C_r = r Ω |Q_r|²+|P_r|²/(r Ω),   J_r=2 Im(Q_r conjugate(P_r)),
    Ω = m c(mean_z q),  V=C₁+2C₂,  J=J₁+2J₂.

For the free case Ω=m and Q=q. Compute Q using five-node Gauss–Legendre quadrature at observation and during changed preparations. V≥|J| follows directly from the arithmetic-geometric inequality. V weights the second counter harmonic as a component rotating at twice the local carrier rate. The mode near 0.416 is a reason this proxy can be imperfect. J makes no such frequency choice, but integer counter harmonics can mix modulo five and the physical equations have no general continuous U(1) symmetry. None of A,I,C,J,V is assumed conserved. Compare localization measures using a fixed denominator, e.g. J inside 2R divided by initial all-space J. This differs from normalizing by the remaining content after export.

Estimate frequency ω from a least-squares phase slope of the initial spatial carrier overlap

    Z=∑ √[5/(2m)] ψ v (m q₁ + i P₁).

The normalized detuning uses (2 asin(mh/2)/h−ω)tB. The relative error of an unwrapped phase becomes large after destructive interference. Interpret it only while the overlap remains appreciable. The leading envelope estimate is 3. An absorber, a spatially uniform scalar offset, envelope oscillations and finite-width corrections all affect this observable.
