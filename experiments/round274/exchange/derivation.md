# The resonant coefficient from identical inputs

For one real massless scalar, interchange of two inputs cannot change its mixed derivative. Write p and q for vectors and p² and q² for their squared lengths. Propagation of a scalar in the full weak metric with curvature coefficient ξ would give the spatial vertex

    H(p,q)=p·(p+q)+ξq².

Exchange changes this by (1−ξ)(p²−q²). If both roles describe the same field, only ξ=1 can represent a nonzero response of this form for arbitrary momenta. The charged and neutral fields are distinguishable, so this argument does not constrain a charged probe in a neutral background. The inputs in a signed mixed derivative commute even there. Assigning a different momentum to each species is a different preparation.

A second argument does not assume the curvature representation. Normalize a small field variable u so the full squared characteristic speed is c²(1−2u) at linear order, and set g=1 for full and 0 for blended. Take the local cubic action density

    2L=(1+a u) uₜ²−c²(1+b u)|∇u|²,      b=a−2g.

The speed shift fixes b−a. This action restricts attention to one field, two derivatives, spatial rotation symmetry, parity, time reversal and no potential at cubic order. The Euler equation, expanded on free incident waves, gives

    uₜₜ−c²Δu=c²(b−a)uΔu−a uₜ²/2+b c²|∇u|²/2.

For two positive-frequency real inputs, the launch term in the upper spatial cosine in units of c² times their amplitude product has coefficient

    Hₐ(p,q)=g(p²+q²+p·q) + a (|p||q|−p·q)/2.

This expression is symmetric for all a. A local change of field at quadratic order shifts a and b equally. On the massless co-propagating resonance the last term vanishes. The remaining coefficient is fixed by the characteristic speed response and the cubic action assumptions. Away from resonance, comparing the same untransformed output across such changes has no invariant meaning. In the simulation the measured variable is specified by the microscopic update and corresponds to a=0 in the smooth limit.

For the lattice test let E be the interaction eigenvalue, λ the free one and D the neutral filter at λ. The neutral upper cosine coefficient is DₚD_qDₚ₊q(Eₚ+E_q+Eₚ₊q)/2. Both permutations contain the same factors, with a sum over axes inside each eigenvalue. The charged coefficient is D_q(Eₚ−E_q+Eₚ₊q)/2, using the charged eigenvalues at p and p+q. In units n²/(W k₀²) this tends to μᵣ/(W k₀²)+g p·(p+q) with momenta expressed in integer bins. Cases with a co-propagating pair and cases with a counter-propagating pair use the same spatial stencil. The independently checked temporal resonance in R272 concerns the co-propagating subset.
