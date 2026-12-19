# R717 • Removing the massless tangent sector

**The two modes exchange order when the uniform internal perturbation is suppressed.** In the unrestricted [R714](../../round714/matched/report.md) evolution mode 2 grew faster for both sampled carriers. In the restricted evolution mode 1 grew about 58 times faster. The SHA256 checksums of the sampled central carrier agree byte for byte between the two experiments. Across all recorded times and both radial cuts the largest uniform tangent amplitude in R717 was 2.27×10⁻¹⁷.

|Nominal ω|Mode|R714 unrestricted|Restricted forecast|Restricted measured|Massive rate retained|
|---|---:|---:|---:|---:|---:|
|.41335446|1|104.678|104.356|104.095|99.85%|
|.41335446|2|112.640|1.803|1.803|6.84%|
|.41350446|1|60.416|60.389|59.953|99.84%|
|.41350446|2|88.783|1.031|1.030|6.65%|

Rates are total γ in units of 10⁻¹². Both direct measurements compare the mode's radial norm on two successive 200k windows using simultaneous three-tone fits. The restricted pole calculation (`discrete.txt`) predicts all four within .73%. The full-window linear envelope check (`fit.txt`) differs from the calculations by at most .039%. The last column separately compares the j=−1 contribution only, as measured by signed flux per projected bound action. The massive emission itself depends strongly on propagation through the massless direction in mode 2. Simply deleting the massless term from the sum of the two unrestricted fluxes would overestimate the surviving growth by about a factor of 15. This supports the intermediate path in [R677](../../round677/crossover/report.md).

## Method and limitations

Use the exact same R714 matched inputs and carrier update. Apply the orthogonal projector P=I−11ᵀ/125 independently at each radius to both tangent initial arrays and to each newly computed tangent displacement. With Hessian H(t) this restricts the interior tangent equation to PHP. The constraint reaction lies normal to the permitted velocities and therefore does no work within the plane. The symmetric projected Hessian preserves the bilinear symplectic balance of any two permitted perturbations up to boundary flux. The Hessian remains time dependent and the outer layer absorbs waves. Tangent energy need not be constant.

For the [precomputed forecast](predict.py) remove the uniform vector in the harmonic j=0 block of the N4 outgoing pencil, retaining the same discrete stationary carrier. A decoupled positive diagonal on the removed vector keeps the solve nonsingular. The projected signed-flux estimates at r=280 and 360, with two- or three-tone demodulation, agree with their predicted projected rates to within .0068%. These estimates omit other harmonic action from the denominator. The direct slope comparisons above use the full-action forecast. See comparison (`compare.txt`) and [protocol](protocol.md).

This artificial constraint changes the tangent problem. It isolates the massless perturbation's role, including its feedback into other channels. The nonlinear carrier and its neutral mean remain active. The runs cover 500k time units and cannot establish nonlinear outcomes, detect all faster modes or show a full e-fold.

Use bash replay.sh for the saved compact scores, PILOT=1 for a CPU carrier comparison, STATIC=1 to regenerate the projected pencil outputs in discrete.replay and REMOTE=1 for raw trace reduction if the R714 and R717 traces remain on the hosts. The unmodified R707 forecast.txt supplies frequency search neighborhoods only. The R717 forecasts are in discrete.txt.

### Why the massive output falls so much

A retrospective weak calculation (`paths.txt`) splits the R677 j=−1 outgoing amplitude into the path via the uniform component of j=0 and all remaining paths. At .41335446 mode 2 gives 1.85 from the remaining paths alone, 17.78 through the uniform component alone and 11.20 from constructive interference, totalling 30.82. The corresponding terms for mode 1 are 103.96, .12 and .09. The weak calculation estimates retained fractions of 6.00% and 5.88% for mode 2, versus the measured 6.84% and 6.65%. It predicts 99.8% retention for mode 1 at both frequencies. This approximation uses only the weak radial envelope, internal matrices and radial propagators. It omits higher-order feedback and finite-step corrections.
