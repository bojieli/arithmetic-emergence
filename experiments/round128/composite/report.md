# Relativistic free waves can give a nonrelativistic binding phase

At v/c=.68, the predicted ratio of the **binding contribution** to the phase rate along the moving trajectory to its value at rest approaches 8.77794 for the dilute affine interaction. Common relativistic time dilation predicts .733212. The free carrier obeys the latter prediction in the continuum approximation. The binding contribution is small and negative, so a larger ratio means a larger downward correction. This is a leading-order prediction of the traveling-envelope reduction. No moving microscopic bound trajectory has been exhibited.

## What clock is being compared?

Use a single complex wave branch with conserved envelope action and reference frequency Ω(k)=√(m²+c²|k|²). We write m for the rest frequency, not the counter modulus. The phase along a ray with velocity v advances at Ω−v·k. A translated bound solution is stationary in the functional E−v·P at fixed action, where P is total momentum including the propagating mean field. The Lagrange multiplier is the phase rate in these coordinates. Subtract the free value m/Γ with Γ=(1−v²/c²)^(−1/2). If every internal frequency transforms by 1/Γ then the difference must transform this way as well. An actual differential measurement would also have to remove the free carrier with adequate precision.

At the central momentum k=mΓv/c² the first derivative of Ω−v·k vanishes. Its quadratic coefficient relative to D=c²/(2m) is 1/Γ transversely and 1/Γ³ longitudinally. For a translating scalar field the time derivative is −v∂z. Eliminating its canonical momentum in E−v·P changes the gradient cost by a factor 1−v²/c² along z. The affine edge interaction changes the *whole* squared frequency by a common fractional amount at fixed momentum in the weak smooth limit, so its first frequency derivative divided by its rest derivative is A=Γ. For a scalar that changes only the squared rest frequency the derivative ratio would instead be A=1/Γ.

## The traveling equations

Use the units of [the radial solver](../../round125/dilute/report.md). Write z′=Γ(z−vt) and use ψ=√Γ a(x,y,z′) for the envelope magnitude. Then the total action is unchanged. The mean field b carries no amplitude prefactor under this coordinate change. The moving interaction energy in E−v·P is −A∫b|a|². The wave gradients, field gradients and local sixth power all carry a common prefactor 1/Γ. Thus after multiplying the whole binding functional by Γ,

    E′ = ∫ [ |∇a|² + |∇b|²/2 + N⁶ b⁶/6 − j b |a|² ],     j = Γ A.
    −Δa − j b a = μ′ a,              −Δb + N⁶ b⁵ = j |a|².

The binding phase correction is proportional to μ′/Γ. It is a constrained derivative, distinct from total energy per action. A mass-only coupling gives j=1, so the rest profile solves these equations in the rescaled coordinates. For the affine interaction j=Γ². Simply contracting the rest solution leaves a scalar equation residual (1−j)|a|² and a spatially varying wave residual (1−j)ba. Changing a constant phase rate cannot remove both.

Let (a₀,b₀) solve the unit-coupling equations at action parameter N′=N j^(4/3). Then a=j³a₀(j²r), b=j³b₀(j²r) preserve the norm and solve the traveling problem with μ′=j⁴ μ₀(N′). Each Laplacian brings j⁴ while the nonlinear term acquires an extra j⁸. Consequently

    binding rate ratio = Γ⁷ μ₀(N Γ^(8/3)) / μ₀(N).

For fixed subluminal speed and N approaching zero the ratio approaches Γ⁷ on the branch computed here. The transverse radius ratio approaches Γ⁻⁴. Longitudinal size carries an additional 1/Γ. The mass-only control has no transverse contraction and exactly the 1/Γ phase law at this order.

## Checks and limitations

The Newton calculation advances j directly at fixed N on the unchanged radial grid. A second route holds j=1, changes N and applies the rescaling above. The two routes share a discretization. Across 60 settings the maximum discrepancy in normalized energy, frequency, size and peak was below 3×10⁻⁸. Halving the logarithmic step from .02 to .01 changed the phase ratios by at most 1.7×10⁻⁵ fractionally. At .68c, N=1 gives 5.20724, N=.5 gives 8.40843 and N=.0625 gives 8.777938. The linear-field reference gives 8.777940. There was no fitting of moving radii. The control's equality is an algebraic identity, not independent empirical evidence.

This uses a smooth scalar mediator, weak field, narrow branch, isotropic continuum Hessian, leading adiabatic energy and a fixed velocity away from c. At fixed N the microscopic amplitude must also remain weak after contraction. These conditions need separate verification. Taking v to c at fixed rest profile is unjustified. A more complete coupling could involve momentum currents, stress or an entirely different interaction. The mass-only control would also remove the leading coupling of a massless wave and therefore leaves light as a gravitational source unexplained.

Run sh replay.sh. Source generation reuses the discrete radial Newton operator from round125/dilute. The archived JSON retains each velocity, control, radius, residual and similarity comparison.
