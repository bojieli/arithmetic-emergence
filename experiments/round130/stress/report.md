# Can the twisted scalar wave supply a conserved stress tensor?

**Yes for the linear wave, with a qualification about what energy the tensor counts.** We constructed an exactly conserved, symmetric quadratic tensor of finite range on the visible grid. It gives the usual discrete energy for the neutral autonomous wave. In the twisted sectors its normalization depends on the band. The construction does not supply a dynamical tensor field, a universal coupling or a conserved stress for interacting bound states.

## Why the obvious momentum fails

Each site carries a periodic counter. A positive Y step at X=x adds qx to that counter. The wave operator uses the unit and fifth powers of these moves. A unit X shift and a unit Y shift performed in opposite orders differ by a counter rotation. The spatial Laplacian therefore need not commute with the difference used to measure transverse momentum.

For an autonomous wave let L be the positive Laplacian, D a skew difference operator and J the applied source. A local balance law for the momentum derived from Du has an extra term

    ½ u [D,L]u.

This term was measurable for both transverse unit shifts. It vanished for the axial direction. The fifth shifts worked for five counters but failed for the first harmonic of 25 counters. Replacing the X translation by a step accompanied by a counter shift qy and taking the Y translation without a counter shift makes both commute with L. The resulting momenta are conserved. They need not equal the transported energy current.

We tested 572 combinations of shifts, field sectors and sources on explicit counter graphs. Keeping the extra term gave maximum local residual below 3.18 × 10⁻¹⁴. Omitting it gave errors up to .2253. The ordinary energy flux in X also had nonzero integrated momentum drift on some unforced trajectories.

## A symmetric construction

For two wave phases p and q let k be the staggered derivative at their sum. A free component satisfies a scalar frequency equation F(p)=0. Choose a finite difference vector j such that

    F(p) − F(q) = Σμ kμ jμ(p,q).

The construction uses even lattice dispersion polynomials. The [derivation](methods.md) gives their finite stencils, including the fifth-link contribution. The stress contribution from the ordered pair of amplitudes is

    T^{μν}(p,q) = jμ(p,q) jν(p,q) / 4.

It is symmetric and its divergence is exactly zero when both waves satisfy the free equation. For a forced field the same formula gives the exchange term. A direct real-space calculation with random neutral waves and applied forces agreed with the local exchange law to 2.36 × 10⁻¹⁴.

A charged wave has several internal components. We eliminated those components using the determinant of their linear equations. This gives a scalar F for each counter harmonic at the cost of a longer stencil. We also eliminated the four temporal phases of the alternating checker. Both the sampled equation and its lift back to the original ticks obey the conservation identity. The largest normalized divergence in the determinant tests was 2.12 × 10⁻¹⁴. Recombining the actual five-component magnetic eigenvectors gave errors below 8.73 × 10⁻¹¹.

## The price of the determinant

An energy density should count the energy of different waves consistently. Here the diagonal energy of each free mode picks up the squared product of its spectral separations from the other modes. It can vanish at a degeneracy. In the five-counter example a local polynomial adjustment equalized the energies at zero cell momentum. Across the tested nonzero momenta the largest residual was .115% at ε=1/128 and .0287% at ε=1/256. On the original coarse lattice the adjustment failed badly. Conservation alone does not fix the energy weights.

## Can it source the proposed tensor field?

The [independent gauge calculation](../constraint/report.md) accepted all nine nonzero, conserved transfer samples from this study. The three deliberately forced transfers violated its source constraint. Three spatially uniform energy samples were conserved but failed the additional periodic mean condition. A positive uniform source still requires a different background treatment. The tensor calculation adds new field variables to the model.

[Proofs, conventions and replay](methods.md) · [Initial plan](protocol.md) · [Normalization test](tensor.md) · Source samples (`sources.json`)
