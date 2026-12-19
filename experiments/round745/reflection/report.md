# R745 · Recovering a packet's motion and aging from its fields

**Reflection symmetry identifies the motion of both supplied packets without the launch velocity.** On the finest balanced grid the estimated speeds are .533495 and .533924. Independently inverting the stationary clock phases gives age rates .663196 and .662466. Both meet the .001 goal. A second readout from the neutral scalar gives .663093 and .662488 on those same tracks. This depends on a localized reflection-symmetric preparation and a matched rest record.

## What was inferred

I used the existing complex charged projection Z and real scalar s in [R741](../../round741/boost/report.md) on a calibrated array of 1000 sites at .32 spacing and 81 frames at 1.024 spacing. The analyst already knew the preparation, so this is a retrospective inference check. The [estimator](fit.py) takes no characteristic speed, supplied ray, time-dilation formula, mass or prepared phase rate.

For a profile even in rest position at each rest time there can be a line x=x₀+ut and a tilt b such that, for every displacement δ,

    Z(t+bδ, x₀+ut+δ) = Z(t−bδ, x₀+ut−δ).

The same relation holds for s. This expresses symmetry across the moving center on a tilted slice. The algorithm fits x₀, u and b independently. Lorentz symmetry would imply b=u/c², but this is checked only afterwards. The charge fit compares both real components without normalizing out the envelope. Residuals are divided by the peak amplitude of the corresponding channel. Sampling uses fifth-order spline interpolation in space and time. Fit centers are frames 12,15,…,45 with offsets .64,1.60,2.88,4.16,5.12. Test centers are odd frames 47–69 with different offsets 1.12,2.24,3.52,4.80. The two sets of center events are disjoint. Their interpolation neighborhoods can overlap. The fitting score is a local spacetime comparison, with a global centroid used only to initialize and bound the primary search.

After locating each ray separately, invert the unwrapped rest phase at each moving observation. A ninth-degree spline in laboratory time and a fine monotone lookup supply the inverse. The resulting age slope uses the increment from frames 16 to 64 divided by elapsed lab time. There is no factor of the predicted dilation in this inversion. The secondary age estimate inverts the stationary scalar by monotone cubic interpolation and requires decreasing scalar records. Phase inversion clips to the rest reference edges when samples fall just outside its range, affecting the start of the 0–80 comparison. The primary 16–64 results are interior.

## Measurements

The evaluation targets are u=.5337, b=1.05051095 and age slope .66282902. They appear in the [scoring summary](summary.py) only. On balanced h=.002 the primary results were

| Species | Speed | Tilt | Phase age 16–64 | Scalar age 16–64 | Phase age 0–80 | Later reflection RMS |
|---|---:|---:|---:|---:|---:|---:|
| 1 | .533495 | 1.050518 | .663196 | .663093 | .663041 | .000430 |
| 2 | .533924 | 1.050510 | .662466 | .662488 | .662464 | .000466 |

Given fitted speed and tilt, the separate expression sqrt(1−ub) predicts .662988 and .662652. It does not enter the phase or scalar ages. Joint charge and scalar fits give speeds .533510 and .533913. Envelope alone gives .533484 and .533858. Starting slopes shifted by ±.1 change the converged charge speeds by at most 1.4×10⁻⁹ at this mesh. Maximum errors across both species are

| Medium and h | Speed | Phase age rate |
|---|---:|---:|
| Balanced .016 | .007913 | .012703 |
| Balanced .008 | .001048 | .001995 |
| Balanced .004 | .002666 | .004227 |
| Balanced .002 | .000224 | .000367 |
| Uniform .002 | .000022 | .000034 |

Only the finest balanced mesh passes both gates. Refinement is not monotone and coarse scalar inversions can be invalid. The individual scores (`scores.csv`) include both halves, training and late residuals, initialization sensitivity and cross-channel checks.

## Where the inference breaks

* **No centroid initialization.** A [second search](stress.py) took the source location at the first frame, independently scanned signed slopes [−1,1] and tilts [−2,2], then refined the minimum. The finest balanced charged results agree to 2×10⁻⁹ in speed. Mirroring the recordings reversed speed and tilt. Translating them by 11.52 shifted the intercept accordingly. The scan requires spatial coverage of the candidate paths and known approximate starting position.
* **Weak tails.** With scalar-only motion fitting near the packet, speeds .533826 and .533870 pass. The unconstrained coarse scan for species 2 instead converges to .952303 on a weak tail. Its minimum scalar along the fitted training track was only 2.9×10⁻⁶ of peak. Both ages are invalid. A small symmetry residual in a nearly empty region is insufficient. Stress scores (`stress.csv`)
* **Phase alone.** Dropping the charge envelope from the motion fit gives .515348 and .525199 and phase ages .691991 and .676291. For an ideal plane wave exp(iωt−ikx) the reflection residual vanishes whenever b=k/ω, for *any* center slope. A direct sweep verifies agreement to 6×10⁻¹⁵. Localized structure is essential.
* **Unknown phase origin.** On the 16–64 window, adding a whole cycle to the rest matching gives plausible rates .683656 and .680003. It changes the maximum scalar mismatch from .000014/.000027 to .03417/.02814. The scalar distinguishes these alignments here. A periodic field with no other age signature can remain ambiguous. Offsets and plane test (`ambiguity.txt`)
* **Changed preparations.** The [R740](../../round740/covariant/report.md) ordinary winding launches have later charge reflection residuals .01058 and .01421, versus .000023 and .000031 with the full homogeneous boost. Removing the initial scalar and its momentum from the boosted initial fields raises them to .00474 and .00381. A fitted reflection axis in an asymmetric preparation cannot automatically be interpreted as a material worldline.

The procedure still assumes calibrated spacetime coordinates, clocks synchronized across the detector array, a known internal mode and phase convention, an inertially moving symmetric object, and an accessible rest history. The two age channels share the recovered trajectory, so they are independent observables rather than independent replications. Without a symmetry or track definition many choices of position produce different time histories. The method recovers features of prepared recordings. It does not supply autonomous simultaneity or show that every spreading packet has a unique proper clock.

Run `sh replay.sh` in this directory with NumPy and SciPy. The [initial freeze](freeze.sha256) covers the protocol, fit and original launcher. The first launcher invocation replaced the directory name as well as the data filename and stopped before scoring. The only change was to replace the delimited filename token. Replay hashes (`replay.sha256`) include the corrected launcher and diagnostic scripts.
