# R747 · A common speed inferred from moving reflection axes

**The unchanged R745 estimator passed all ten finest-grid rotor cases without receiving the prepared speed.** Using measured motion and tilt, the inferred common speed ranges from .712405 to .713078 around the series value .712768. The two XY controls give .672683 and .726410, with poor reflection symmetry. Those numbers diagnose failure of the assumed moving-object model and should not be read as two actual XY characteristic speeds.

## Estimation and interpretation

I applied the [R745 reflection fit](../../round745/reflection/fit.py) to the archived [R743](../../round743/ages/report.md) rotor translations and XY controls and [R746](../../round746/speeds/protocol.md) additional speeds. The preparation is known to the analyst. This is a transfer test, not a blind data collection. The [inference code](infer.py) uses the filename for routing to the companion rest record. It does not pass a velocity, predicted age rate or characteristic speed into estimation.

The fit looks for a trajectory x₀+ut and an independent time shear b on which the measured charged projection F has the symmetry

    F(t+bδ, x₀+ut+δ) = F(t−bδ, x₀+ut−δ).

A global observed intensity centroid supplies an initial guess. The same R745 windows, displacements and bounds apply. A separate fit locates the rest center. Invert the unwrapped rest phase at the measured moving phase and read the slope a of inferred rest age against lab time. This stage uses no dilation formula. Report the primary interval over frames 16–64 and the full interval 0–80. The latter may clip tiny initial phase offsets at zero age.

Only in [evaluation](score.py) do I impose the Lorentz interpretation of a reflection-symmetric moving solution. It implies b=u/c², so c_b=sqrt(u/b). The age prediction from these two measured quantities is sqrt(1−ub). A second consistency check uses c_a=u/sqrt(1−a²). Both estimates share the inferred motion. Agreement is a test of a prepared solution conditional on the Lorentz relation. It is not a proof of that relation for arbitrary solutions.

## Results at h=.002

| Medium, prepared speed | Species | Fitted u | Fitted b | c_b | Inferred age 16–64 | Inferred age 0–80 |
|---|---:|---:|---:|---:|---:|---:|
| Rotor .32 | 1 | .319920 | .629897 | .712666 | .893605 | .893609 |
| Rotor .32 | 2 | .320037 | .629864 | .712815 | .893545 | .893529 |
| Rotor .5337, shift 0 | 1 | .533156 | 1.050511 | .712405 | .663629 | .663439 |
| Rotor .5337, shift 0 | 2 | .533274 | 1.050483 | .712493 | .663421 | .663301 |
| Rotor .5337, shift 91 | 1 | .534153 | 1.050490 | .713078 | .662185 | .662161 |
| Rotor .5337, shift 91 | 2 | .533766 | 1.050536 | .712803 | .662907 | .662725 |
| Rotor .5337, shift 173 | 1 | .533308 | 1.050500 | .712510 | .663410 | .663223 |
| Rotor .5337, shift 173 | 2 | .533753 | 1.050493 | .712810 | .662700 | .662757 |
| Rotor .58 | 1 | .579834 | 1.141534 | .712701 | .581579 | .581107 |
| Rotor .58 | 2 | .579858 | 1.141590 | .712698 | .581452 | .581077 |
| XY .5337 | 1 | .470224 | 1.039164 | .672683 | .735918 | .770844 |
| XY .5337 | 2 | .549752 | 1.041845 | .726410 | .638756 | .616123 |

Maximum rotor errors in u, c_b and age slope on the two intervals were .000544, .000363, .000800 and .000668. The primary slopes agree with sqrt(1−ub) to .000369. The c_a estimates range from .712698 to .712921 and differ from c_b by at most .000312. The analogous XY discrepancy reaches .02182. Normalized charge reflection RMS on late samples reaches .001101 on the rotor and .04145–.04764 on XY. The latter is inconsistent with an accurately reflecting object on a straight worldline.

In a supplemental cross-speed check (`transfer.txt`) I estimated a single slope 1/c² by least squares through the origin using only u,b from the six R743 rotor records. This gives c=.71268343. Taking this value and only the observed R746 speeds predicts their independently inferred primary age slopes to .000143 maximum error and their tilts to .000233. Using the same prediction on XY gives .01553 and .11338. The rotor translations are deterministic shifts of one spatial cycle, not independent media.

## Resolution and ambiguity

Each pass requires absolute errors ≤.0015 in u, c_b and both phase-age intervals. The tested composition changes by mesh.

| h | Rotor passes | Worst velocity error | Worst primary age error |
|---|---:|---:|---:|
| .016 | 0/6 | .021312 | .035422 |
| .008 | 4/6 | .002763 | .004672 |
| .004 | 12/14 | .001129 | .002316 |
| .002 | 10/10 | .000544 | .000800 |

Both .004 failures are species 1 at .58, at the two time steps. For R746 halving dt changes velocity by at most .000069 and either age slope by at most .000134. XY fails on every grid. At h=.002 perturbing the initial slope by ±.1 changed the converged rotor speed by less than 8×10⁻⁹. Fitting charged and neutral fields together passes 10/10. Locating the trajectory by the scalar alone passes only 5/10. Local optimizer stability does not imply global uniqueness. The [R745 ambiguity checks](../../round745/reflection/report.md) exhibit a plane wave with no identifiable center and weak-tail scalar failures.

The apparatus supplies a calibrated frame and synchronized spatial array, an internal mode projection, initial phase alignment, and a corresponding rest history. The packets were constructed from boosted solutions with the very speed scale being tested. XY is useful here precisely because it receives the same preparation. Recovery in the rotor supports propagation consistent with the supplied scale rather than independent discovery of the fundamental cone.

## Reproduction

Run `sh replay.sh` with the archived R743 and R746 files and the project NumPy/SciPy interpreter. Inference outputs (`inferred.csv`), all scores (`scores.csv`), summary (`results.txt`) and cross-speed check (`transfer.txt`) use only CPU. The [original hash list](freeze.sha256) preserves the protocol and inference estimator. The first scoring script used the reserved NumPy header name file and failed before computing the summary. The corrected hash list (`corrected.sha256`) records the positional first-column access and supplemental transfer calculation.
