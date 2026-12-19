# Identical counter harmonics produce an extra measurable component

A source and detector on distinct harmonics generate no cross term after counter averaging. Sharing one harmonic changes this. Four repeated detector phases separate a component proportional to the applied phase from one proportional to its complex conjugate. The latter comes from interference in the mean-field source. Both responses are classical.

At q=.04, d=20, γ=.032 under the full interaction, the signed tagged centroid change is −8.88418×10⁻⁷. The coherent prediction is −8.88282×10⁻⁷. Omitting the interference term gives +1.14900×10⁻⁶, with the opposite sign. The measured tagged velocity change is +4.31830×10⁻⁷. The two predictions are +4.31820×10⁻⁷ and +3.65110×10⁻⁷. The conjugate-channel norm relative to the incoming reference norm is 1.05577×10⁻⁶ against a prediction of 1.05570×10⁻⁶. The positive-tag signed action changes by −5.88354×10⁻⁸ of its detector-only reference. R195 tests whether the other phase projections compensate this change.

For each of the two couplings, the complete calculation passes all 16 tests on all four observables under the .5% peak-normalized criterion. At .032 the largest individual relative errors are .00270% for the positive norm, .00669% for the conjugate norm, .00770% for bare tagged velocity and .0153% for tagged centroid. The calculation omitting interference fails 8, 12, 12 and 12 of the corresponding 16 peak-normalized tests at each coupling.

Fourteen stations exceeded the 10⁻¹⁰ conjugate threshold at .032. The conjugate norm decreases by a factor of 16 at .008 to within .00627%. Repeating the moving launches with eight phases changes the observables by less than 6.26×10⁻⁹ of each forecast peak. The zero interaction leaves residuals below 3.21×10⁻¹⁵. Detector-only conjugate amplitude stays below 2.63×10⁻¹⁶. Distinct-harmonic controls retain a positive response above 4.08×10⁻⁶ and suppress the conjugate component below 3.08×10⁻¹⁵.

The detector observable uses the unperturbed bond-current operator on the phase-projected outgoing state. It differs from R161's dressed current. The phase projections require repeatable preparations and controlled relative phases. The result does not establish distinguishable particles or quantum exchange.

Run `sh replay.sh` to verify the archived predictions, detector records and scoring with Python 3. The CUDA launchers are separate.
