# Why the scalar charge can equal a packet's total energy

## Analytical result in the limit of R404

Use the 625 real fields X with cell-averaged inner product, vacuum X=1 at infinity, and homogeneous quartic potential V. In units with speed one write

    e = (|X_t|²+|∇X|²)/2 + V
    jᵢ = −〈X_t ∂ᵢX〉
    Πᵢⱼ = 〈∂ᵢX ∂ⱼX〉 + δᵢⱼ[(|X_t|²−|∇X|²)/2 − V].

For a sphere centered at the source, define D_R=∫(x·j−〈X X_t〉) d³x over the interior. Momentum conservation gives d∫x·j/dt=∫tr Π−∮RΠ_rr. Integration by parts in the second term gives d∫〈X X_t〉/dt=∫(|X_t|²−|∇X|²−4V)+∮〈X ∂rX〉. The coefficient four follows from Euler's identity. Subtracting in three spatial dimensions gives an exact finite-volume identity

    E_R = dD_R/dt + ∮[RΠ_rr + 〈X ∂rX〉] dA.

For a static exterior X=1−Q/(4πr) in the vacuum direction, with positive amplitude there, the first surface term is Q²/(8πR), the second Q−Q²/(4πR), and the energy outside is Q²/(8πR). Consequently E_total=Q+dD_R/dt. If the enclosed motion repeats or the endpoint difference in D_R divided by elapsed time tends to zero, the time-averaged charge equals the rest energy, including binding. This is conditional. It neither proves a stable packet exists nor forces a radiating transient to have constant charge. It concerns active scalar mass. A dynamical two-body equivalence test needs the passive response separately.

## How radiation changes the prediction

In a purely outgoing radial vacuum exterior, define ρ=√〈X²〉=1−Q(t−r)/(4πr). At a fixed radius set M_R=E_R+Q²/(8πR). Since dE_R/dt=4πR² ρ_t ρ_r and ρ_r=Q/(4πR²)−ρ_t,

    dM_R/dt = −4πR² ρ_t².

This subtracts the propagating wave without counting the changing static exterior twice. For a general evolving internal pattern the relation has extra flux terms. We record them independently. The proposed late charge estimate is initial total energy minus the integral of this radiation signal through the measurement time. It has no parameter fit. Its comparison to Q uses the same detector to measure amplitude and time derivative. The independent interior energy and flux checks are essential.

## Method

The continuum subspace independent of the y and w residues is exactly invariant, leaving all 25 x and counter components. Use spherical symmetry in physical space, all nonlinear powers and the full remaining cell graph. Write u=r(X−1). Integrate the one-dimensional equation u_tt=u_rr−r grad V with a fourth-order centered spatial difference, odd extension at the origin, fixed initial exterior at the distant wall and velocity Verlet. Record every 0.5 time units. The grid ends at 920 or 1040 and the largest detector radius is 160. The continuum boundary is outside the domain of dependence through time 640. Comparisons with different outer radii check numerical contamination. Initial data come from the two R382 profile20.bin files. Their angular velocities are m times the sine quadrature. The scalar profile scales by the seed parameter. We compute total initial energy using radius 160 plus the exact static exterior energy. The preset amplitude-one carrier vanishes outside 80. A tail-free run has no initial exterior charge.

The initial test used steps (dr,dt)=(.5,.1),(.25,.05). results.txt records charge from amplitude, gradient and gradient plus time derivative separately. The latter subtracts the outgoing derivative. After inspecting the tail-free deficits we wrote pulse.md and tested additional seeds. The .125 spatial step rounds half-grid samples of the .01 input table upward. This changed initial energies by about 0.05%. pulse.txt retains those runs. An initial dt=.04 did not give the prescribed half-unit sampling and was excluded. We repeated with aligned steps (.2,.02),(.1,.02) for the main inference. All steps are in physical continuum coordinates, distinct from the original microscopic lattice spacing.

## Measurements

In the main window 320–640 at R=120 with no tail, the first packet gave Q/E₀=0.958816 and scalar radiation 0.041945 E₀. The second gave 0.968530 and 0.031989. The signed residuals Q/E₀+loss/E₀−1 were 0.000761 and 0.000518. Both fields arose from compact initial data. A zero initial scalar tail leaves a prepared coherent massive packet, so this does not demonstrate spontaneous formation from disorder.

At the same radius the new opposite-sign half-strength initial tails left Q/E₀=0.909315 and 0.930320. Scalar radiation accounted for 0.091212 and 0.070059. The adjusted predictions missed by 0.053% and 0.038% of E₀. Across all 12 preparations and three radii, 15 of 36 naive amplitude estimates missed the original energy by over 1%. After subtracting scalar radiation the largest absolute residual was 0.128% of E₀. The maximum over the 72 half-window estimates was 0.652%. These comparisons share trajectories and initial conditions. The radiation correction was motivated by the original deficits, then tested on additional seeds. No statistical confidence intervals are implied.

**Cancellation matters.** The strongest second-species run at R=80 gave a corrected charge error of only 0.069% of E₀. Yet the charge exceeded the directly calculated M_R by 0.724% while the radiation estimate exceeded M_R by 0.655%. The integrated flux in the internal pattern accounted for 0.654%. The smaller charge discrepancy understates time dependence and matter transport. Over the half windows the worst Q versus M_R difference reached 1.107%. Thus neither an exact instantaneous mass equality nor pure scalar emission is supported.

At dt=.02 the maximum dilation budget residual over both aligned radial grids and all windows was 1.25×10⁻⁵ in units of E₀. The integrated energy balance with the full flux closed to within 1.35×10⁻⁶. The first four columns of aligned.txt identify the run, radius, start and stop. The next is E₀. Remaining values are normalized by E₀. They give mean Q, mean cumulative scalar emission, charge discrepancy after correcting for scalar emission, Q minus M_R, M_R plus emission minus E₀, cumulative full outward flux, flux from internal variations, integrated energy closure error, and scalar emission through time 300. Use bash replay.sh in an isolated remote directory. Source archives are in round382/neutral. The .125 sensitivity runs retain the profile sampling issue above.

At dr=.1, halving dt to .01 on the two no-tail, two standard-tail and two stronger launches changed the corrected discrepancy by at most 8.51×10⁻⁶ of E₀ across 54 window/radius combinations. See half.txt and compare.txt. The integrated full-flux residual on those runs was below 3.33×10⁻⁷. The correction was computed from measured emission throughout each observation interval. It is a balance test rather than a forecast of emitted power from the initial conditions.
