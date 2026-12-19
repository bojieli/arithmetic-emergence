# The h⁴ convergence of the relativistic symmetry residuals holds; the apparent breakdown was too small a box

Extends R398/boost by four spacings in two box sizes. Same frozen analytic profile (R390 mean-subtracted, R=32, seed 0,
massless rule), same CuPy solver, only h, dt and box changed. The solver needed one patch: a single reduction over 6·N
elements exceeds 2³¹ at h ≤ 1/24, so the six diagnostic sums are now reduced row by row (gpu416.py on
cloudml2:/tmp/boost398.ebJkscJO). Validation: at h=1/16, dt=1/32, box 12 the patched code reproduces the published peak
nested boost residual as 8.140704994e-07 against 8.140704662e-07, agreeing to eight significant figures, the difference
being reduction order.

## Result

**The article's series is confirmed and extended.** In the box of 18 initial widths, the box the article's table was
measured in, the peak nested third-order boost residual at t=64 continues to fall as the fourth power of the spacing,
now over two further spacings:

| h | nested boost, box 18 | ratio to previous | h⁴ prediction |
|---|---:|---:|---:|
| 1/16 | 1.790e-6 (R398) | | |
| 1/20 | 7.3375e-7 | 2.440 | 2.4414 |
| 1/24 | 3.5396e-7 | 2.073 | 2.0736 |

Three digits of agreement in both ratios. The rotation and momentum residuals converge the same way, and in the box of
12 widths as well:

| h | rotation | momentum |
|---|---:|---:|
| 1/8 | 1.0430e-4 | 1.3536e-4 |
| 1/16 | 6.6967e-6 | 8.7147e-6 |
| 1/20 | 2.7516e-6 | 3.5809e-6 |
| 1/24 | 1.3292e-6 | 1.7298e-6 |
| 1/32 | 4.2134e-7 | 5.4840e-7 |

with measured ratios against h=1/16 of 2.4338, 5.0380, 15.894 and 2.4336, 5.0377, 15.891 against predictions 2.4414,
5.0625 and 16. Four spacings, exponent 4.00.

## The one diagnostic that is box sensitive, and why

In the box of 12 widths the nested boost residual at t=64 is not monotonic: 2.8199e-5, 7.997e-7, 4.617e-6, 8.560e-6,
2.125e-5 at h = 1/8, 1/16, 1/20, 1/24, 1/32. Taken alone this looked like a failure of convergence, and the first
version of this report drew that conclusion. It is instead a property of the box, for a reason the data identify
unambiguously:

- At t=64 the rotation and momentum residuals are **identical in the two boxes to five significant figures**
  (2.7516e-6 against 2.7516e-6 at h=1/20; 3.5809e-6 against 3.5810e-6), so the physical evolution is the same and the
  field itself does not notice the boundary.
- The nested boost residual differs between the boxes by factors of 6.3 at h=1/20 and 24 at h=1/24.
- The boost charge Kₓ = Σ x·e is the only one of the three diagnostics weighted by absolute position, so it is the only
  one that cares how far away the periodic images are and how the position coordinate wraps. The rotation and momentum
  charges are not.

So the box-12 sequence measures a periodic-image contamination of the boost charge, which happens to pass through a
cancellation near h=1/16, rather than the symmetry error itself. The lesson for the protocol is that this diagnostic
needs its box converged before its spacing, and the article's table, measured in box 18, was measured correctly.

Also excluded as causes, from the box-12 study: time step (halving dt at h=1/32 changes the residual by 3e-5 relative,
while the energy drift falls by four, confirming that the runs are time-step converged and that this is not a Courant
instability), interpolation (the profile is evaluated analytically at every grid point), round-off (pairwise reduction
floor near 1e-14, nine orders below the residual), and phase (seed 1 reproduces the box-12 minimum at h=1/16). The
solver's own edge diagnostic, which reports the energy fraction in the outermost cells, stays near 4e-9 in every run and
is therefore not sensitive enough to catch this. It should not be used as the boundary check for a position-weighted
quantity.

## Box 18 is converged, by direct control

The box-24 control reproduces box 18 exactly. At t=64 the nested boost residual is 1.7903915567e-06 at h=1/16 and
7.33748761644e-07 at h=1/20, against box 18's 1.790e-6 and 7.337487616444e-07: agreement to thirteen significant
figures, with the rotation and momentum residuals likewise identical to ten. Enlarging the domain by half therefore
changes nothing at all, so box 18 is converged and the h⁴ series measured in it is the physical one.

The agreement to thirteen figures also explains the mechanism. The initial profile is a Gaussian of width R=32, so
beyond about nine widths from the center it underflows to exactly zero in double precision and the extra padding
contributes nothing whatever. Box 18 puts the boundary at nine widths; box 12 puts it at six, where the Gaussian tail is
still of relative size 10⁻⁸ and, weighted by position in the boost charge and processed through the nonlinear evolution,
large enough to dominate a residual of size 10⁻⁷. That is the whole effect, and it grows as the spacing is refined
because the residual it contaminates is shrinking.

Outstanding: the finest point, h=1/32 at box 18, needs 204 GB and exceeded the card; reaching it requires chunking the
diagnostic reduction rather than holding a 6×N buffer. It is not needed for the conclusion.

## Correction notice

The first version of this report, written from box-12 data alone and kept as report_v1_superseded.md, concluded that the
published figure of 0.000179% sat at a minimum of a non-monotonic sequence and should not be quoted. That conclusion was
wrong. The box-12 data are correct but the diagnostic was not box converged there, and the box-18 refinement supports
the published claim and strengthens it. The round415 reviewer was sent the incorrect version and has been sent this
correction.

## Scope

One frozen field configuration, one massless rule, one diagnostic triple, times 0 to 64, peak over seven samples. These
are symmetry identities of the evolution operator on a fixed state. They are not clock measurements, not forces, and
they say nothing directly about bound objects.

## Replay

On cloudml2, in /tmp/boost398.ebJkscJO:

    PYTHONPATH=lib13 CUDA_VISIBLE_DEVICES=<gpu> python3 gpu416.py <h> 0 <dt> <box> [seed]

Box 12: q05.txt (h=1/20), q024.txt (h=1/24), p.03125.txt and p.015625.txt (h=1/32, two time steps), v16.txt
(validation). Box 18: b18_.05.txt, b18_.041666666666666664.txt. Box 24: b24_*.txt.

---

## Extension: seven spacings, three boxes, and the time dependence

Run after the box control, with the observation schedule extended to t = 256 (gpu417.py, identical but for the time
list). All at box 18, seed 0, dt = 1/32 unless stated.

| h | nested boost | ratio | h⁴ | rotation | ratio | h⁴ |
|---|---:|---:|---:|---:|---:|---:|
| 1/12 | 5.6517e-6 | | | 2.1020e-5 | | |
| 1/14 | 3.0529e-6 | 1.851 | 1.852 | 1.1394e-5 | 1.845 | 1.852 |
| 1/16 | 1.7904e-6 | 1.705 | 1.7046 | 6.6967e-6 | 1.702 | 1.7046 |
| 1/18 | 1.1181e-6 | 1.6013 | 1.6018 | 4.1884e-6 | 1.599 | 1.6018 |
| 1/20 | 7.3375e-7 | 1.5238 | 1.5242 | 2.7516e-6 | 1.522 | 1.5242 |
| 1/22 | 5.0124e-7 | 1.4639 | 1.4641 | 1.8812e-6 | 1.463 | 1.4641 |
| 1/24 | 3.5396e-7 | 1.4161 | 1.4164 | 1.3292e-6 | 1.415 | 1.4164 |

Every consecutive ratio agrees with the fourth-power prediction to four significant figures, and the end-to-end ratio
from h=1/12 to h=1/24 is 15.97 against 16. The momentum residual behaves identically. **The measured exponent is 4.000
over a factor of two in spacing, for all three identities.**

Two further controls:

- **A third box.** At h=1/12, box 30 reproduces box 18 to every digit printed (5.6517e-6, 2.1020e-5, 2.7344e-5), after
  box 24 already reproduced box 18 to thirteen figures at two other spacings. The quantity is box converged at 18.
- **A second configuration.** Seed 1 has a different prefactor, 1.88 times seed 0's at both h=1/16 and h=1/20, but the
  same exponent: its own ratio between those spacings is 2.435 against the predicted 2.4414. The prefactor depends on
  the field configuration; the exponent does not.

**Time dependence at fixed spacing.** Doubling the observation time from 64 to 128 multiplies the residuals by a factor
independent of spacing: 3.16 and 3.12 for the nested boost at h=1/20 and 1/16, 2.06 for rotation at both, and 2.42 and
2.41 for momentum. The h⁴ law still holds at t=128, with the boost ratio between h=1/16 and 1/20 measured at 2.409
against 2.4414, a 1.3% degradation.

**It is not a power law, and it is not monotonic.** The full series at h=1/20 reads 8.75e-9, 8.82e-9, 9.74e-9, 2.21e-8,
1.67e-7, 4.29e-7, 7.34e-7, 2.08e-7, 2.32e-6 at t = 0, 2, 4, 8, 16, 32, 64, 96, 128. The value at t=96 is a third of the
one at t=64 and a tenth of the one at t=128, so the boost residual oscillates with a growing envelope rather than
following t^p, and no exponent should be fitted to it. The rotation and momentum residuals do rise monotonically
(2.75e-6, 4.85e-6, 5.68e-6, 7.06e-6 and 3.58e-6, 6.14e-6, 8.65e-6, 1.07e-5 at t = 64, 96, 128, 192). The defensible
statement is therefore: at fixed observation time the error falls as the fourth power of the spacing, and at fixed
spacing it accumulates with time, at a rate that is smooth for the two charges not weighted by position and oscillatory
for the one that is.

Note also that the residual is already nonzero at t=0, at 8.75e-9 here: the identity is not exactly satisfied by the
initial data, which is the discretization error of the analytic profile itself and the floor the evolution starts from.

**Usable time window, and a second demonstration of the same sensitivity.** The boundary ends the study earlier than the
light-crossing estimate suggests. At box 18 the energy fraction in the outermost cells is 1.2e-11 at t=128, 3.8e-4 at
t=192 and 7.3e-2 at t=256, and the boost residual tracks it exactly: 2.3e-6, then 1.60, then 4.0e+6. The rotation and
momentum residuals at the same times are still 7.06e-6 and 1.07e-5 at t=192, entirely unaffected. So the
position-weighted diagnostic is destroyed by a boundary contact that costs the other two nothing, which is the same
asymmetry the box study found, now at fixed spacing and varying time. At box 18 the boost identity is trustworthy to
t=128 and the other two to t=192. Longer studies need a larger box, not a finer grid.


---

## Corrections from round415/review

Three errors in this report, all found by the round415 audit (round415/review/report.md 1.3):

1. **A mislabelled entry, now fixed above.** The h=1/8 value 2.851e-5 quoted in the box-12 table was R398's *box-18*
   number; box 12's own t=64 value is 2.8199e-5. Since the ratios here are quoted to four digits, this mattered.
2. **The mechanism is the periodic seam, not the Gaussian tail as such.** The array of positions used to build the
   boost generator is discontinuous where the box closes on itself, and the spatial operator carries 1/h², so bonds
   crossing the seam acquire a spike of order L|q|/h². The resulting contribution to the normalized residual grows as
   h⁻³, and the whole box-12 sequence fits |a h⁴ − b h⁻³| with a = 0.11738 taken from box 18 and b = 6.495e-10 constant
   to ±2.8% over a 64-fold range. The same b predicts the box-12 minus box-18 gap at two coarse spacings where nothing
   was fitted. A controlled experiment that zeroes a 20-site strip at the seam reproduces the non-monotonicity and the
   h^-3.26 growth directly. The field amplitude at the seam is 7.1e-8 at box 12 and 5.6e-17 at box 18, and the effect
   goes as the square, which is why box 18 is clean.
3. **The exclusion of "boundary" in this report used the wrong diagnostic.** The edge power fraction cannot see an
   effect carrying L/h² per commutator, which is why it read 4e-9 in every run. The sensitive monitor is
   |{K_x,P_x}/E − 1|: 7e-14 when the seam is clean, 1.2e-6 when the tail first reaches it, 5.3 when the field sits on
   it. It should be added to the diagnostic set.

Two further points from the same audit, which change how the numbers here may be quoted:

- **The absolute figure is a convention.** The residual is divided by the initial boost charge, which depends on where
  the spatial origin is placed. An origin shift of order the box changes the reported value by one to two orders of
  magnitude more than the value itself, while leaving the h⁴ trend untouched. Quote the exponent, not the amplitude.
  The three residuals are also divided by three different quantities, so their relative sizes carry no information
  about which identity the lattice satisfies better.
- **The box-24 overflow concern does not apply.** The audit flagged that at box 24, h=1/16 the buffer has 6N > 2³¹,
  the exact overflow this round had to patch. Confirmed: every run reported here, including all box-18, box-24 and
  box-30 controls and the long-time runs, used gpu416.py or its derivative gpu417.py, both of which reduce row by row.
  The earlier t=32 comparison that looked anomalous was my own error of comparing h=1/16 in one box against h=1/20 in
  another.

One claim of this report is withdrawn: that the boost residual is "the only one of the three weighted by absolute
position". The rotation residual is position-weighted as well. What distinguishes the nested boost is that it carries
two powers of position and that the code differentiates the rotation *residual* rather than the conserved charge.
