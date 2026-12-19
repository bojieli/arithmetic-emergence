# R1235 | Pulse energy and time resolution

## Actual energy and the denominator in infinite space

[energy.py](energy.py) integrates angular plane waves at longitudinal coordinate x and transverse radius s. The phase is kμx−ω(t−128)−HΔ/2 with H=m²/(ω−ckμ). Use transverse Bessel factor J₀(ps), p=k√(1−μ²). If U=(ρ²−1)H/2, the time derivative brings down −i(ω+U), the longitudinal gradient times c brings down i(ckμ+U), and the radial transverse derivative replaces J₀ by −pJ₁. After rebuilding each field, integrate the squared energy vector over the detector sphere. The cylindrical energy integral has weight s ds dx/4 after normalization by 8π. Quadrature splits x at the three moving pulse knots. No aperture is used for the denominator.

For the total energy, use transverse Parseval first. At fixed p, write M²=m²+c²p² and b=m²/M². Let F(T,X) denote the free longitudinal sector after the angular integration is rewritten in axial and transverse momenta, with Hankel convention q=∫p dp J₀(ps) F. The sector uses T=t+bΔ/2 and X=x−cbΔ/2. The free density and current are

    e=|F_T|²+c²|F_X|²+M²|F|²,    j=−2c² Re(F_T* F_X).

Its conserved charge on the curved slice of fixed laboratory time is ∫(e X_x − j T_x)dx, since e_T+j_X=0. The integrated charge equals incident energy. Subtracting this reference density from the actual laboratory density cancels everything outside the pulse. With a=b(ρ²−1), chain rule gives the total ratio

    E = 1 + (1/8) ∫ p dp ∫ dx a [(1+a)|F_T−c F_X|² + M²|F|²].

For example, F_T−c F_X multiplies the plane amplitude by −i(ω+c kμ). Integrate the compact x term on two halves of physical length 32 and p=.2 sin θ, 0≤θ≤π/2. Each longitudinal momentum integral covers the band chord. This avoids a long-tail finite-box denominator.

An independent [source calculation](source.py) integrates E′=∫ 2m²ρρ_t|q|² d³x/(8π) through time with a different spectral quadrature and Simpson integration at unit cadence. The largest discrepancy (`source.csv`) is below 1.5×10⁻⁷. The main detector uses 22 radial and 13 angular nodes, 11 per x segment and 7 for transverse radius. The denominator uses 22 angular-transform nodes, 44 axial momentum nodes and 10 per pulse half. The check raises these counts to 32,18,16,10 and 32,64,16 respectively at every fourth time unit. Maximum energy or ratio changes are below 2.2×10⁻⁸ for the adapted spectra.

## Bridging sampled times

The continuous-time test is for local energy L minus half the current total E. It assumes the accuracy of the numerical quadratures, without interval arithmetic. The following conservative derivative bounds prevent missing a narrow excursion between samples.

For the total ratio write l=min(1,r), s=max(1,r), and let d and e bound |ρ_t| and |ρ_tt|. The quintic gives d=c |r−1|·1.875/32 and e=c² |r−1|·(10/√3)/32². By the work equation |E′|≤2d E/l. The samples bound E by 1.23, so within .125 units use E* = 1.23 exp(2d·.125/l). Differentiating the work equation and applying 2mρ|q q_t|≤m²ρ²|q|²+|q_t|² gives

    |E″| ≤ 2 E* [(d²+s e)/l² + m s d/l].

For L, translate the ball without changing its radius and remove the common exp(−imt) phase of the energy vector. The displacement x_c=cδ obeys |δ′|≤b₀=|r²−1|/(1+r²) and |δ″|≤g=4s(1+b₀)d/(1+l²)². Put D=1+b₀, K=.2 and ω*=√(m²+c²K²). The scalar wave integral has absolute amplitude bounded by A=√(2K³/(3π))/m by Cauchy–Schwarz using unit norm for v. For each plane wave bound H by H*=ω*+cK. Set

    U₀=|r²−1|H*/2
    U₁=s d D H*
    U₂=[(d²+s e)D²+s d g]H*.

These bound U and its first two derivatives in the translated aperture. The remaining phase speed and acceleration are bounded by

    P=ω*−m+cK b₀+D U₀
    J=(cK+U₀)g+D U₁.

The energy vector multiplier norm and its first two derivative norms have bounds

    Z=norm(ω*+U₀, cK+U₀, m s)
    Y=norm(U₁,U₁,m d D)
    X=norm(U₂,U₂,m(e D²+d g)).

The product rule, triangle inequality, and volume divided by 8π then give

    |L″| ≤ (24³/6)·2A² [(Y+ZP)² + Z(X+2YP+Z(P²+J))].

The stored Legendre profiles have squared norms within 10⁻¹³ of unity. A 10⁻⁹ relative inflation would have no practical effect. [bound.py](bound.py) implements these formulas. [certify.py](certify.py) subtracts h²(|L″|+|E″|/2)/8 from the smaller margin at each endpoint. If that leaves less than .003 with h=.25, resample at h=.0625 on that interval. There are 1140 additional evaluations. After subtraction, the smallest remaining margin (`bound.csv`) across the four mode and pulse combinations is .00302. This addresses time interpolation for the half-current criterion. The separate ratios to incoming energy in the report describe the sampled series.
