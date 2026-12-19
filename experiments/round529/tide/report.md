# R529 · Compact clock, neutral tides and the charged field of its neighbors

At the center of CAC, a compact A clock responds to the neutral tide as predicted. At the center of BAB the same model gets the sign wrong. The crucial difference is the exterior field of the broad B clock. Evolving its charged components into the A calculation recovers the sign, sensitivity to source translation and the complex angular pattern. The results below distinguish the predictions before observing each outcome from the subsequent explanation of BAB.

## Neutral transfer and resolution

Use R523's point-source Galerkin transfer with A=.394591845 as receiver, B=.407 or C=.38798 as partner at D220. Same axial readout, isolated rate normalization and uniform ambient control. The incoming estimator radius is 88, varied to 80 and 96. Phase slopes use 900…1100. Companion reversal and equal counter translations are applied to both partners in a mirror arrangement. No velocity correction enters there. For a single companion A falls freely and we subtract its measured kinematic term. Positive values indicate a rate faster than predicted by the incoming scalar and kinematic terms.

| Geometry | Early neutral prediction ppm | Measured ppm, mean ± SD across shifts |
|---|---:|---:|
| CAC stationary A | +4.076 | +4.019 ± .029 |
| BAB stationary A | +.869 | −1.380 ± .761 |
| AC falling A, even approximation | +.247 | +.391 ± .006 |
| AB falling A, even approximation | +.089 | −.953 ± .602 |

AB was already measured in R511 and motivated the new transfer. The static mirror and AC predictions preceded their outcomes. At h1 dt=.05 CAC +4.031 and BAB +.850, at h2 dt=.1 CAC +3.719 and BAB +.715. The direct mirror discrepancy for B exceeds the model's grid sensitivity. For freely moving A the h2 inertial Galerkin approximation itself is poorly resolved. AB at ℓ≤8 gives +1.576 at h2, +.394 at h1.25, +.268 at h1, +.216 at h.8 and +.186 at h.5. At h1 ℓ≤10 gives +.270. The AC h2 estimate +3.470 changes to +.755 at h1 and +.547 at h1 with ℓ≤10. The axial measurements of j0 move much less with grid refinement. One cannot use the h2 inertial prediction alone to characterize the physical effect. The smaller h results still predict positive AB, far from measurement. The .5 grid is the cleanest among these tests, without an extrapolation.

## What changes when A receives the B wave

Each independently modeled B evolves with the 25-component orig nonlinear force and all Legendre harmonics through ℓ8. The direct A forcing is its prescribed neutral point charge. For the mirror include the other B as a retarded point charge along the symmetric Newtonian trajectory. In the R529 single-companion test use A's absolute Newtonian trajectory. The initial B state is the supplied R488 profile at scale 1−Q_A/D for AB, 1−(Q_A+Q_B/2)/D for BAB. Apply reversal and translation after evolution. This uses the exact internal symmetry of the isolated response to neutral forcing. No phase or amplitude is calibrated on the axial data. Charged denotes the nonuniform internal harmonic content, with k1 and k2 referring to the internal five-state counter. Legendre ℓ instead describes spatial angular dependence.

1. Readout only. Superpose the emitted B carrier with the independent A prediction in the moving axial aperture. For reversed B, the mean change is +.00056 ppm with SD .054. The ordinary sense gives +.00065 ppm with SD 2.85. These are too small to explain the measured residuals. At radius 60 the direct contribution to the quadrupole is much stronger. Relative RMS errors in the discrepancy predicted by direct overlap are 71%, 33%, 7.3% in AB and 75%, 38%, 5.8% in BAB at radii 20,40,60 over t400…1080. This comparison uses the measured A frame and measured normalization only for isolating the direct readout term.
2. Neutral aperture contamination. Apply the incoming derivative to the independent B field at the receiver and compare with its actual neutral value there. AB gives a bias +.424, +.508, +.619 ppm at radii 80,88,96. For two B fields with mirror forcing the values are +.744, +.879, +1.039 ppm. A non-negligible portion of the apparent negative clock shift is due to the failure of the source-free shell approximation in the tail. These contributions alone do not explain the full offsets.
3. Charged interaction. A first spherical-only experiment imposed the projected incident massive signal while approximating its native force by a homogeneous background. It gave phase SD but poor means, strongly sensitive to that force choice. The final calculation propagates the residual with the actual independently computed source force as described below.

## Residual equation

Write each B model as an emitted field Yᵢ plus the prescribed neutral field in which it evolved. Its total field there is Xᵢ. In the overlap region the desired full solution is X=1+Y_A+ΣYᵢ. With F the cubic force in R511/tide, propagate

    (∂tt−Δ)Y_A = −F(X) + Σ F(Xᵢ).

This follows by subtracting the independently evolved equations for the emitted fields from the total equation. It is exact where the prescribed neutral backgrounds solve the free equation and if one retains all angular components. The initial Y_A and momentum are the ordinary scaled A profile's deviations. Transform Yᵢ and F(Xᵢ) together from the B grids to the A grid, using cubic interpolation and 24 angular nodes. Use Legendre ℓ=0,2,4,6,8 about A in the mirror geometry and project the full cubic with 17 polar nodes. Keep the component fields instead of collapsing them to a neutral average. Restore ΣYᵢ to the residual before evaluating W and the neutral shell. The unknown response can therefore scatter the companion's charged field. Direction-dependent backreaction on the B cores outside the retained overlap region is omitted. This is a controlled approximation to the same nonlinear equation, without a new coupling.

For r≤102 use the full fields and forces. Beyond r102 taper the difference from R511's point-source approximation as exp(−((r−102)/10)²) up to r118. Temporal interpolation uses four integer samples, with the first duplicated at launch. Early trials using linear spatial interpolation and a taper beginning at r92 compromised the shell derivative. The r60 test placed the aperture outside the reconstruction region entirely and its timing is invalid. Those diagnostics are retained in full.txt. The final r102 calculation uses cubic interpolation in cubic.py and cubic_full.py. An r106 onset test changes the j0 timing by −.023 ppm and j2 by −.033 ppm. No fit was used. The forecast transfer to other distances is R540.

| BAB, h2 dt=.05 | Predicted R88 mean ± SD | Observed R88 mean ± SD |
|---|---:|---:|
| Full charged interaction | −1.157 ± .765 | −1.380 ± .761 |
| Same model with initial B k1 taper | +.456 ± .241 | +.438 ± .241 |

The k1 taper removes the internal first Fourier pair from the outer preparation with a sin² transition between r100 and 160, preserving the k2 carrier. Timing results above are post hoc mechanism tests. For AB the h2 charged change added to the h=.5 neutral forecast gives −.832 ± .589 vs −.953 ± .602. The unadjusted h2 result is +.558 ± .589, so the agreement of the corrected single case depends on separating the large h2 translation error from the charged response.

For the BAB angular shape, compare complex W₂/W₀ with subscripts denoting spatial Legendre coefficient at the central clock. The neutral-only j0 error at r20,40,60 is 16.26%, 23.09%, 54.20% of measured RMS. Including both charged fields reduces it to .899%, .337%, .316%. The normalized real overlap of the predicted discrepancy from neutral with observation is .99847, .99989, .99998. Files for the four other common shifts were supplied before their angular samples arrived. Their results stay within .90%, .34%, .33% at these radii. The k1 launch taper changes the timing much more than the angular mismatch of the opposite k2 carrier. Both channels matter.

## Reproduction

Use ../../round408/clocks/.venv/bin/python here. Compile each .cpp file with clang++ -O3 -std=c++17 and output to its stem. Build core from ../../round511/tide/core.cpp as well. launch.py, check.py, hscan.py, mirror.py, mirror2.py, anglemirror.py reproduce the neutral tests. Only gal2 and gal3 are used by the h2 mirror cases. emit.py, bm.py and bmcut.py produce the three independent B archives. Run overlap.py, incoming.py, incomingm.py, compare_emit.py and project.py followed by scatter.py for diagnostics. project_full.py and full.py give the early linear interpolation and taper checks. cubic.py then cubic_full.py and width.py produce the mirror analysis. cut.py then cutfull.py repeat with tapered B. abproject.py then abfull.py give the accelerated geometry. verifyfull.py reads independent R529/compact angular observations. Main text outputs are result.txt, check.txt, hscan.txt, mirror.txt, mirror2.txt, overlap.txt, incoming.txt, incomingm.txt, compare_emit.txt, scatter.txt, full.txt, cubic.txt, width.txt, cutfull.txt, abfull.txt and verifyfull.txt. Large intermediate .npy files and ax.npz can be regenerated.
