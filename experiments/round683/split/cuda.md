# Implementing split damping

For radial evolution store uᵢ=r(Xᵢ−1). At each radius let P average over the internal labels, and let f=dt γ(r)/2 where the transverse velocity damping is γ(r). Compute the unmodified nonlinear acceleration Fᵢ from all labels, including the generated neutral source. Only velocity damping changes.

## Two-pass radial implementation

Compute the ordinary candidate vᵢ=(2uᵢ−(1−f)bᵢ+dt²Fᵢ)/(1+f) with b the old time level. Add the same correction f(Pv−Pb) to every vᵢ. This gives P v_corrected = 2Pu−Pb+dt²PF, while (I−P)v is unchanged. An equivalent single-reduction version accumulates P(v−b) during the update, before overwriting b, and broadcasts f times that value. This leaves both the freely moving neutral mode and its physical source intact. Interior f=0 needs no reduction except at the last two radial sites.

For CUDA choose one thread per radius looping through labels, or one cooperative block per several radii. Never let one label read another's partially updated old array. For a staggered implementation keep the previous mean or save a separate correction. Mean differences can be accumulated as displacements to reduce cancellation. Exact first kick damping correction is −dt² γ(P_initial−P_cell_average)/2 in the displacement update, where P_initial here denotes velocity. Omitting damping on the first kick matches R680/R654 to launch precision since the launch vanishes exponentially before the sponge.

## Local outgoing replacement

For k=N−1,N use second-order differences **for the scalar mean alone**. Elsewhere keep fourth order. Let L4 be the existing fourth-order operator with even reflection beyond N. Use μ=Pu, ν=Pb, m=Pv+f(Pv−Pb) and λ=dt/h. In addition to the above correction, replace m for the two outermost mean samples by

    m[N−1] += dt² ((μ[N−2]−2μ[N−1]+μ[N])/h² − L4 μ[N−1])
    m[N]    = (m[N] + dt² (2(μ[N−1]−μ[N])/h² − L4 μ[N]) + λν[N])/(1+λ).

Apply each change as a common shift of all candidate values at that radius. The N formula is the centered outgoing condition μ_t+μ_r=0 inserted into the ghost-corrected scalar acceleration. At the first kick halve the dt² Laplacian adjustments and use −dt² times mean velocity divided by h at N. The local rule is exact for static μ=constant and second-order accurate for a smooth pulse. It is not exactly transparent to the discrete fourth-order dispersion relation. For the discrete outgoing reference use the scalar extension in split.cpp mode 1 instead.

## Cartesian implementation

For the R675 scheme retain all face terms, including the outgoing monopole term in X−1. If f=f_volume+f_face, use the common correction f_volume/(1+f_face) times P(v−b). The mean then carries face damping alone and the other labels carry both damping terms. This removes sponge-induced neutral reflection but leaves higher angular harmonics and all massive components with approximate outer boundaries. If a candidate already uses a separate mean update, do not apply this correction twice. Check the ω=0 neutral driven solution and compare to a larger box with the same source.
