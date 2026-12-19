# R357. Does spectral spreading survive energy accounting?

**Yes, but the size of the effect changes.** On eight fresh filtered random fields, the focusing law made the spatial distribution more concentrated and the free-mode distribution more spread out. The average increase in mode entropy was 1.486 nats with the original unit step and .676 nats with eight substeps. At the finer step the kinetic energy gain matched the loss of interaction energy to within .00017 per unit charge on average. Removing the magnetic twist preserved the qualitative effect.

This result concerns a chosen interaction and an ensemble biased toward low frequencies. Completely unfiltered launches showed no comparable change. The measured entropies can reverse direction even in the mean over seeds.

## What is conserved?

Use the independent complex positive-frequency branch of the R344 quartic graph with n=1 and 20³ sites. Let Θ be the operator with eigenvalues θⱼ=arccos z(λ(Yⱼ)), as in R352. Frequencies are angles per four-tick sample. For ρₓ=|ψₓ|² define

    Q = Σ ρₓ,
    K = ⟨ψ,Θψ⟩,
    U = −4g Σ [ρₓ−4 log(1+ρₓ/4)],
    E = K+U.

The continuous equation iψ̇=Θψ−gρψ/(1+ρ/4) follows by differentiating E with respect to ψ*. It conserves Q and E. The R352 map composes the potential half-flow, the free flow exp(−i d Θ), and the potential half-flow. Each potential half-flow multiplies ψₓ by exp[i d g ρₓ/(2(1+ρₓ/4))]. This map conserves Q exactly. The two parts do not commute. There is no reason for their finite-step composition to conserve E exactly.

R354 defines a discrete map at d=1. Its endpoint entropy measurements remain legitimate measurements of that map. Treating them as properties of the continuous Hamiltonian requires a step-size check. Also, projecting the free field to its positive branch introduces a nonlocal spatial operator. The nonlinear term is added, with no microscopic derivation from arithmetic.

## Held-out design and distributions

Use eight held-out site draws (35701–35708), each reused across all controls. Normalize to Q=8000. Compare the unfiltered Gaussian ensemble and one filtered by exp[−2(1−cos Θ)] before normalization. Evolve g=+.5 (focusing), g=−.5 and g=0. Repeat for the r=1 magnetic harmonic and r=0, which removes the twist at the same complex state count. The latter has a different free spectrum, so applying each operator's own filter need not produce identical initial fields. Run d=1,1/2,1/4,1/8 to fixed time 160. This gives 384 trajectories and 8,064 diagnostic snapshots, with eight independent site draws. All comparisons below use equal seed weight.

In site coordinates the occupations are ρₓ/Q. In a specified orthonormal free basis write pⱼ=|ψ̂ⱼ|²/Q. Compute Shannon entropy H=−Σ p log p in each representation. Further diagnostics use the kinetic-energy shares θⱼpⱼ/(K/Q) and the occupation shares in eight frequency bins of width π/8. There is no unique positive site decomposition of the total interacting energy in these diagnostics. Modal entropies depend on the basis in degenerate eigenspaces. Frequency-bin totals remove rotations within an exact degeneracy unless floating-point splitting straddles a bin boundary.

## Energy balance changes the interpretation of the coarse result

With charged filtered focusing, all eight fresh cases passed R354's joint thresholds at every step size. The spatial entropy of each run decreased by over .05 nats and the spectral entropy rose by over .05 nats. At eighth steps the mean changes were −.63683 and +.67562 nats, with sample standard deviations .0560 and .0886 across draws. Mean peak power rose from 8.38 to 46.21.

At unit steps ΔK/Q=.57895 and ΔU/Q=−.22002. The remaining .35893 is a change in the continuous Hamiltonian, about 62% of the kinetic gain. The split map at this step therefore gives a poor estimate of energy exchange in the continuous equation. This percentage does not estimate what fraction of the entropy change is numerical.

At eighth steps mean K/Q rose from 1.15321 to 1.40953 while U/Q fell from −.34591 to −.60239. Mean E/Q changed by −.000168. The largest sampled absolute E/Q change over seeds and times fell from .38087 at d=1 to .003993, .001052 and .000267 at the three finer steps. At the finest step this maximum was about .10% of the mean kinetic gain. The largest relative charge error over all runs was below 6×10⁻¹³.

The interaction explains how these changes can coexist. At g>0 the quantity ρ−4 log(1+ρ/4) is convex. At fixed charge, a redistribution that makes site powers more unequal in the sense of majorization lowers U. A nearly constant E then requires K to rise. A decrease in spatial Shannon entropy alone does not establish majorization. Here both energy changes were measured directly.

Endpoint mean spectral entropy changes at half, quarter and eighth steps were +.60867, +.60580 and +.67562. The eighth-step numbers should not be read as a precision estimate of an individual long-time trajectory. An exploratory average over t=80,88,…,160 gave +.59164, +.59158 and +.60567. Mean binned entropy changes at the endpoint were +.16507, +.15977 and +.16031. These tests support the joint direction of change. They do not establish pointwise convergence at time 160.

## Where the energy and occupation went

At eighth steps the combined occupancy in the upper two bins θ≥3π/4 rose from 5.51% to 20.66%. The lowest bin also grew from 6.96% to 8.04%. The kinetic-energy share entropy rose by .84959 nats. A larger mean frequency does not require all modes to move toward high frequencies.

A useful upper limit separates the increased mean frequency from increased evenness at a fixed mean. For a distribution p with μ=Σ θⱼpⱼ, solve for β so qⱼ=exp(−βθⱼ)/Z has the same mean. Expanding the relative entropy gives

    H(p) = log Z + βμ − D_KL(p || q).

The first two terms give the maximum entropy at that mean frequency. We solve separately for each realization by bisection. The upper limit increased by .79220 nats on average. The observed increase of .67562 nats therefore coincided with a **.11658 nat increase** in the shortfall from this maximum. This comparison uses the measured kinetic mean. It does not produce a canonical equilibrium distribution of the interacting system.

Mean modal entropy moved from 6.064 at launch to 6.871 at time 8, fell to 6.685 at time 16 and finished at 6.740. The exact split map preserves phase-space volume. Its fine-grained ensemble entropy on the charge sphere is invariant. Site and mode occupation entropies are different observations of a state, without any independent additive interpretation.

## Removing the twist and other controls

In the untwisted filtered focusing runs at eighth steps all eight passed, with mean site and mode changes −.56824 and +.61668 nats and ΔK/Q=.22896, ΔU/Q=−.22912. The largest sampled energy drift was .000281. Magnetic noncommutation is unnecessary for the observed effect in this comparison. The experiment retains other parts of the R344 operator and the imposed phase interaction.

At eighth steps no other group passed the two thresholds in any draw. With the twist and filtered defocusing the mean changes were +.06516 and −.08606 nats. The unfiltered charged focusing means were +.00095 and −.00780. On a uniform fixed-charge complex sphere both a unitary and a kick by a phase depending only on site power preserve the probability law. Unfiltered small sample changes are therefore expected. Under free propagation every modal power is constant, independently of the ensemble. The replay checks spectral entropy invariance to 10⁻⁹ in all linear cases.

## Independent modified-energy diagnostic

The symmetric split has a leading modified Hamiltonian E+d²E₂. Expanding exp(dL_U/2) exp(dL_K) exp(dL_U/2) through cubic order in the Lie generators gives

    E₂ = (d²/dt² U[exp(−itΘ)ψ] at zero)/12
         − (d²/dt² K[exp(−itV′(ρ))ψ] at zero)/24,

where V′=−gρ/(1+ρ/4) is the derivative of the local potential. The symbol d outside these derivatives is the numerical step. For y=Θψ the first derivative of ρ along K is 2 Im(ψ* y) and the second is 2(|y|²−Re ψ*Θy). The first term thus uses Σ [V″ ρ̇²+V′ ρ̈]. The second uses 2⟨V′ψ,ΘV′ψ⟩−2 Re⟨(V′)²ψ,Θψ⟩. shadow.cpp evaluates these expressions using the separate R352 operator builder.

On the first two filtered charged focusing draws, maximum sampled drift per charge of E at d=1/4,1/8,1/16 was .000950, .000242 and .0000607. The corresponding maxima for E+d²E₂ were .0000125, .000000599 and .0000000440. This supports the predicted change from second- to fourth-order drift at small steps. At d=1 the correction still left drift near .37. It does not repair the coarse test or guarantee long-time stability.

## Replay

Run ./cloud.sh for a fresh single-core simulation and modified-energy check on cloudml. The script stages the necessary source in a dedicated temporary directory, runs the numerics remotely and returns aggregate files. The original reference replay uses ./replay.sh and checks platform-specific hashes. The scripts need Python, clang++, system LAPACK and the sibling R344 and R352 files. Protocols distinguish the original comparisons and the modified-energy follow-up. columns.md defines file layouts. Last-bit and trajectory differences can arise on other compilers.

## Independent cloudml run

A full cross-platform rerun on cloudml used Linux clang++ with the NumPy Hermitian eigensolver on the same upper-triangle representation, because standalone LAPACK was absent. The same eight seed identifiers do not create additional independent trials. The two C++ standard libraries changed the ordering of normal variates within each complex site. Swapping the pair on Linux restored all sixteen charged launch diagnostic rows through the energy column within 1.02×10⁻¹³, compared with a maximum difference of 1.83 before swapping. The launch comparison is in cloud/order.txt. The full cloud run keeps Linux's own ordering.

At eight substeps the magnetic filtered focusing changes in site and mode entropy were −.61572 and +.62909 nats. The changes in K/Q and U/Q were +.24759 and −.24777. With the twist removed the entropy changes were −.56118 and +.58256. Both groups passed on every seed. Worst sampled drift was below .000272 for both. The independent modified-energy test at sixteen substeps gave corrected drift below 4.74×10⁻⁸. Files under cloud/ include the compressed raw snapshots, aggregate tables and a manifest for the uncompressed text.
