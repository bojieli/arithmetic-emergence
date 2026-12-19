# Explaining the sign reversal of the sampled energy

The instantaneous Hamiltonian of a finite disturbance minus that of a separately evolved checkerboard can cross zero while the packet is still present. This motivates two different questions. Can we predict the sign change from the initial data? Does the detector define a positive conserved particle energy? The first question is accessible to a weak-amplitude calculation.

## An exact decomposition

Let u=σU+δ, where σ is the spatial checkerboard, U the scalar background trajectory and δ the disturbance. Let L be the positive spatial Laplacian with Lσ=Cσ, C=12(1+κ). Write the instantaneous Hamiltonian in terms of centered time differences v and the on-site force F=−V′,

    H=½⟨v,v⟩ + ½⟨u,Lu⟩ + Σ V(u) ΔV.

Use the spatial cell volume ΔV=0.008 in each inner product, summing every counter copy. Then the Hamiltonian difference is exactly

    ΔH = U̇ Ṁ + (CU−F(U)) M + R,
    M = ⟨σ,δ⟩.

Dots denote centered differences. R comprises the kinetic and bond energies of δ plus the Taylor remainder of V after removing the constant and first-order terms at the background. The M here is a signed spatial projection, distinct from the nonnegative local counter weight in the packet tests. The two terms linear in δ need not vanish after launch. The time-discrete evolution does not conserve this sampled Hamiltonian exactly.

## Why the linear terms matter even at weak amplitudes

The initial perturbation is a pure first harmonic in the five counter copies. Its sum over those copies vanishes exactly, so M=0 on the two initial slices. The first-order wave δ₁ stays in that sector. The first nonzero checker projection arises from the second derivative F″(σU)=0.2σ/U. Thus at second order

    Mₙ₊₁ = [2+h²(F′(Uₙ)−C)]Mₙ − Mₙ₋₁ + (0.1h²/Uₙ)⟨δ₁,δ₁⟩ₙ,
    R ≈ ½⟨δ̇₁,δ̇₁⟩ + ½⟨δ₁,(L−F′(U))δ₁⟩.

Both the induced checker contribution and the direct quadratic term scale as the squared packet amplitude. Reducing the launch amplitude does not make the first negligible compared to the second.

The [initial calculation](protocol.md) uses a single central spatial eigenvalue and propagates its scalar linear mode with the exact two-slice Floquet ratio. The initial squared norm is calculated analytically from the Gaussian sums on the actual lattice. At every step the forcing is the launch norm multiplied by the mode's squared amplitude. No measured energy, phase, amplitude or speed is used as a scale.

## Independent finite-width calculation

The [additional test](bandwidth.md) resolves the momentum spread of the Gaussian and its displaced prior slice. In the first counter harmonic the x residue modulo five is retained, while the remaining translations can be diagonalized. The CPU calculation projects the launch onto five-component Bloch vectors at each retained momentum. For x, y and axial phases p, r, s per lattice site, define

    D = 2(3−cos 5p−cos 5r−cos 5s) + 2κ(1−cos s).

On component j=0,…,4 the lower-band spatial operator is

    (Lψ)ⱼ = [D+κ(4−2cos(r+2πj/5))]ψⱼ
              −κ[exp(ip)ψⱼ₊₁+exp(−ip)ψⱼ₋₁].

For the upper carrier we remove its parity sign and use CI−L instead. We propagate each five-component vector with the actual background derivative. Parseval's identity gives the three quadratic sums entering the forcing and R. Taking real waves over five counter copies gives the factor 5/2. The calculation retains momenta within six standard deviations in each direction, then repeats with seven. The code checks the omitted initial squared norm by comparison with the direct finite lattice sum.

This second calculation followed inspection of the single-mode result. The temporal formula and observation windows are unchanged. The larger-box measurements in round 90 reuse the same packet family, so they are a volume test rather than independent physical evidence.

## Findings in the weak regime

All seven weak trajectories passed the single-mode RMS test when errors were divided by the predicted initial energy difference. The lower-band packet's signed excess reached −12.63 times that scale, with a predicted minimum of −12.80. Its whole-interval RMS discrepancy was 0.0837 times the scale. The upper-band RMS discrepancies were all below 0.0032 times the scale. The two short upper-band cases had no sign change over T=80, as predicted. The moving upper-band forecast gave a first zero at 88.47 model units. The larger packets crossed at 88.38 and 88.41, reproduced on the enlarged grids.

Resolving the finite packet bandwidth reduced the normalized RMS discrepancy below 0.000030, or 0.0030% of the initial scale, on every weak trajectory. Including six standard deviations of momentum omitted less than 3.2 × 10⁻¹² of initial power. Increasing the cutoff to seven altered the predicted profile by less than 2.1 × 10⁻¹² RMS in the same units. One can predict a negative signed excess from the unforced update without any disappearance of the weak signal.

## Scope and replay

The agreement is perturbative. For the width-9.5 launch at amplitude 60, the single-mode normalized RMS discrepancy was 0.253 over T=361.6 and 0.264 over T=723.2. The omitted nonlinear terms and the packet's changing shape matter. A sign reversal in this diagnostic does not imply the loss of a local counter pattern. Predicting the sign reversal does not supply a positive conserved particle energy either.

Run sh replay.sh with Python 3 to recompute the single-mode prediction and analyze the two recorded sets of Bloch spectra. Running python3 extract.py regenerates observations.json from the sibling rounds. In an isolated copy without spectrum files, python3 modes.py compiles modes.cc with a C++17 compiler and regenerates the weak spectral predictions. The recorded nonlinear data enter only the subsequent error comparisons. Each spectrum row stores reference index, cutoff, tick, integrated squared disturbance, predicted quadratic energy and predicted signed energy. The initial single-mode analysis followed inspection of sign changes. The bandwidth check was devised after the initial mismatches.
