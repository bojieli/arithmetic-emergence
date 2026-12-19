# Weak pulse response without a counter

The spatial lattice with nearest and fifth links admits a carrier exp(2πij/5), where j is the X grid index. Its eigenvalue at zero envelope momentum is λ/d² with λ=.21591825714206947. The short X weight is Kₓ/d², Kₓ=λ/[2(1−cos(2π/5))]. The other short weights are K₀/d². In each direction the long weight is 1+K₀ minus the short one. Thus the smooth spatial operator on the carrier amplitude is D₁=λ−HΔ, H=1+K₀. On the cell mean it is D₀=−HΔ. The free wave operators are Lᵣ=∂ₜ²+α₂Dᵣ, α₂=1.0000092692679048, α₃=1.0017763368134887. These temporal factors are ⟨eʳ⟩⟨1/(eₜeₜ₊₁)⟩ from the free four-step oscillation e=(1,η,η,1), η=1+.04[−.8+.2 log(84.79318771573914)].

Let A=Re[X exp(2πij/5)] with complex X. The launch has X=.05√M times a width-12 Gaussian tapered between 2.5 and 3 widths, with Xₜ=−i√(α₂λ)X. Phase shifts act on X. For a real field the smooth quadratic force in units of γ α₃ is

    F(q)= q Dq + D(q²)/2.

Indeed Σ w[(qᵢ+qⱼ)(qᵢ−qⱼ)+(qᵢ−qⱼ)²/2] expands to this form. The filter is unity at leading smooth order. The bounded response differs at higher amplitudes. The calculation keeps the part of the signed-pulse response of order γ² times squared carrier amplitude. It omits the higher powers of the carrier, including saturation. A phase average removes odd orders. The stabilizer scales away in this limit.

Let B be the order-γ background mean, U the free plane pulse, Y the first-order induced carrier response, V the mean response to the generated field and Z the mean response through carrier feedback. Write L₀=∂ₜ²−c²Δ and c²=α₂H. The continuum equations are

    L₁ X = 0,    L₀ U = 0,
    L₀ B = α₃ { λ|X|²/2 − H[Re(X*ΔX)+|∇X|²/2] },
    L₁ Y = 2α₃ { λ U X − H[UΔX+XΔU+∇U·∇X] },
    L₀ V = −2α₃H [BΔU+UΔB+∇U·∇B],
    L₀ Z = α₃ Re { λ X*Y − H[X*ΔY+YΔX*+∇X*·∇Y] }.

The first generated equation follows from ⟨A D₁A⟩=Re(X*D₁X)/2 and ⟨A²⟩=|X|²/2. The others use F′(q)v=v Dq+q Dv+D(qv). The second harmonic of A generated at order γ has zero cell mean after multiplication by the uniform pulse, and therefore does not enter V. The measured correction is γ²(V+Z). In the code the additional legacy component repeats V after deleting the gradients in the source of B, to isolate the mean-source change.

The standing plane pulse is released at physical time 40 with zero initial velocity, width 3, center W=−20 and the same taper rule. Its two freely translating halves are analytic. The charged amplitude and background are computed radially. The induced response uses an axisymmetric cylinder of radius and half-length 84. The primary arrival fit projects the waveform change along the negative free time derivative orthogonalized against the free gain, in a ±5 time window at W=20, averaged over radius-2 disks. The normal tilt is c times the centered transverse derivative of that arrival fit. This response uses a weak expansion and external readout.
