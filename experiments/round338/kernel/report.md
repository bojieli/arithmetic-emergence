# Different forces give the same fourth harmonic

**Finding.** Two distinct local nonlinear laws share the long-wave ratio 91/27 for two separate ways of generating a fourth harmonic. Their third harmonics have opposite signs under the same preparation. All four tests rejected our written numerical target for the third-harmonic ratio. The independently frozen numerical forecast passed, and a factor-of-two arithmetic error explains the disagreement.

## Why test more than one harmonic?

Launch a real wave at spatial frequencies q and 2q, with complex amplitudes A and B on one temporal branch. The nonlinear force can generate 4q by combining q and 3q or by combining two 2q waves. Suppressing the generated 2q or 3q force changes these contributions differently. Varying the phase of A across twelve launches separates the components proportional to A²B and A⁴. Each component gives a ratio of the contribution through 3q to the contribution through 2q.

When the leading quadratic force comes from a translation-invariant scalar potential with a symmetric, nonzero second-order momentum kernel on the conserving plane and zero constant term, both ratios approach 91/27 under the additional assumptions in [the derivation](methods.md). An observer measuring that ratio could ask whether the force must come from such a potential.

The converse fails. A force mixing the Laplacian of the squared field and a squared difference on edges lacks the required three-momentum symmetry. Its contribution at 3q changes sign, but a second sign change in the next interaction preserves the product entering 4q. Two other control laws give 3 and 2. The conservation of wave index uses addition modulo ring size. The coefficients depend on the dynamics.

![Ratios measured at fourth and third harmonics](kernel.png)

## Prospective tests

We ran 76 sets of twelve phase launches over two grids and amplitudes, including four coupling-null sets. Each used the same driven linear recurrence. [The design](protocol.md) fixed the masks, finite-grid complex predictions and detection thresholds before measurement.

* Of 360 channel tests, 228 exceeded the resolution threshold. All 228 passed the 5% full-trajectory error test, with maximum 2.50%. The other 132 include channels suppressed by construction and weak signals.
* 40 of 48 path ratios were resolved. All 40 agreed with their finite-grid predictions to within 0.29% and the real limiting targets to within 3.19% in complex relative error. The unresolved eight were all from the alternative potential with the original coupling. Results for that potential at increased coupling are a separate comparison.
* Across the two phase orders, amplitudes and grids, mixed and original ratios differed by at most 1.50%. Unmasked fourth-harmonic coefficients differed by at most 2.54% of original peak across the full traces.
* All four measured mixed-to-original ratios for the AB contribution at 3q had negative real parts between −0.467 and −0.465. All missed the written target −13/56 by 0.233–0.235 in complex distance against a tolerance of 0.02. The separate frozen recurrence forecasts had maximum absolute ratio error 0.00872.

## Correction and scope

The written target used 28/3 for the original interaction of q with 2q. The formula gives (5×2+2×2)/3 = 14/3. Dividing the mixed coefficient −13/6 by 14/3 gives −13/28. The largest observed distance to this corrected ratio was 0.00908. This is a retrospective explanation. The [original scoring](run.py) and [original design](protocol.md) retain the failure. The [exact arithmetic](prove.py) and [correction comparison](corrected.py) are separate.

The experiment distinguishes the specified alternative from the original force through the third harmonic. It supplies no general uniqueness theorem for the inverse problem. The comparison uses the diagonal invariant sector and interventions in the model. The two resolutions also change the ring, duration and index, so these numerical results alone cannot establish an asymptotic convergence rate.

[Replay and file descriptions](replay.md)
