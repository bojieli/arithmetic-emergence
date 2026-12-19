# A common external force can separate two clocks

The packet moves at about .226 of the wave speed throughout this sweep. The maximum disagreement between its two phase readings changes from **103 to 9,408 parts per million**. Symmetry under cyclic relabeling allows forces that affect the modes differently.

## Intervention

Keep the simultaneous [R1211 clocks](../../round1211/together/report.md) with their width-12 Gaussian and measured rest calibration. Change only how the force acts during the first 128 units. Write

    U_s = Σ_j (X_j² − X_{j+s}²)²/64,
    V = U_1 − g[(1−η)U_1 + η U_2].

Here X includes the unit background, s counts steps around the cycle and g is the original linear pulse. This adds an external interaction between next-nearest labels. The pulse profile and the entire unforced Hamiltonian remain fixed. The new term acts identically at every label. It can be lifted to shifts by two on the full graph but is an extra physical assumption.

For M_s the corresponding shift Laplacian divided by eight, linearization about X=1 gives eigenvalues λₖ(s)=(1−cos(2πks/5))/4. Changing s from 1 to 2 swaps the two eigenvalues. The two fractional changes in squared frequency are therefore −g times 1+η(λ₂/λ₁−1) and 1+η(λ₁/λ₂−1). The initial equal-amplitude quadratic energy summed over both modes has the same first derivative with respect to g at all η. Subsequent impulses can differ once the shapes and phases change. Since U₂≤(3+√5)U₁/2 by Fourier decomposition of X² and g≤.75 exp(−.5), the potential remains at least .02987 U₁ throughout the tested sweep.

## Results

At h=1/8 and original amplitude, measure both phases at the total energy centroid. Each speed is a straight-line fit between 128 and 208 in units of √B. The two additional positions are centroids weighted by each harmonic's squared amplitude. They reveal separation but can oscillate. Test all 17,955 pairs of quarter-unit samples separated by at least 32 proper units. A failed interval violates at least one 500 ppm bound on either clock or their difference.

| Fraction η | Energy speed | First mode speed | Second mode speed | Maximum pair error, ppm | Failed intervals |
|---:|---:|---:|---:|---:|---:|
| 0 | .22630 | .22507 | .22914 | 102.7 | 0 |
| .01 | .22635 | .22856 | .22784 | 105.7 | 0 |
| .05 | .22651 | .24233 | .22262 | 242.9 | 0 |
| .10 | .22667 | .25903 | .21608 | 453.0 | 0 |
| .25 | .22693 | .30579 | .19645 | 1447.8 | 17888 |
| .50 | .22663 | .37659 | .16307 | 4766.8 | 17955 |
| .70 | .22566 | .42932 | .13535 | 9408.2 | 17955 |

All grid and amplitude controls preserved the pass classification at the sampled settings. The result gives no sharp cutoff. At η=.70, the detector still sees at least .375 of each initial amplitude and at least .572 of total energy within radius 24. The discrepancy survives reducing initial amplitude sixteenfold, reaching 8694 ppm.

## Does following each intensity center help?

The [additional experiment](extension.md) compares each phase with the elapsed time along its own intensity centroid. Even η=0 fails by this method. Its first mode incurs a peak of 6832 ppm. The fitted speeds hide fast fluctuations in the instantaneous trajectory. For a local plane wave with spatial phase slope κ and mass m, the rate divided by the path rate is cosh of the difference between asinh(√B κ/m) and atanh(v/√B). This follows by substituting the free dispersion into (ω−vκ)/(m√(1−v²/B)). It is an approximation for an evolving packet with a measured rest calibration.

Using this formula to predict the pair error at η=0 along the two intensity paths reduces the RMS residual from 5853 to 89 ppm. At η=.70 the approximation worsens the RMS from 2193 to 2267 ppm. Tracking an intensity maximum or centroid need not trace a material element. Failure of this detector alone cannot rule out alternative readouts.

## Verification

The [audit](audit.py) checks the potential derivative, agreement with R1211 at η=0, both meshes and half steps. The maximum peak change under spatial refinement was 7.93 ppm or less. Halving only the step changed peaks by under .036 ppm. Work and momentum discrepancies normalized by initial energy stayed below 5.42×10⁻⁸ and 9.88×10⁻⁵. All phase calibrations remained in range. The source and [primary protocol](protocol.md) were hashed before running. Run sh replay.sh from this directory, with the data directory moved aside for fresh integration. Scores (`scores.csv`) · Alternate paths (`paths.csv`) · Checks (`audit.log`).
