# Independent verification of seven claims about time, clocks and orbits

Round423, 2026-12-15. Pure mathematics: no machine, no measurement. The review itself is `verify.md` in this
directory, with the symbolic checks in `checks.py` beside it (all assertions pass under sympy). This file exists so the
round's record matches the project's convention.

No claim was refuted. Verdicts in one line each.

**1, relational time from two readouts: proved under stronger hypotheses than stated.** Injectivity is needed on a
known set containing the orbit, not merely on the orbit, and two real readouts can never separate the orbits of a
phase space with n >= 2. At a clock turning point the relation folds into two branches and is no longer a function of
that readout. An unwrapped clock is a function of the ordered history, not of phase space.

**2, time recovered from the kinetic form: proved, and correctly attributed.** This is the energy-integral
time-recovery equation accompanying the Maupertuis–Jacobi geodesic principle (Arnold §45 D), not Jacobi's principle
itself; the geodesic statement was never used. Continuity at a turning point holds only as a convergent improper
integral.

**3, only affine clocks keep the law autonomous: proved, and stronger than stated.** The conclusion extends to n = 2,
and **fails for n = 1**, with an explicit counterexample family. Four hypotheses must be made explicit: the law must
hold on an open set of phase space, the force must be velocity independent, the potential gradient must be nonzero on a
dense set, and one law must hold across energies.

**4, the redundancies of time: items proved, completeness qualified, one redundancy missed.** The unit is a relabelling
within a family of Hamiltonians rather than a symmetry of a fixed one. Completeness holds as the affine group for
n >= 2 within the clock class of claim 3. **Missed:** in the degree-four smooth limit, X -> kappa X(kappa x, kappa t)
is a genuine symmetry, tying the unit of time to amplitude and length together.

**5, no global time function: proved, but (c) is the weakest available form.** The critical-point argument uses only
the equilibria, which the standard global time problem removes anyway. The real obstruction is recurrence: any periodic
orbit, compact invariant set or compact energy surface already forbids a global time, by Poincaré recurrence and
Conley's theorem.

**6, the time-dilation identity: proved, with its scope sharpened.** It uses no periodicity, stationarity or
localization. "Every covariant timescale dilates by gamma" holds for events at the same rest-frame position; otherwise
the tilted-slice formula applies. Not covered: laboratory-slice aperture integrals, laboratory-slice centroids,
pointwise tensor components, and spectra at a fixed laboratory point. The project's phase readout uses p/gamma and is
therefore covered for packets symmetric about the worldline.

**7, orbit stability and the dimension selection: proved, with four qualifications.** "Only d = 3 at first order" holds
among d >= 3 only, since any d < 4 has it. **Stable is not bound**: E²/m² = (1−x)(1 + (d−3)x), so the d = 5 orbits with
1/4 < x < 1/2 are stable but exceed the rest energy of their constituents. The d = 5 and 6 thresholds are strong-field
statements resting on homogeneity-dependent parts of the model. The 2/(4−d) binding exponent follows from
Schrödinger–Newton scaling and needs an exactly massless mediator, 2 < d < 4, a conserved charge with nonzero mass, and
a nonzero first derivative of that mass along the flat direction — but **not** degree-four homogeneity, which only
supplies those ingredients without tuning. The supporting fits overshoot by 0.1%, 1.7%, 3.8% and 7.0%, and by 17% at
d = 3.75, over narrow charge windows.

Corrections arising from this round were applied to round412/dimension/report.md, round417/relational/report.md and the
article the same night. References to Hájíček, Kuchař, Isham, Conley and Lieb were cited from memory and not re-read.
