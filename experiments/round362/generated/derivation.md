# A plane source and an unforced probe

The Hamiltonian is

    E = ½Σᵢ exp(2a tanh qᵢ) pᵢ² + ½ qᵀ L q.

Set c(q)=exp(a tanh q), P=c(q)p and Q′(q)=1/c(q), Q(0)=0. The canonical equations in Q,P can be integrated as q̇=cP, Ṗ=−cLq. The law uses a=1, with a=0 as the linear null control.

## Spatial operator

Primitive X,Y,W shifts send (x,y,w,z) respectively to (x+1,y,w,z), (x,y+1,w,z+x) and (x,y,w+1,z). Labels z are modulo five. For each shift U define

    V=U⁵,    D=.12 U⁻⁴ + .96 U − .08 U⁶,
    L = Σ [(2−V−V†)/25 + 2−D−D†].

The spectral symbol of D at e^{ik} is e^{ik}(.96+.04 cos 5k−.2i sin 5k), of squared modulus 1−.0384(1−cos 5k)². Despite signed links, every directional stiffness is positive semidefinite. The first and second moments of the three D weights vanish. Along W the small-k stiffness is k²+O(k⁴). On the sector periodic in x with period five and independent of y, U⁵=1 in the first two directions and D=U there. The real-space transverse stencil is thus exactly the primitive X,Y graph. This sector is invariant under the nonlinear site law. The solver evolves every x,z value at every w in real space. There is no spectral filtering or mode-specific force. The small transverse period and the omission of nonsymmetric launches restrict the conclusion to planar data.

A transverse carrier of harmonic r and band j uses an eigenvector of the five-by-five matrix diag(4−2 cos(2πrx/5))−X−X† multiplied by cos(2πrz/5), normalized to unit RMS over x,z. Its frequency M is the square root of the eigenvalue. The axial envelope is cos⁴(πw/64) on |w|<32 and zero outside. The total initial kinetic energy of a source of peak RMS velocity A₀ divided by the transverse cell size is A=½A₀²Σ cos⁸(πw/64). The main A₀=.002 gives A=.000035. The axial phase is constant, displacement is zero, and the group velocity of the central carrier is zero.

## What the approximation predicts

Expand q=Q+a Q²/2+O(Q³). To second order

    Q̈+LQ = −a [Q LQ + L(Q²)/2] + O(Q³).

The term containing a total graph Laplacian sums to zero. For a slowly spreading, oscillating source the cycle average of the quadratic form Σ Q LQ equals its free energy to this order. In the long-wavelength plane approximation the average field therefore satisfies a one-dimensional wave equation of speed one with integrated source −aA. The retarded solution for a point plane at w=0 is

    Q(w,t) ≈ −a A max(t−|w|,0)/2.

Finite widths, spatial dispersion and the oscillatory source part smooth this signal. There is no exact causal cutoff at unit speed in this graph. The negative potential and inward force do not require an initial scalar displacement.

A small perturbation y=δQ obeys ÿ=−c L(c y)−(dc/dQ)(Lq)y. Away from the source a slowly varying, nearly linear field makes the last term small. The leading local dispersion is ω≈c√(M²+k²). At rest, the fractional clock change is aQ. Hamilton's ray equations give ẅ≈−a ∂_w Q. Consequently the predicted accumulated time shift and signed displacement for a cold point probe starting at distance d are

    Δτ ≈ −a² A max(t−|d|,0)²/4,
    Δw ≈ sign(d) Δτ.

The phase and centroid estimates check these predictions separately. The leading post-front gradient is a A sign(d)/2. From 144 to 192 at |d|=96 the reference shift at a=1 is −.06048. Local positive-going zero crossings of a delayed oscillator occur later by approximately −Δτ evaluated at the unperturbed crossing. This argument assumes a weak field, approximately harmonic source and probe, wavelengths large compared with the stencil, and no significant wraparound. It is an estimate of the sign and amplitude, not an exact relativistic law.
