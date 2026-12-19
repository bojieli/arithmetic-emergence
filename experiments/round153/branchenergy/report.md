# Matching free Floquet energy leaves a large source dependence

The [R152 test](../../round152/equalenergy/report.md) compared preparations using their instantaneous quadratic energy. We now match a conserved energy of the free wave on the selected positive-frequency branch. At equal width 12 and separation 30 the upper source gives **15.78%** of the velocity change from the lower source. Across three matched widths and separations 24, 30 and 36, the ratios range from .1439 to .2053. No pair passes the 10% symmetric agreement test. This is an active-source difference with a common lower-band probe. The upper branch is a high-frequency lattice excitation. Its behavior need not carry over to finite-frequency continuum matter.

## Energy matching and held-out predictions

Apply unitary spatial Fourier transforms in y, w and the x cell index, keeping five residues of x. Diagonalize the resulting Hermitian 5×5 transverse operator at each transverse momentum. For a spatial eigenvalue λ let [[a,b],[c,d]] be the four-tick transfer, θ=arccos[(a+d)/2] and z=(exp(−iθ)−a)/b. A current coefficient f and its previous coefficient p split into

    f₊ = (p−conj(z) f)/(z−conj(z)),    f₋=f−f₊.

Both temporal components contribute positively to the chosen free energy,

    E = (.008/2) Σ (θ/.8) (Im z/.2) (|f₊|²+|f₋|²).

The half factor converts complex amplitudes to mean square over five real counter values. The implementation accounts for both signs of the axial frequency in its real Fourier transform. All tested spatial eigenvalues have a stable four-step transfer with Im z positive. Checks of norm, bare and blended spatial forms, and the signed action difference agree with independent real-space sums within 5 × 10⁻¹³ relative. Scaling the amplitudes sets E=.8005316923 in every case. This linear branch convention does not establish a conserved nonlinear energy.

The [protocol](protocol.md) reuses one old R150 response calibration. The frozen blended-source weight and retarded finite-profile convolution predict all 23 other velocity changes within 8.11% and displacements within 8.25%. At a 20% tolerance the energy point forecast passes 10 and the finite-profile energy forecast passes 14. These trials test seven changed source preparations and two other distances of the calibration profile. They are not independent statistics or independent evidence for every model assumption used to construct the predictions.

## Controls and reproduction

The calibration repeated exactly. The independent CUDA initial quadratic energy matched the rescaled prediction to within 2.8 × 10⁻¹³ relative. Probe charge drift was below 5.6 × 10⁻¹⁶ and the centroid-current discrepancy below 3.5 × 10⁻¹⁵. The source-free shift exceeded the 1% target in six of 24 trials, all upper sources at separations 24 and 36. Its maximum magnitude was 3.02% of the direct change. The [paired subtraction](supplement.md) reduced worst velocity error to 7.79% and gave upper/lower ratios .1475–.2032. Ten of 24 neutral-only interventions exceeded 5%, with a maximum change of 9.59%. Removing the charged source at injection stops further emission.

Run python3 score.py for a portable check of the hashes and a recomputation of both raw and paired statistics using only the Python standard library and this folder. For full spectral recomputation, run spectrum.py with NumPy in this directory and save its stdout separately. The actual spectrum was computed with NumPy 2.5.4 on a remote CPU. Its first wrapper completed the calculation but failed to remove hidden archive metadata. The eight valid records were checked, the scratch files removed, and the wrapper corrected to suppress that metadata. The extra spectrum.sha256 records the original pre-run wrapper now archived as original.sh. The active input list is prospective.sha256. Fresh GPU acquisition uses launch.py on cloudml GPU 0.
