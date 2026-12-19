# Is a directional frequency difference evidence of unequal limiting speeds?

No. The earlier mixed derivative example distinguished two wave laws at fixed, marked wave number. It also identified the zero-wave-number frequency with a resting frequency. Here the group velocity at zero wave number can be nonzero. That distinction matters even in the continuum.

## Open chain

Use the signed mixed derivative in the round 21 constraint study. Write $B=2πr/12$, $J=\sin(Bh^2)/h^2$, $C=4\sin^2(Bh^2/2)/h^4$, $a=ρhJ$, $ρ=1/2$ and $q=kh$. For one harmonic the nearest-neighbor coefficient for the forward hop is $-(1+ia)/h^2$. Set $θ=\arctan a$ and $R=\sqrt{1+a^2}$. The exact dispersion is

$$
ω^2=1+C+4\sin^2(q/2)/h^2+2a\sin(q)/h^2
=F+4R\sin^2((q+θ)/2)/h^2,
\qquad F=1+C-2ρ^2J^2/(1+R).
$$

The rephasing $ψ_j=e^{-ijθ}χ_j$ makes the open chain symmetric. At fixed r the continuum law becomes $ω^2=1+(1-ρ^2)B^2+(k+ρ B)^2$. The slope of the high-momentum continuum branch tends to one in magnitude. The minimum occurs at $k=-ρ B$. If the internal phase is physically marked at every site, measuring the original k remains meaningful. This rephasing is a change of variables within a single harmonic, with no claim that all possible interactions and detectors respect it.

## Ring

For N sites on a ring the transformed boundary condition is $χ_{j+N}=e^{iNθ}χ_j$. A single-valued rephasing on the ring removes the twist only for integer total turns. Define δ as the signed distance from $Nθ$ to the nearest multiple of $2π$. At circumference $L=Nh$ the lowest squared frequency exceeds F by

$$4R\sin^2(δ/(2N))/h^2\longrightarrow
\operatorname{dist}(ρBL,2π\mathbb Z)^2/L^2.$$

At r of one and L of 12, the limiting phase is π and this penalty is 0.06853892. Doubling L makes the limiting phase a full turn and removes the penalty. At L of 12 the same cancellation occurs for every even r in the limit. The phase thus measures the internal integer modulo two in this chosen geometry. The coupling and circumference are supplied. A vanishing penalty alone cannot determine either of them.

## Checks

For 84 combinations of mesh, harmonic and circumference we applied the complex spatial operator directly to open and periodic eigenvectors and enumerated every ring momentum to check the minimum. At r of one and spacing 1/128, the squared frequency difference between k of +1 and −1 is 1.047187. Centering the same pair on the exact minimum leaves less than $10^{-10}$ across the sweep. Ring penalties at lengths 12 and 24 are 0.06853885 and $1.33\times 10^{-13}$. These are spectral calculations with fixed boundaries. No source dynamics are inferred.
