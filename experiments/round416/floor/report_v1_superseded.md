# Two of three relativistic symmetry residuals converge as h⁴; the third does not

Extends R398/boost by four spacings. Same frozen analytic profile (R390 mean-subtracted, R=32, box 12, seed 0, massless
rule), same CuPy solver, only h and dt changed. The solver needed one patch: a single reduction over 6·N elements
exceeds 2³¹ at h ≤ 1/24, so the six diagnostic sums are now reduced row by row (gpu416.py on
cloudml2:/tmp/boost398.ebJkscJO). Validation: at h=1/16, dt=1/32 the patched code reproduces the published peak nested
boost residual as 8.140704994e-07 against 8.140704662e-07, agreeing to eight significant figures, the difference being
reduction order.

## Results at t = 64, dt = 1/32

| h | nested boost | rotation | momentum |
|---|---:|---:|---:|
| 1/8 | 2.851e-5 | 1.0430e-4 | 1.3536e-4 |
| 1/16 | 7.997e-7 | 6.6967e-6 | 8.7147e-6 |
| 1/20 | 4.617e-6 | 2.7516e-6 | 3.5810e-6 |
| 1/24 | 8.560e-6 | 1.3292e-6 | 1.7299e-6 |
| 1/32 | 2.125e-5 | 4.2134e-7 | 5.4840e-7 |

**Rotation and momentum follow h⁴ to three digits.** Taking h=1/16 as reference, the predicted ratios (20/16)⁴ = 2.4414,
(24/16)⁴ = 5.0625 and 2⁴ = 16 are matched by the rotation residual at 2.4338, 5.0380 and 15.894, and by the momentum
residual at 2.4336, 5.0377 and 15.891. The h=1/8 to h=1/16 step gives 15.53 for momentum. Four spacings, two
independent identities, exponent 4.00.

**The nested boost residual does not converge monotonically.** It has a sharp minimum at h=1/16 and then grows as the
grid is refined further, reaching the h=1/8 level again at h=1/32.

## The anomaly is not the time step, the boundary, the profile or round-off

- Time step. At h=1/32, halving dt from 1/32 to 1/64 changes the nested boost residual from 2.12555e-5 to 2.12548e-5, a
  relative change of 3e-5. Rotation and momentum are likewise unchanged (4.2134e-7 against 4.2125e-7). The integrator is
  confirmed second order in dt by the energy drift, which falls by four under the same halving (−1.717e-6 to −4.293e-7).
  Every number above is time-step converged.
- Stability. dt/h = 1 at h=dt=1/32 would be the natural suspect, but the dt=1/64 run at dt/h = 1/2 gives the same
  answer, so this is not a Courant-type instability.
- Boundary. The reported boundary fraction is 4.18e-9 at h=1/32 against 4.03e-9 at h=1/16, essentially unchanged, and
  the physical box is identical at every spacing.
- Initial data. The profile is evaluated analytically at every grid point, with no interpolation from a coarse source.
  Its factor cos(2π·index/5) is a pattern across the five residues of the cell, which is a fixed configuration of the
  field multiplet in the smooth-limit sense, not a physical mode whose wavelength shrinks with h.
- Round-off. Both halves of the compared quantity scale as 1/h², so the normalized difference is insensitive to the
  overall magnitude, and pairwise reduction over 7.6e8 terms in double precision has a floor near 1e-14, nine orders
  below the measured residual.
- Phase and box. At h=1/16 the residual is 8.00e-7 for seed 0 box 12, 7.45e-7 for seed 1 box 12 and 1.79e-6 for seed 0
  box 18 (R398 data), so the minimum at h=1/16 is not an accident of one configuration. A seed 1 repeat at h=1/32 failed
  on a shared GPU and should be retried.

## Consequence for the article

R398's quoted series (7.97385, 0.69940, 0.04422, 0.002851, 0.000179 percent at h = 1 to 1/16) was read as an h⁴ approach
to exact relativistic symmetry, and the final figure was used to argue that the original 7.98% was predominantly a
discretization effect. That reading needs splitting in two.

1. For the rotation and momentum identities it is confirmed, and now with a cleanly measured exponent of 4.00 over four
   spacings rather than an inference from three points.
2. For the nested boost identity it is not supported. The 0.000179% figure sits at a minimum of a non-monotonic
   sequence, and at the finest spacing tested the residual is 2.1e-5, which is the same size as at h=1/8.

Until the cause is identified, the article should quote the h⁴ convergence from the rotation and momentum residuals,
and state that the nested third-order boost residual behaves anomalously under refinement. Nothing here bears on the
force-loss result, which is a property of the added mass term and was established analytically.

## Scope

One frozen field configuration, one massless rule, one diagnostic triple, times 0 to 64, peak over seven samples. These
are symmetry identities of the evolution operator on a fixed state. They are not clock measurements, not forces, and
they say nothing directly about bound objects.

## Replay

On cloudml2, in /tmp/boost398.ebJkscJO:

    PYTHONPATH=lib13 CUDA_VISIBLE_DEVICES=<gpu> python3 gpu416.py <h> 0 <dt> 12 [seed]

with h in {0.05, 0.041666666666666664, 0.03125} and dt in {0.03125, 0.015625}. Outputs q05.txt, q024.txt, p.03125.txt,
p.015625.txt, and the validation run v16.txt.
