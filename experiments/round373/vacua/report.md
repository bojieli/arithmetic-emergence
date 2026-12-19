# How many long-range waves does the canonical rule permit?

Consider the R372 canonical Hamiltonian with F(Q)=Q+Q²/2, on a connected periodic twisted grid with each spatial period divisible by five. The nonlinear identity F(Q)=[(Q+1)²−1]/2 has consequences beyond uniform backgrounds.

## All zero-energy configurations

Positive kinetic energy requires P=0. The positive fifth-step gradient energy G requires Q constant on each residue class (x mod 5, y mod 5, w mod 5, z). There are 625 classes. F(Q) is then periodic on this cell. The seven signed weights of M sum to one, and each hop is congruent to ±1 modulo 5. Consequently M restricted to this cell is the ordinary nearest-neighbor twisted graph Laplacian divided by eight. Its graph is connected since a unit rectangle changes z by one. Its kernel consists only of constants. For general fields positivity follows from the R362 square identity. The complete vacuum family is therefore

    Q_i = −1 + a σ_i,    a ≥ 0,    σ_i = ±1 constant on each class.

The signs can vary independently. In fact the map (Q+1,P) → (σ(Q+1),σP) preserves the full nonlinear dynamics. It is canonical, leaves F unchanged and commutes with all fifth steps on the shifted variable. It relates configurations with identical dynamics, without implying that observers must regard them as the same physical state.

## A restriction on weak gravity

At a vacuum the Hessian is D(a² M + G)D with D=diag(σ). The term involving F″ vanishes because M F=0. For a>0 exactly one zero mode survives. In a cell Fourier description the remaining bands are separated at zero reduced momentum by at least a² times 0.129194 in squared frequency. G is strictly positive away from zero reduced momentum. Thus the singular 1/|k|² part of the static inverse at fixed a>0 has rank one, with projector onto the signed constant mode. This uses the small-k behavior G=|k|²+O(|k|⁶) and the primitive soft eigenvalue O(|k|⁸). Local smooth sources and readouts on either side cannot increase the rank of the pole residue. Derivatives of this scalar can carry direction information but supply no independent long-range polarization.

At a=0 the Hessian is G alone. All 625 fields then become gapless. Around this point the primitive energy starts at quartic order in deviations. The usual massive rest clocks disappear at linear order, so counting these extra soft modes as gravity while retaining the old clock calculation would mix incompatible regimes. The a→0 and k→0 limits need separate treatment.

This restricts linear response about zero-energy states. The argument does not cover collective modes at finite density, defects with nonzero energy, or different microscopic variables.

## Checks

Run bash check.sh. The full cell spectrum and random sign transforms agree within 3×10⁻¹⁶. A random nonlinear configuration on a 10×15×20 grid with five labels gave relative energy residual 2.23×10⁻¹⁶ or less and maximum absolute force residual below 1.43×10⁻¹⁴. The monotone cubic control breaks the symmetry and leaves the linear spectrum at zero unchanged. Its relative force difference fell about 100-fold with each tenfold amplitude reduction. See results.txt.

## Can a finite box give a false impression of extra polarizations?

The second script constructs the full twisted cell with Bloch phases along (1,0,0) and (1,2,3). It diagonalizes the matrix and measures k² times the inverse Hessian. Columns in response.txt are direction, wave number, a, the two largest responses and the count above half the massless reference. At a=.01, k=.1 all 625 responses exceed half. At k=.01 there are 493. At k=.001 just one remains. At a=1 and k=.001 the second response is only 7.74×10⁻⁶. These are polarization counts under a specified threshold, not spatial dimensions. Apparent extra channels at small a are a finite-scale effect. The second response falls below half when k is below approximately .3594 a, the resting frequency of the lightest massive carrier. Making the extra range large by reducing a also slows this clock in inverse proportion.
