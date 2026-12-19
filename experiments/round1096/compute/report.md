# R1096 | What does a successful XOR gate identify?

**A detector trained on the native arithmetic still computes XOR after large changes to the nonlinear interaction.** Across the two strongest alternating media from [R1093](../../round1093/compute/report.md), all six tested rotations pass the original 90% mean criterion on both held-out sets. This includes two alternatives with the same full microscopic linear dynamics up to an orthogonal change of coordinates. The original pointwise multiplication of field entries prevents that change of coordinates from intertwining the nonlinear laws.

The [R600 Abelian control](../../round600/abelian/report.md) scores only 83–88% at the original source address. Choosing an address from calibration data alone raises the two test means on ID 55 to **94.64% and 94.07%**. Both spatial rows here can be generated with Abelian translations. The R600 internal operator also admits the noncommuting regular action. Its successful computation has an Abelian realization without determining an exclusive arithmetic. They do not infer an arithmetic from an XOR truth table.

## Matched experiment

[Protocol](protocol.md) · Per-model scores (`scores.csv`) · Per-launch probabilities (`scenarios.csv`) · Numerical summary (`summary.txt`)

Test IDs 55 and 67, the two alternating cases retained by the one-omission checks. As in R1093 the preparation is two spatially separated compact velocity patterns with signs s,t and total energy .028 in the label-mean convention. All 125 fields start at +1. Use 24 launch scenarios for fitting, 64 for the first test and 32 for the second. Each includes four sign pairs. These are the R1093 fresh and original panels. Their native outcomes were already known when the protocol was frozen. Alternative models use the identical launches except where an internal polarization change is explicitly stated.

Average the displacement over all internal labels at one spatial point every .5 units between t=8 and 36 inclusive. Use independent Gaussian noise of standard deviation .002 per sample. Fit an affine least-squares predictor of st including its exact noise covariance. Measure the probability of a correct sign analytically under the same Gaussian noise. The transferred detector uses the original R1093 weights and centering, with no new calibration. No input timings or positions are supplied to either decoder. The global launch epoch, cadence, family of pulses and calibration examples remain external inputs.

The labels are coupled by V(X) = ⟨X²,K X²⟩/8, where products are pointwise and K is a symmetric positive semidefinite operator with constant kernel. The vacuum and kinetic energy are unchanged. [R587](../../round587/control/report.md) provides a precedent for a signed coupling with equal spectrum. Its W-axis intervention vanishes on these 125 labels. Here we use the 125-label controls below.

### Spatial reduction and validation

For each label use the harmonic mean of the two alternating stiffnesses throughout the spatial line. Integrate the full internal nonlinear force with fourth-order spatial differences (h=.2) and leapfrog time step .05 on a periodic line of length 80. [All-launch checks](validate.py) against R1093's native microscopic solutions at h=.02 give product waveform relative L² errors of .0227% and .0234%. The maximum native test-mean change is below .003 percentage point. These satisfy the frozen 2% waveform and .5 percentage point accuracy criteria. The product waveform is the equal-weight sign average of st times displacement at fixed launch, isolating response to the joint input.

On six prescribed test launches per combination, halving both steps changes the product waveforms by at most .026% in relative L² and changes any mean sign accuracy for one setting by less than .44 percentage point with the original fit held fixed. The native comparison tests the spatial reduction itself. For the other operators these refinements check discretization in the reduced medium only.

## Which structure survives?

**Abelian.** The R600 real convolution C on (ℤ/5)³ has the same 125 masses and single-site linear return kernel in an isolated cell. It has signed off-diagonal entries and 30 coupled neighbors per internal label instead of four. Adding label-dependent spatial stiffnesses need not preserve equality of the complete linear spectra. IDs 55 and 67 use offsets with x=0, so left multiplication by either offset is exactly ordinary addition of triples mod five. The same two spatial rows are therefore available from a genuinely Abelian spatial indexing convention. Verification (`checks.txt`) compares the rows entry by entry.

**Nonuniqueness of symmetry.** C commutes with both ordinary translations and the native left Heisenberg action. A left translation by (u,v,w) adds those coordinates and also adds uy to z. Acting on the Abelian Fourier character (a,b,c) gives a constant phase and changes b to b+cu. For c=0 there is no change. For c≠0 the R600 eigenvalue is independent of b, so the shear preserves it. The maximum residual over all 125 translations in either action is below 8×10⁻¹⁶. Native M instead fails ordinary translations with residual .125. Thus this is a different internal coupling and an Abelian implementation of the computation, not a proof of absence of Heisenberg symmetry. The spatial stiffness and launch need not themselves preserve either global symmetry. The rotated controls lack a regular permutation action, but also sacrifice homogeneity and sparse graph support.

The normalized lightest-band column at address zero is the native launch v. The Abelian test uses its own column v′ at the same address. A second Abelian test fixes the literal native v. Only 66.52% of v's squared norm belongs to the Abelian first band, making this a different physical test. Both have the same initial energy.

**Rotated.** For each material let B be the diagonal matrix of label-wise harmonic stiffness. Within each group of labels sharing the same unordered pair of stiffnesses, draw an orthogonal matrix fixing the restricted constant and v. This leaves a random orthogonal complement, sampled by signed QR at seeds 1096 and 1097. The block-diagonal Q commutes with B. Set K = Q M Qᵀ for the native M. Every linear symbol K + λ B equals Q(M + λ B)Qᵀ. Thus the full dispersion, the launch, and the mean detector are matched even at nonzero wave number in the reduced medium.

A [separate ordered-pair test](ordered.md) narrows the groups to identical **ordered** stiffness pairs. It was specified before reading the rotated results. Now Q commutes with both microscopic stiffness matrices, so the conjugacy holds for every layer and phase in the original alternating system too. The numerical nonlinear gate test still uses the reduced spatial propagation. Commutator checks (`ordered.txt`) give zero for both rows and orthogonality errors below 5×10⁻¹⁵.

These rotations genuinely change the internal model. Their diagonals vary by .153–.229 across labels, ruling out regular permutation symmetry. Row counts (`anisotropy.txt`) show that their signed interactions are much denser than native. The basis-independent mixing strength (`algebra.txt`) T₁₁₂ is 51.54016 native, 70 Abelian, 16.84–17.97 for unordered rotations and 25.16–25.55 for ordered rotations. A change of the native four-hop graph within an unweighted regular class has not been demonstrated.

### Why the task tolerates this change

For a displacement εv about +1 the ε² part of the restoring gradient is

    v · (Kv) + K(v²)/2.

The mean of the second term vanishes, and the mean of the first is the first positive eigenvalue .129194 whenever v is a unit-RMS first-band state. Thus a loss of specific arithmetic mixing channels can leave the leading local neutral conversion intact. For the rotated cases the norm of the difference between the quadratic source and the rotated native source is 99–139% of the original source norm, even as their means match. The projected gate can be far less specific than the full nonlinear response. This argument describes a local quadratic term. It does not predict the later waveform by itself.

With either the linearization or one absent packet, the sign-balanced population covariance of the history with st is zero. In the linear case the history has the form a + sb + tc, and deleting a packet removes one sign entirely. The fitted least-squares predictor therefore gives chance. This does not bound arbitrary nonlinear postprocessing.

## Held-out accuracy

Each pair is the mean percent correct on the 64-setting and 32-setting panels, respectively. A pass requires ≥90 on both. Refit uses only the same 24 calibration settings, including all signs. Transfer applies the original fine-mesh detector for the corresponding ID.

| Law and launch | 55 refit | 55 transfer | 67 refit | 67 transfer |
|---|---:|---:|---:|---:|
| Native | 93.16 / 92.70 | 93.23 / 92.81 | 93.72 / 92.89 | 93.79 / 93.01 |
| Abelian, own band | 83.36 / 83.30 | 63.63 / 64.67 | 85.74 / 85.24 | 47.95 / 48.85 |
| Abelian, fixed v | 88.10 / 87.98 | 74.64 / 76.91 | 87.83 / 87.37 | 68.66 / 70.96 |
| Rotation 1096 | 93.74 / 93.23 | 91.44 / 92.84 | 93.10 / 92.32 | 91.80 / 92.13 |
| Rotation 1097 | 94.66 / 94.18 | 91.97 / 92.32 | 93.82 / 93.06 | 92.69 / 93.03 |
| Ordered rotation | 93.55 / 93.09 | 92.05 / 93.10 | 94.12 / 93.36 | 93.79 / 94.65 |

All six rotated product waveforms differ from the native ones by 7.4–16.95% in relative L². Despite that, the fitted detector directions have cosines above .98 against native. This is robustness of a particular externally calibrated decision. No model achieved 90% on every launch in the first panel.

## Additional Abelian source selection

[Separate protocol](shift.md) · Calibration-only choice (`choice.log`) · Recheck (`review.txt`)

The 125 first-band projector columns of this Abelian law give only 25 distinct normalized launch patterns. They are constant in the x coordinate, supported on one y plane, and oscillatory in z. For ID 55 only, train each of the 25 choices on scenarios 0–15 and rank on scenarios 16–23. A hard-coded 24-setting size in the decoder originally prevented ranking. After correcting the dimension to follow the supplied training set, the selected label was (0,1,1) with 99.48% validation accuracy. Freeze that choice before computing its test outcomes. The validation jitter is narrower than the final test jitter.
After refitting on all 24 settings, the chosen Abelian launch reaches **94.64% and 94.07%**, above the two 90% targets. The native detector alone reaches 65.74% and 67.24%. The weakest first-panel launch scores 69.74%. Its weakest sign pair averages 90.05%, too close to 90% to regard as a robust per-sign result. The six-case refinement shifts any one launch's mean by at most .22 percentage point. Omitting any one calibration example and refitting at the chosen label leaves a first-panel mean above 93.24%. This omission check does not repeat source selection.

The speed calculation (`speed.txt`) gives a 16.99% worst branch speed gap for the Abelian control, and 3.62% launch-weighted RMS departure. About 20.75% of launch weight lies on long-wave branches beyond 5%. These numbers are nearly unchanged between the homogenized model and microscopic spacing .02. For the two-bond case, the periodic corrector at each label is ±r/2. Writing B for the diagonal mean stiffness, D for half the diagonal row difference and V for a mass-μ eigenspace basis, minimize the quadratic in r to obtain

    Vᵀ[B − D (B + h² (K − μI)/4)⁻¹ D]V.

Setting h=0 gives the compression of the harmonic stiffness. This compares the coefficients of k² in squared frequency, not packet travel times or front bounds.

The source optimization explores more choices than the primary zero-address control. It demonstrates existence for this Abelian law under the additional freedom to choose an internal address. It does not rank entire groups, prove native and Abelian waves indistinguishable, or infer the group from accuracy. The spatial table, the five-valued labels, calibration and a signed internal coupling remain assumptions.

### Microscopic corroboration

As a final check, repeat the six prescribed refinement settings for the chosen Abelian source directly on the alternating bonds at h=.02, dt=.01. Keep the calibrated reduced-model decoder unchanged. Direct results (`micro.txt`) give relative sign-product waveform error .0377%, neutral waveform RMS difference .0000351 and maximum change .321 percentage point in one launch's mean decision probability. This is a six-launch check of the approximation. The two reported panel means come from the reduced model.

## Replay

Run `sh round1096/compute/replay.sh` from the project root to verify protocol hashes, validate the native surrogate and rescore saved traces. Run `sh round1096/compute/rebuild.sh` for local CPU regeneration using Apple's Accelerate framework, clang++ and the R408 Python environment. [Effective solver](chain.cpp) · [Microscopic solver](micro.cpp) · [Model preparation](model.py) · [Source selection](shift.py). R1093's alt.npz and original alt/ traces and R600's bands.py are read as inputs. No original data are changed.
