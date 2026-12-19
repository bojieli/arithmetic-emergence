# R1184 · Can a finite-energy bond oscillator remove the speed split?

**Yes for a phase-sensitive bond in a specified energy range.** For linear displacement readout, keeping finite stiffness contrast while removing the split costs unbounded stored energy. Switching to a stiffness determined by oscillator angle permits finite stored energy, real energy exchange and a common nonlinear principal speed. It requires an additional constitutive assumption. Neither mechanism explains why all bonds have the same mean stiffness or why there is a fast time scale.

## Canonical rotation with a linear spring readout

Use the [R1179](../../round1179/limit/report.md) spatial field X with velocity v, strain g=GX+boundary, site energy U, and P the projector removing the label mean on each bond. Put one ordinary canonical pair q,p per bond and label. Define

    E = Ω(q²+p²)/2,    C = P(g²)/2,    k = B+Pz,
    H = ‖v‖²/2 + U(X) + B‖g‖²/2 + ΣE + ⟨C,z⟩.

Here k is stiffness, B is constant and products within vectors are componentwise. With z=κq the evolution gives q̇=Ωp, ṗ=−Ωq−κC. The mean oscillator decouples. This version has one temporal frequency and P acts across labels on a single spatial bond. R1179 has a graph spectrum and a graph-local bracket. The static response is directly comparable.

Completing the square gives oscillator center −κC/Ω and a slow energy correction −χ‖C‖²/2 with χ=κ²/Ω. Thus the reduced stress is (B−χC)g. Around uniform slope s, the squared spatial principal speeds are B and B−χs². For B=.95 and s=.5 the mean speed is .974679. The contrast speed for κ=1 is .974429 at Ω=512 in the reduced equation and approaches .974679. For κ=√Ω it remains .836660, as in R1179.

For a free canonical oscillator of radius r producing amplitude A=κr,

    χ E_background = A²/2.

The same bound holds for any projected unit contrast direction using its free amplitude and the total energy in the participating pairs, by Cauchy–Schwarz. At fixed A a vanishing response therefore requires diverging stored energy for this linear readout. With κ=1 the initial field energy including coupling remains bounded after subtracting the initial oscillator energy. The individual energy change obeys ΔE=−[Cz]₀ᵗ+∫ Ċz dt and stays bounded on fixed smooth intervals. Subtraction does not remove the need to prepare a reservoir proportional to Ω. Keeping energy bounded with κ fixed instead loses the contrast.

For the averaging estimate let y=z+χC, w=κp. Then ẏ=Ωw+χĊ and ẇ=−Ωy. On a fixed grid near a bounded slow trajectory, Ċ,C̈ are bounded for bounded y,w. Integration by parts in the rotation gives free motion plus O(χ/Ω), and the integrated fast stress is O(1/Ω). The R1179 stopping and Gronwall argument applies for bounded χ and an adequate stiffness margin. The affine spring law can be smoothly cut off below k=.1 outside this regime.

## A finite-energy alternative

Set r=√(q²+p²) and z=f(E) q/r. Take f=a for E≥E*, and smoothly bring it to zero for E≤E*/2 with 0≤f≤a. Define z=0 at the origin. This is smooth for each Ω. B>2a guarantees positive stiffness. The Hamiltonian is even in momenta, with ordinary time reversal. In canonical coordinates θ=atan2(−p,q), I=E/Ω, throughout the constant-amplitude region,

    θ̇ = Ω,    Ė = Ω C a sin θ,    z = a cos θ.
    E(t)−E(0) = −[Cz]₀ᵗ + ∫₀ᵗ Ċz du.

The field can change the action while the angular velocity is independent of load. The stiffness trajectory is therefore equivalent to a prescribed rapid modulation for as long as the energy margin holds. No cancellation term was added to the field energy.

For any fixed grid and interval [0,T] with bounded constant-B solution, bound |C| and |Ċ| on a fixed tube around that solution by L and D. Prepare each E(0)>E*+a(2L+TD), independent of Ω. Until first exit, the energy identity prevents leaving the plateau. Integrating the fast force −G*((Pz)g) by parts uses the primitive a sin θ/Ω and only g and Gv. The integrated error is O(1/Ω), hence the field stays in the tube by Gronwall for sufficiently large Ω. The same averaging holds for field variations at fixed phase and initial energies, since the phase does not respond and the linearized coefficients are bounded. The limiting nonlinear field equation has stress Bg and retains the full onsite U. Its continuum principal speed is √B for every smooth background. The proof also works for distinct fast rates with a growing minimum and bounded fixed amplitudes. Replacing P by a fixed bounded incidence map and C by its adjoint applied to g²/2 gives an internal graph-local phase variant if desired.

**Sensitivity.** The phase rule is special. At bounded energy, r=O(Ω⁻¹ᐟ²), so any readout with uniformly bounded Cartesian gradient loses its oscillatory contrast. The saturated phase readout has gradients of order √Ω at generic angles. For general smooth f, freeze a small load C=c. On a regular circulating orbit of energy K=E+c f(E)cos θ, one has E=K−c f(K)cos θ+O(c²), and the time weight is proportional to 1/(1+c f′(E)cos θ). Expanding the normalized time average of z gives

    average z = −c f(K) f′(K) + O(c²).

The radial response survives even as Ω grows. For f=√(2E) it reproduces χ=1. Exact saturation over an interval tolerates changes in initial energy, frequency and phase, but generic radial perturbations restore a split. There is no inference of generic emergence or of a uniform all-time energy margin. These are ordered limits at fixed spatial grid followed by a continuum interpretation of the reduced equation. A microscopic front speed and a simultaneous grid and frequency limit remain unproved.

## Numerical control

The [protocol](protocol.md) uses the R1179 five-label field at finite strain and random phases. The [solver](verify.py) integrates the canonical Cartesian equations, including both derivatives of z. All three cases start with identical k. Entries are maximum sampled velocity errors through T=3 against the indicated slow reference. The last column checks the alternative reference at Ω=512.

| Readout | Energy per pair at launch | Reference | Ω=32 | Ω=128 | Ω=512 | Other reference |
|---|---:|---|---:|---:|---:|---:|
| q | .01125 Ω | B | .021968 | .005554 | .001391 | .109161 |
| √Ω q | .01125 | Softened | .021520 | .005446 | .001361 | .109582 |
| .15 q/r | .5 | B | .021455 | .005476 | .001371 | .109314 |

Across five rates, fitted displacement error powers were 1.032, 1.034 and 1.034. Velocity powers were .996, .996 and .993. The phase run retained at least .48962 sampled energy against E*=.25, with individual energy changes reaching .010997. All sampled stiffnesses exceeded .73. Maximum absolute total energy drift was 1.45×10⁻⁶ or less, below 4.1×10⁻⁹ on tighter Ω=512 repeats. Tightening changed the four final error measures by less than 8×10⁻¹⁰ relative. Sampled margins are numerical checks. Replay with `sh replay.sh` in this directory. See data (`results.csv`) and log (`replay.log`).

## Follow-up with smooth radial dependence

After the three initial runs, I replaced the exact plateau by

    z = a q / √(q²+p²+2/Ω²),    f(E)=a √(E/(E+1/Ω)).

At any fixed positive lower bound on E this has f=a+O(1/Ω), f′=O(1/Ω) and f f′=a²/(2Ω(E+1/Ω)²). The exact bound on ΔE above still holds, since d(E+Cz)/dt=Ċz for any autonomous readout. On the same tube θ̇=Ω+Ω C f′(E)cos θ=Ω+O(1). Thus cos θ=(d sin θ/dt)/Ω+O(1/Ω), which gives the same slow field convergence by integration by parts. This argument applies to any bounded readout of this angular form with f uniformly close to a and f′ uniformly small at those rates. It removes the need for an exact plateau. A shrinking regularization scale relative to the oscillator radius and a positive energy margin remain additional assumptions. This argument covers the slow trajectories. No tangent convergence estimate is claimed for the smooth variant.

The regularization slightly reduces the initial contrast by a factor √(.5/(.5+1/Ω)). At Ω=32,128,512 the sampled maximum velocity errors against constant B were .020815, .005433 and .001368. The fitted displacement and velocity powers were 1.024 and .983. The sampled energy per pair stayed above .4899. The smooth control is included in the replay and data.
