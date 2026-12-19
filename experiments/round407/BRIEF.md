# Shared brief for round 407+ agents (written by the coordinating session, 2026-12-14 late evening, UTC+8)

**→ Start at `HANDOFF.md` in the repo root** (written 2026-12-15): the two-potential trap, the oscillation/fitting rules, running work, and next steps. Read it before interpreting any run.

## Research question
"Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers
experience three spatial dimensions, universal relativistic time, stable matter and gravity?"
Work lives in ~/arithmetic-emergence (rounds round1..round406). Article: round371/article/article.md (28 sections;
edits are applied through change.py + render.sh there; DO NOT edit the article yourself, the coordinator does it).

## Canonical unified model (R372), read these before working
- round372/canonical/protocol.md : H = (P'P + F(Q)' M F(Q) + Q' G Q)/2, F(Q)=Q+Q^2/2, X=1+Q.
  M = arithmetic/counter transformations (twisted step (x,y,z)->(x,y+1,z+x), counter z mod 5), G = fifth-step spatial gradient.
- round404/geometry/report.md : smooth limit. 625-component field X, L = -<dX.dX>/2 - V(X), V=<X^2 M0 X^2>/8.
  With rho=sqrt<X^2>, g=rho^2*eta: exactly Nordstrom-type scalar gravity, R = 6T. Attraction yes, long-wave light bending zero.
- round405/mass/report.md : M_grav = E - dD/dt (gravitational charge equals energy for periodic localized objects).
- round406/audit/report.md : no exactly periodic localized object with finite frequency list (original rule).
- round406/lift/report.md, instability.md : revised counter rule V_new=[V(X)+V(TX)]/2 has a continuous counter-rotation symmetry,
  rotating (Q-ball-like) exact solutions; stable at small charge (b=1,1.2), unstable in a y-dependent direction at b>=1.6.
- round397/local, round395/local, round393, round392 : moving-clock timing at matched local speed, GPU code core.cu / refine.cu.
- round373/pair, round374/mixed, round382, round399..403 : two-packet attraction, equivalence tests, light-like wave tests.
- round396/dimension : dimension criterion. round383/research-plan.md : earlier plan. round379/literature : related work.
Existing GPU solvers are CUDA C++ built with /usr/local/cuda/bin/nvcc on the cloud boxes (see round397/local/start.sh,
build1.py, launch1.py and the remote dir named in each round's `host` file; remote /tmp dirs may contain core.cu sources).
Reuse them instead of rewriting when possible.

## Conventions (keep them)
- New work goes in ~/arithmetic-emergence/round4NN/<name>/ using YOUR assigned round number.
- Write protocol.md BEFORE running (question, setup, decision criteria, controls). Write report.md AFTER with numbers,
  scope limits, negative results stated plainly, and how to replay. Keep scripts and small result files locally; record
  the remote working dir in a `host` file. Copy results back; never leave the only copy on a cloud box.
- Academic rigor: controls, resolution/time-step/box convergence, predictions fixed before measurement, no refitting,
  say what was put in by hand versus what was measured. Circularity must be called out. A clean negative result is valuable.
- Report plain numbers. No hype. If something contradicts an earlier round, say so.

## Machines
ssh aliases cloudml (4 GPUs, 196 cores), cloudml2 (8 GPUs, 222 cores), cloudml3 (8 GPUs, may still be booting; if ssh fails,
run `mier-connect ssh cloudml3` once and retry every couple of minutes). Do heavy CPU work on the cloud boxes, not on the Mac.
cloudml root disk (/tmp) is 100% FULL: on cloudml work under /public-tools/<newdir> (62G free). cloudml2 /tmp has 26G free.
Do not fill disks: do not dump full 3D fields unless needed, delete your own scratch dumps after copying summaries.
The GPUs are reclaimed by the platform when utilization is low. YOU MUST KEEP EVERY GPU ASSIGNED TO YOU BUSY with useful
runs for the whole time you work, and before you finish leave a queue (a nohup driver script that runs a list of
scientifically useful jobs back to back for >= 8 hours, e.g. resolution/box/time-step refinements, more seeds, longer times)
on each of your GPUs. Only use the GPUs assigned to you. Do not kill processes you did not start, except where your brief
says a running job is yours to manage.
Use CUDA_VISIBLE_DEVICES=<index> per process. Check with nvidia-smi before launching.

## Final message
End with a compact report: question, what was run, key numbers (with convergence evidence), verdict
(established / partial / refuted / inconclusive), what is queued and where results will appear, and suggested article changes.

## Established as of round416 — take these as given

Written by the coordinator after rounds 413 and 416. Each is either proved or measured; the report named is the source.

- **The cell is the Heisenberg group mod 5.** Arithmetic in this model is two different things. Addition mod 5 is a
  conserved charge and does not involve the twist. Multiplication is a uniform magnetic flux r/5 per plaquette, so the
  rest frequencies are lowest Landau levels of a Harper operator, with m2 = sqrt((5 - sqrt 5)/16) = 0.415626938 exactly
  and 5-fold degeneracy per charge. (round413/structure)
- **Energy does not select multiplication in general.** The threshold criterion picks the multiplication rules uniquely
  for odd counter sizes 3 to 13 and fails for every odd size from 15 to 31, primes included. Do not cite primality.
  (round413/structure 1.7)
- **rho is the dilaton** of an exactly scale-invariant smooth limit, and round405's M_grav = E - dD/dt is the dilatation
  Ward identity, which for a periodic bound object is the virial theorem. (round413/structure 2.1-2.2)
- **The coupling has no free parameter: G = 1/(4 pi rho_0^2)**, equivalently 24 pi G = 6 at rho_0 = 1. Never fit a
  gravitational coupling; predict it. (round413/structure 2.3)
- **The long-range mode is exactly massless at every lattice spacing**, because the line of uniform configurations is an
  exact set of equilibria. There is no screening length. Do not include one. (round413/structure 2.4)
- **No scalar theory bends light.** For any local Lorentz-invariant two-derivative theory of finitely many scalars, a
  source moving at speed v carries sqrt(1 - v^2) times its resting charge, the two-body interaction carries
  (1 - v1^2)(1 - v2^2), and rays are exactly straight in any static background. d = 0 for the whole class, with no
  freedom. A model that bends light must contain a helicity-2 field. (round413/structure 3.1-3.3)
- **Consequence, CORRECTED twice (round419/math and round415/review; the two agree).** The deflection of a probe of
  speed v past a source of energy M at impact parameter b is 2GM(1-v^2)/(b v^2), that is (2GM/b)(1/v^2 + gamma) with
  gamma_PPN = -1 exactly: always weaker than Newton, never stronger, zero for light. Verified three independent ways in
  round415/review 2.2. The ACTIVE and PASSIVE gravitational charges BOTH fall as 1/gamma, so their equality survives;
  what rises is the inertia, and the violated statement is charge proportional to inertia, with ratio 1/gamma^2. The
  fractional deficit against Newton is v^2 transverse and 2v^2 longitudinal. There is NO violation for a stationary
  bound body: the pressure integral vanishes by the virial theorem, so its charge is its whole energy, binding
  included. Unbound null radiation does not gravitate at all. Do not claim a violation for bound matter, and do not
  say passive mass rises as gamma.
- **The 0 <= d <= 2 family is massless scalar-tensor gravity with d = 1 + gamma_PPN**, and Cassini bounds gamma - 1 to
  (2.1 +- 2.3)e-5. The attraction this project measures is the component observation says must be nearly absent.
  (round413/structure 4.0)
- **rho cannot become the metric's scale.** R[rho^2 eta] = -6 rho^-3 box rho, and the model's radial action is the
  conformal sector of Einstein-Hilbert with the opposite sign, so a metric completion has negative G and ghosts.
  (round413/structure 4.5)
- **The continuum limit is Lorentz invariant, and the lattice reaches it as h^4.** Rotation and momentum residuals give
  exponent 4.00 over seven spacings in a box verified converged at 18, 24 and 30 widths; the nested boost residual
  agrees with h^4 to four significant figures over the same range. Independently, round411 measured the same fall on a
  completely different observable, the internal frequency of an exactly boosted bound object: the FIRST halving of the
  spacing gives 16.2, 15.7, 16.1 and 18.0 against h^4's 16.0 in all four ladders, and at h = 0.25 the absolute deviation
  is 3.5e-8 to 1.3e-7 — a boosted bound clock keeps relativistic time to better than one part in 10^7. Do NOT quote a
  single fitted exponent for that observable: the SECOND halving scatters (22.8, 10.9, 20.4, 4.4) and one ladder changes
  sign, which is a subleading opposite-sign error term appearing at the 1e-8 level, the same situation round416 hit in
  a box too small. Universal relativistic time for a true bound object is a theorem of the limit: measure how fast
  a deviation vanishes, not whether it exists. (round416/floor, round411/qclock)
- **The old clock discrepancies are explained and are not about time.** A kicked packet is NOT a boosted packet (1-5%
  excited; relational-law mismatch 0.15-0.64 against 0.05-0.08 for an exact boost, round417). An accelerated object's
  residual 1e-4 to 1.5e-3 is preparation, not lattice: unchanged to three figures under fourfold refinement, shrinking
  with gentler acceleration, oscillating through zero at the breathing period (round411). The simple late-window rate
  estimator is biased by up to 0.16 pp even for an exact boost; use a history estimator (round417). And R393-397 ran at
  spacings where the rule's own boost-closure defect is 8% and 3%, 6 to 40 times the discrepancy discussed
  (round415/review 1.2).
- **An exact rotating solution does not radiate.** Power out is bounded by 4e-10 of E per unit time and changes sign
  between spacings. The rotation is motion along a symmetry direction, not a time-dependent source. Do not assume a
  rotating object radiates into the massless mode. (round411)
- **For an exactly periodic object the gravitational-charge identity is exact, not averaged**, and Q = E holds across a
  13-member family to between 8e-11 and 1e-9. (round411, first reported in round406/lift)
- **Protocol warnings.** (a) The nested boost residual needs its BOX converged before its spacing. Box 12 is
  contaminated, boxes 18, 24 and 30 agree. The cause is the periodic SEAM, not the tail as such: the position array is
  discontinuous where the box closes, and the spatial operator carries 1/h^2, so a 1e-7 amplitude at the seam gives an
  error growing as h^-3. The whole box-12 sequence fits |a h^4 - b h^-3| with a from box 18 and b constant to 2.8%.
  The solver's edge power fraction (4e-9 in every run) cannot see this; the sensitive monitor is |{K_x,P_x}/E - 1|,
  which reads 7e-14 when clean and 1.2e-6 when the tail first reaches the seam. (b) The ABSOLUTE value of that residual
  is convention: it is normalized by a charge that depends on where the origin is put, and an origin shift of order the
  box changes it by one to two orders of magnitude. Quote the exponent, never the amplitude. (c) Note also that
  rotation is position-weighted too; the nested boost is distinguished by carrying TWO powers of position and by
  differentiating a residual. (round415/review 1.3, round416/floor)
- **Scale invariance at D=4 buys three things and not two others** (round415/review 2.4). It buys: the single emergent
  conformal metric and R = 6T; the tracelessness that makes the source of the long-range field the matter trace; and
  the absence of any free constant, G = 1/(4 pi rho_0^2). It does NOT buy the masslessness of that field, which comes
  from the exact flat direction, exists in any dimension and survives the lattice; and it does NOT buy the dimension
  criterion, whose critical dimension is d = 4 SPACE (D = 5 spacetime), a different statement from quartic marginality
  at D = 4. Do not present either as a consequence of marginality.
- **The model has no static matter-FILLED cosmology; isolated matter does not roll the background at all.** With a free
  background in a periodic box nothing clumps, because the background collapses first (round410/formation). But the
  derivation (round424/flat) corrects what that means. The exact law is box(rho) = T_m/rho, a tadpole: the source has
  no restoring force to work against because every mass is proportional to rho. For cold matter the collapse time is
  rho_0*sqrt(2*Omega/M) = 1/sqrt(2*pi*G*eps), the FREE-FALL time, NOT sqrt(2/rho_0); at fixed source the dependence on
  rho_0 is +1/2 or +1, not -1/2, so round410's agreement was with a source scaled along with the background. **A roll
  requires a nonzero k=0 component of the source: a periodic box or matter filling space.** For an isolated object in
  infinite space delta-rho = -M*theta(t-r)/(4*pi*rho_0*r): the apparent fall over a large ball is the field filling the
  light cone, and once it reaches the boundary Gauss's law cancels it and the average stops. So the correct statement
  is the ordinary one that gravitating matter collapses, on the free-fall timescale, exactly as in Newtonian gravity
  and GR. Do NOT write "no stable vacuum once matter is present": it is too strong and it is not peculiar to this
  model.
- **No scale-invariant term can stabilise rho at a nonzero value: a theorem** (round424/flat, by Euler's theorem). For
  any degree-four homogeneous W, at a critical point X_0 != 0 one has W = 0, the whole ray critical, and H.X_0 = 0, so
  the radial fluctuation is exactly massless and an isolated minimum is impossible. The restoring force on the zero
  mode IS the mediator's mass squared: -(k^2+m^2) delta-rho_k = T_k/rho_0 is solvable at k=0 only if m != 0. So "the
  flat direction protects masslessness" and "the uniform mode cannot be stabilised" are one fact stated twice.
- **G does not run observably even while rho falls.** A quantum's field delta-rho = -mu/(4*pi*r) is independent of rho,
  so G*m1*m2 = mu1*mu2/(4*pi) is fixed; G_flat = 1/(4*pi*rho^2) grows only because flat-frame masses m = mu*rho shrink.
  A slow roll is locally a dilatation: flat-frame sizes grow as 1/rho, binding energies fall as rho, proper sizes stay
  constant, and **nothing unbinds**. (round424/flat)
- **Structure growth matches the parameter-free coupling dynamically** (round410): measured over predicted is +3.1%
  (rms 3.9%) at rho_0 = 1e-4, +5.5% and +9.7% at a quarter and four times that, using 4 pi G = 1 from
  G = 1/(4 pi rho_0^2), no screening, nothing fitted; the no-attraction control runs at 4-11% of prediction.
- **A formed object carries the E/(2 pi r) tail; a contact-bound one does not.** Validated on a known ball (0.996),
  bracketing 1 on formed objects, 0.000-0.004 in the control. Use this tail as the test that an object is genuinely
  bound by the long-range field rather than by contact. (round410)
- **What forms is not the known rotating branch**: formed objects carry 10-50x its charge and rotate at rates no
  coherent ground-state rotor can. Do not identify them with the round406 family. (round410)
- **Low velocity spread is not a clean test**: below about 0.05 the no-attraction control also forms long-lived lumps
  by a contact instability. Use spread >= 0.15 and density <= 1e-4. (round410)
- **A null result in a box smaller than a few Jeans lengths means nothing** (round420/grid). The Jeans wavenumber is
  k_J = (4 m^3 rho_J)^(1/4). At rho_J = 1e-4 a box of L = 128 shows NO clumping at all for T = 850, while L = 512
  clumps strongly (factor 2.00 -> 22.7 by t = 400, about 2.6 free-fall times). Every earlier small-box null result in
  this rule is therefore uninformative. Check k_J before reporting that nothing forms. Separately, position-weighted
  quantities need L >= 4 rms radii even when the energy has converged: rms at L = 40/60/80/120 is
  17.45/19.094/19.177/19.179 while E is converged to 1e-5 by L = 60.
- **Matter forms by itself in d=3 and the objects are the solved branch** (round420/grid). Formed objects sit within 3%
  of the stationary branch in energy when dilute, 8-21% after mergers; two charge-135 lumps merge to charge 251 with
  E = 76.10 and omega = 0.2256 against the branch's 74.82 and 0.2277 (1.7% and 0.9%); a charge-38.4 pair agrees to
  0.3%; a sub-circular boost inspirals to the same object. Attraction-off control: clumping factor stays 2.00 and
  min Y = 1.0000 exactly. At rho_J >= 1e-3 peaks form then partly re-disperse, because a merged object there has 53%
  binding and a closed box cannot radiate it away.
- **The window instability is an internal-cell (y-residue) mode, NOT a spatial one.** Do not call it a sideways or
  transverse instability. Inside the J = 52-95 window, 24 spatial perturbation runs (l=1, l=2 m=0, l=2 m=2, noise at
  eps=0.03) all decay with |lambda| <= 2.4e-3, while the internal mode grows at 0.0156-0.0310. (round420 corroborating
  round412)
- **A Dirichlet box with a monopole-tail ghost is WRONG for a lump pair** (round420). The ghost coefficient from the
  measured source misses the sum of monopoles (75.6 against 92.5) and the mismatch deposits about 160 energy units on a
  total of 92 — an error that does not shrink with the box and grows as 1/h. Use periodic with the background pinned.
- **The published boost amplitude is a convention, not a measurement** (round422/invariant). At fixed spacing, box,
  configuration and time the statistic has a ZERO and a POLE within 2% of the box width of the origin used — the pole
  at the field's own energy centroid K_w/E — so shifting the origin by under a fifth of a profile width moves it from
  1.06e-9 to 3.15e-3. The numerator is an exact quadratic in the shift and the divisor exactly linear; predicting one
  shift from three others holds to 1e-10 even where the diagnostic is physically destroyed, because it is algebra. The
  EXPONENT is 4.00 at every origin over seven spacings, with the family differing by a flat factor 7.1. **Quote the
  exponent, or quote the Wigner angle; never quote this amplitude.**
- **The quotable origin-free number is the Wigner rotation: 6.2e-6 at h=1/16, exponent 4.011** (round422). Two
  perpendicular boosts applied in both orders must rotate by the product of the rapidities; the lattice falls short by
  that much, with consecutive ratios matching h^4 to 0.04-0.7%, unchanged by box (9 digits), time step (6 digits) and
  substep count (9 digits). It has a floor near 1e-8, so t=0 is a bound and t>=16 are measurements. Its sign-averaging
  removes an odd-in-xi BCH term; its stability bound is xi|x|/h <~ 1.
- **The edge power fraction is the WRONG contamination check; use the bracket monitor** (round422). |{K_x,P_x}/E − 1|
  reads 2.2e-16 to 1.1e-15 in a clean box, flat in t and h, and grows as h^(-2.04) in a contaminated one — the single
  [G,x] commutator's counting — while the edge power fraction stays constant to 11% across the same 4x refinement.
  Above about 1e-12 is contamination. Box 12 fails at every spacing from 1/16 down; boxes 18 and 24 pass. In time the
  monitor jumps eight orders exactly when the residual is destroyed, and **box 24 is trustworthy to t=256, four times
  longer than box 18** (physical 2.64e-5 there against box 18's contaminated 0.787).
- **In the original clock runs the PROFILE, not the kick, carried most of the excitation** (round408/clocks). The
  amplitude-1.2 packets breathe by 36% (species 1) and 44% (species 2) AT REST before any kick, against 4% and 7.8% at
  amplitude 1.0; the kick adds little on top. Changing only that amplitude moves the timing discrepancy by a median
  0.183 pp and up to 0.674 pp, sometimes reversing its sign. Species agree to 0.024/0.047 pp when better prepared and
  disagree by 0.098/0.212 pp when not. Check what the profile does at rest before attributing anything to the launch.
- **Do not match a speed on a late-window fit** (round408 bug 2). Refitting the same trajectory from t=315 instead of
  t=210 moves the fitted speed by a median 1.15e-3 and up to 9.05e-3 — 10 to 90 times the 1e-4 tolerance that was
  pre-registered — because these objects do not move at constant speed. Match on a window-independent speed: the
  history-estimator trajectory slope, or total displacement over the whole post-relaxation window.
- **U'' at fixed J is NOT the static screening mass** (round427/polarisation). It is the uniform-mode curvature; the
  two differ by the Jeans term, and since U has no stationary point at nonzero rho_0 it is a curvature along a rolling
  trajectory rather than a mass about an equilibrium. The limits do not commute: fixed J is right for the uniform mode
  (q->0 first), fixed F(omega) for the static response (zero frequency first, and only after quanta have streamed
  across a probe wavelength, t >> 1/qv). Values at rest across the four defensible ensembles are 0, -1, +1 and
  -infinity; at fixed J a bath at rest gives exactly 0, because U is linear in rho there. **Always state which ensemble
  a predicted coefficient came from.**
- **A k=0 response in a periodic box with a uniform source is not well defined.** The amplitude rolls instead of
  settling, perturbations have the secular solution delta-rho ∝ d(rho_0)/dt, and at finite q the drift enters at the
  same order as m^2 and likewise linearly in the bath energy — so **lowering the bath energy never separates them**. A
  windowed fit of a k-independent shift measures the fixed-J curvature plus drift and Jeans growth, not a mass.
  (round427)
- **Reproducibility across parameters does not make a number physical.** Round421's self-energy coefficients were
  stable across wavenumber, energy, box, spacing, seed and amplitude, and were cited here as evidence they were real;
  a deterministic artefact is exactly that reproducible. Ask what else is deterministic before concluding a stable
  number is physics. (round427 correcting round421)
- **Before measuring any internal frequency in a background, run this check** (round418/probe). There is an exact
  lattice identity omega(lambda, mu) = sqrt(lambda) * omega(1, mu) for any state, provided P -> P_0/sqrt(lambda). A
  packet prepared in isolation and then placed in the background VIOLATES it; the bound state of that background does
  not. In round418 this error manufactured a convincing 22% violation of universality, complete with a species split
  and a spacing trend that looked like a continuum-limit story. Preparing the probe properly — profile dilated by
  (1-2Phi)^(-1/2), momentum scaled by sqrt(mu/lambda) — moved the response from +0.074 with the WRONG SIGN to -1.003 and
  -0.998. The identity also calibrates the observable's own floor at 1-3%.
- **Given a helicity-2 field inserted by hand, this lattice couples to it universally** (round418). Light bends by 4A/b
  to 0.02%; both packet species fall with A_tot/A = 1 to 0.7%; both species' clocks redshift correctly to 2% once
  prepared as bound states of the background; the signal delay is 1.027. So d = 2 for the COUPLING. d itself stays
  underived, because the tensor is inserted rather than generated. The obstruction is now isolated to the source: a
  source that does not conserve momentum cannot consistently source a helicity-2 field, and this rule conserves momentum
  only approximately at finite spacing. Its SIZE, not its existence, decides feasibility, and nobody has measured it.
- **Verify your verifications** (round418). Two "identical" comparisons in that round were vacuous: a GPU
  out-of-memory with stderr suppressed produced two EMPTY files, and `cmp` called them identical. Check row counts, not
  just exit status. Also: fp32 cannot do weak fields — a bending coefficient appeared to drift 2.3% purely from
  single-precision centroid noise.
- **Measure dω/dk before calling a bath relativistic.** The twist has period 5 in x, so the Brillouin zone folds at
  multiples of π/5 and those momenta are band extrema with **exactly zero group velocity** (measured: −7e−15 at qb =
  π/5, with curvature ω·d²ω/dk² = −2.4808, negative). Round421's `HOT1 = ('chg',[100])` at qb = π/5 was taken for a
  relativistic bath and does not stream at all. The charged band is also nowhere of the form ω² = M² + 2 − 2cos k —
  true/naive ratio 1.32 → 0.21 across the zone, implied M² negative, ω non-monotonic in k. A Bloch momentum is not a
  velocity: finite-difference the lattice's own `charge_mode`, and pick momenta away from multiples of π/5.
- **A fit's window is part of its result.** Round421's reported bath coefficient (−2.11) was a one-period sub-window
  value while the code's declared primary estimator was the four-period fit (−8.90); exact theory predicts both
  (−2.15 and −8.1). A driven-response fit is linear in the perturbation only while ε(2πw)²/q² ≪ 1, which fails at long
  wavelength for wide windows — so quote the window with the number, and check the linearity condition per wavenumber
  before claiming k-independence.
- **Bath screening is not a function of χ alone — the group velocity matters independently.** Measured at the long-wave
  probe: j = 75 (χ = 0.4439, streaming, u = 0.492) gives m²/e_bath = **+0.5039**, while j = 100 (χ = 0.4183, band edge,
  u = 0) gives **+1.1353** — nearly equal χ, a factor of 2.25 apart. Predicted parameter-free from the band numbers to
  5% at four momenta (−0.3018/−0.290, +0.5285/+0.510, +0.5039/+0.530, +1.1353/+1.175), including the sign change near
  χ ≈ 0.747. Also verified: **u = √(1−χ) to five digits as k → 0**, so χ = 1 − v² is exact in the long-wave limit.
- **Verify the operator against the code, not against the methods file — they differ.** `round362/fall/methods.md`
  writes the fifth-step gradient as (2−V−V*)/25, symbol k²(1−(ka)²/12). `lat.py:129-133` implements weights
  **(16, −1)/300**, the fourth-order central second difference, symbol **k²(1−(ka)⁴/90) to seven digits**. The leading
  dispersion defect is therefore **O(h⁴), not O(h²)** — which is exactly round422's measured residual with h⁶
  subleading, so that result needs no scoping. Round430: three sound derivations across two reviews all answered a
  question about an operator the project does not simulate, because the premise came from the methods file. Diagnostic
  that catches it: the charge-1 group velocity tracks k/ω (0.0870, 0.1721, 0.2535 at k = 0.0314, 0.0628, 0.0942), **not**
  the as-written sin(5k)/(5ω) (0.0867, 0.1693, 0.2444) — a 3.5% gap by the third point.
- **The seven-term hopping weights are ⅛ the Lagrange interpolant of V^(1/5)**, exact through degree 6. Signed
  displacements (+1, −4, +6, −9, +11, −14, +16) — using absolute values gives spurious nonzero odd moments. Exactly:
  μ₀ = 1/8 (a third independent confirmation of κ = 1/8), μ₁…μ₆ = 0, μ₇ = −66528 = (product of signed displacements)/8.
  Centre weight 73920/78125 = (24/25)(99/100)(224/225).
- **β = 23.1 k⁶h⁸ is the stencil's eighth moment, exactly.** −2μ₈/8! = 931392/40320 = **231/10**, matching the
  established coupling (round418 measured M_h/k⁸ → 23.06). Only the gradient carries 1/h² in the code, so the hopping's
  first k-dependence enters at **relative h⁸**, leaving the gradient's h⁶ term uncontaminated.
- **Say "h⁶ opposing the h⁴", never "same sign".** In the fit form |a h⁴ − b h^p| the coefficients a and b share a sign,
  but in the residual itself the terms oppose — which is why round422's local exponents sit *below* 4 and rise, and
  |R|/h⁴ *grows* toward fine h (0.70106 → 0.70891). An h⁴-free residual is **forbidden** for any localized oscillating
  object (the correction's v² coefficient is ≥ 0 where a Lorentz mass shift needs < 0), so the h⁴ is predicted.
- **The normalisation convention, which has already cost one wrong conclusion.** The project works at a **uniform
  background Xᵢ = 1, so ρ² = N = 25**, and the quoted masses **m² *are* the eigenvalues μ of Mr** — therefore the
  *dimensionless* couplings are **cᵢ = μᵢ/N, not μᵢ**. Three independent checks fix this: (a) the project's one-loop
  coefficient is Tr(M²)/32π²**N²** — the explicit N² requires cᵢ = μᵢ/N; (b) m² = μ is consistent only if ρ² = N;
  (c) the Landau pole at **eight orders of magnitude** above the Planck scale needs m²/m_σ² = 38, which convention
  cᵢ = μᵢ cannot give (it yields 1.5). **Before any one-loop or coupling-strength claim, state which convention you are
  in.** Reading the eigenvalues as the couplings inflates m_σ/m from 0.162 to 0.81 and flips "modest window" to
  "no window".
- **The linear operator, exactly.** `Mr(r) = [diag(4 − 2cos(2πr x/5)) − U − Uᵀ]/8`, x = 0…4, U the 5-cycle — a
  Harper-type matrix per charge sector; sectors r = 0,1,2 with cos/sin doubling for r = 1,2 give the 25 modes. Its
  spectrum contains **(5−√5)/16 = 0.1727457514** and **(15−√5−√(70+2√5))/32 = 0.1291940014** exactly (use these to
  validate any reimplementation). **Σμ² = 215/32 = 6.71875 exactly**; ⟨μ²⟩ = Tr M²/N = **0.26875**.
- **The dilaton is light but not loop-light: m_σ/m_lightest = 0.16231**, a Yukawa range of **6.16×** the matter Compton
  wavelength, which is **4.16× a bare loop factor** in m² (the multiplicity-weighted ⟨μ²⟩/μ_min ≈ 2.08 and 8π² vs 16π²
  supply the enhancement). G_eff m² ≈ 5.5×10⁻⁴, so the attraction *is* weak. **The hierarchy m_σ ≪ m and perturbative
  control are one condition** (Nλ/8π² ≪ 1): the window cannot be widened without strengthening the coupling.
- **Unpinned lifetimes measure the box, not the object.** The flat direction lets the background drain under a
  localized object (ρ̈ ≈ −ε_m/ρ, ε_m = E/L³), and since every mass ∝ ρ the object swells and dissolves on
  **τ ∝ L^1.5** — measured exponent **1.42**, absolute values within 6% (L = 256/384/512 → loss at 1200/2100/3200).
  It is **exactly resolution-independent** (1200 at dx = 1.0, 2.0 *and* 4.0) and **`--pin 1` abolishes it entirely**
  (F ≈ 0.84 through t = 4000 at both L = 256 and 512, agreeing to 0.3%). **The pinned runs are the physical ones**,
  because one loop fixes ρ anyway. Radiative decay, exp(−c/ε), is therefore **untested** by any unpinned run.
- **No localized object exists around X = 0 at all** — not static, not oscillating. The Hessian vanishes there so all
  625 components are massless, and the virial identity dW/dt = −E with Hardy's inequality forces **R(t) ≥ t/3 − const**
  for any finite-energy configuration. Objects require a nonzero background. Derrick alone is weaker: it forbids only
  *static* solutions, and **degree-4 homogeneity is Derrick-degenerate in 4 space dimensions, not 3** (the static energy
  scales as E → λE, forcing E = 0) — do not claim the identity goes degenerate here.
- **The objects are not Q-balls and have no conserved charge.** Z₅ is discrete, so there is **no Noether current**;
  "charge conserved because the operators are diagonal in the counter Fourier basis" is true of the **linearised theory
  only**. Z₅ permits quartic vertices such as X̂₁³X̂₂, so charged-quanta number is not conserved — a lump of N quanta can
  shed all but at most 4. Coleman's condition also fails for a pure quartic (inf 2U/φ² = 0 = m², an empty window). What
  binds them is the massless radial mode: tail σ = −E/(4πρr), giving **G_eff = 1/(4πρ²) independently of the Nordström
  route**, and a Schrödinger–Newton (Choquard) reduction whose ground state is orbitally stable — *not* the focusing
  cubic NLS of textbook 3D oscillons.
- **The full index-space operator and its spectrum (round436).** On Heis(Z₅), right multiplication by the two
  generators gives the plain x-step and the y-step that twists z by x, so
  **M₀ = [(2I − T_x − T_x†) + (2I − T_y − T_y†)]/8**, 125×125. It has **exactly one zero eigenvalue**, row sums zero,
  14 distinct values, and reproduces both closed forms; **tr M₀² = Σμ² = 625/16 exactly** (the 25-cell value is 215/32).
  Hence **m_σ/m_lightest = 0.1750** and a Yukawa range of **5.71** Compton wavelengths, with
  G_eff m_l² = μ_l/(4πN) = 8.22e−5. Use the identity **(m_σ/m_l)² = Σμ²/(8π²N μ_l)**, and note that **G_eff m_l² falls
  as 1/N**: a bound that scales the mode count while holding the coupling fixed is wrong (it inflates 0.175 to 0.202).
- **RESOLVED (round436 addendum): M₀ is the THREE-axis twisted cell Laplacian on 5⁴ = 625 indices** — spatial residues
  **x, y, w** plus the counter z, per round404. Only the **north step (y) twists the counter** (z → z+x); x and w are
  plain. With all three axes the spectrum reproduces the project's record exactly: **one zero mode, (5−√5)/16 at
  multiplicity 16, (15−√5−√(70+2√5))/32 at multiplicity 10, 624 massive modes.** A two-axis build gives 14 instead of 16
  — the missing 2 come from the kernel paired with the w-axis eigenvalue 0.17275. **Correct figures for the real
  operator: tr M₀² = 13125/32 = 410.15625 exactly, m_σ/m_lightest = 0.2536, Yukawa range 3.94 Compton wavelengths,
  G_eff m_l² = 1.6449e−5.** The earlier 6.16 and 5.71 are superseded; every refinement narrowed the window.
- **The pin is not the loop.** Freezing k = 0 leaves every k ≠ 0 mode of σ **massless**, so the 1/r binding survives in
  pinned runs; the one-loop potential gives σ mass **at all k**, cutting the binding force at the same stroke as the
  drainage. Pinned runs are a **third system** — classical with the zero mode removed — and are evidence about the
  drainage, not about the physical object's fate. **No local mechanism removes k = 0 alone.**
- **One vertex does not witness Z₅.** X̂₁³X̂₂ needs 3q₁ + q₂ = 0, which **a U(1) with charges (1, −3) satisfies exactly**.
  Pinning Z₅ needs a second vertex (e.g. X̂₀X̂₁²X̂₃, which with q₋ₖ = −qₖ forces 5q₁ = 0). Claim the *family* of allowed
  vertices, never a single one — and whether this V contains the second is **unchecked**.
- **Drainage is an artefact only for an isolated object.** At finite mean density the drain time is
  **ρ/√ε̄ = 1/√(4πG_eff ε̄)** — the free-fall time — **independent of L**. The box size merely sets the mean density one
  chose by putting a single object in it.

- **R438 — the spectrum of M₀ is solved in closed form.** 8·Mr(0) = λ(λ²−5λ+5)² exactly; 8·Mr(1) and 8·Mr(2) are
    Galois conjugates (coefficients differ only in sgn √5). Each Harper quintic has **exactly one root in Q(√5)** and
    four nested-radical roots in two conjugate pairs. Full list, in M₀ units: Mr(0) → 0, (5±√5)/16 twice each;
    Mr(1) → (5+√5)/16, (15−√5∓√(70+2√5))/32, [5±√((5+√5)/2)]/8; Mr(2) → the √5→−√5 conjugates. All ten verified to
    ≤1.8e−15. **The project's two known values are structurally unrelated**: (5−√5)/16 is the Q(√5) root of Mr(2),
    while (15−√5−√(70+2√5))/32 is the *lowest nested* root of Mr(1). Discharges round435's "if they verify".

- **R438 addendum — claim 6 corrected by review (claims 1–5 verified exactly).** Each eigenvalue is **quadratic over
    K = Q(√5)**, not quartic; the splitting field is degree 4 over K per quintic, 8 over K for the whole spectrum, 16
    over Q. Galois group per quintic over K is **C₂×C₂**; "over Q" is undefined (coefficients irrational) — the Q-object
    is the degree-10 product P₁P₂. **Solvability is NOT special-to-5-free: it holds only for p = 5 and 7**, since it
    needs every Fourier sector ≤ 2 dimensional (sectors scale as p/4). The real mechanism is **reflection x→−x
    (5 = 3 even + 2 odd ⇒ cubic × quadratic ⇒ degree ≤ 4 ⇒ automatically solvable)**, refined by **Aubry/Fourier
    self-duality** (F_k commutes with 8Mr(k), F_k² = reflection; sectors (2,1,1,1) and (1,2,1,1)). Cleaner form:
    **√((5±√5)/2) = 2sin(2π/5), 2sin(4π/5)**, so four roots are **(5 ± 2sin(2πk/5))/8** (real subfield of Q(ζ₂₀)).
    Mr(3) = Mr(2) and Mr(4) = Mr(1) **as matrices**. The K-rational root is not new: **(5±√5)/16 have multiplicity 4
    each in the 25-dim spectrum** (2 from k=0, 1 from each of the conjugate pair).

- **R437 — the 1/r tail, and four method failures worth remembering.** **The headline survives everything:
    isolated solved object gives measured/predicted = 0.9992 at corr 0.999993, NO fitted parameter** (unpinned 0.9966);
    deterministic `ball` start, so no seed scatter applies. Everything else in the round needed correcting:
    (a) §4 fitted 2 parameters to 3 points and called the agreement a test; (b) §5 refuted it with one run that was the
    lowest of three seeds; (c) §6 applied a scatter measured at 3e-5 (sd 0.047) to claims at 1e-6 (sd 0.004), wrongly
    withdrawing a real effect; (d) §7's "7σ resolution effect" came from a comparison that does not hold the physical
    IC fixed. **KEY CODE FACT (§8): the gas IC is white noise at fixed per-cell amplitude, so changing dx changes the
    physical state, not just the mesh — no gas resolution test is well-defined in form.py.** E_tot matching across dx
    is a consequence of that convention, NOT a control. **Gas scatter is strongly density-dependent**
    (sd ≈ 0.004 at 1e-6, 0.047 at 3e-5): ≥5 seeds before quoting any gas number. **Established:** monotonic degradation
    0.98→0.92→0.78→0.61 over 1e-6→1e-4 (~8σ); **reproducible 1.7% deficit at L=512, ρ₀=1e-6 (10σ, n=5)**; formation
    runs sit at 1e-4, so they do NOT inherit the isolated-object precision. **SETTLED (§9): the low-density deficit is a finite-box
    artefact.** L=768 (n=11) gives deficit 0.0035±0.0036 (1.0σ from 1, i.e. consistent with exact) vs L=512 (n=5)
    0.0167±0.0017 (10σ); **t=3.32, p≈0.001**. Exponent undetermined (range 1.6–5.0), none quoted. **Resolved picture: the 1/r law survives at
    every density** — 0.08% for an isolated object, consistent with 1 for a dilute gas in a big enough box, degrading
    only where the *linearised* expansion stops converging (high density).

- **R439 — TWO POTENTIALS. The single most important distinction in this project; label every result by rule.**
  `round406/lift` defines **V_new = [V(X)+V(TX)]/2**, T flipping the sign of k = ±1 counter-Fourier amplitudes, and
  states it is **an imposed continuous symmetry**. `form.py --rule` **defaults to `rev`**. Consequences:
  **(1)** Under `rev` the U(1) is **exact by construction** (T-invariance ⇒ even label sum; ≡0 mod 5 with |sum| ≤ 8 ⇒
  exactly 0), so **any charge-conservation measurement under `rev` is an identity, not evidence** — my r439 leak test
  was vacuous for exactly this reason. **(2)** Round436's no-U(1) result is about the **original** V only.
  **(3) PROOF (stronger than that search): for an internal generator A the X_i³X_j coefficient of δV is
  ½A_ij(M_ii − M_ij); the 625 operator has uniform diagonal 6/8 and off-diagonals ≤ 0, so min(M_ii − M_ij) = 0.75 > 0
  ⇒ A_ij = 0 ∀ i≠j ⇒ A = 0. The original theory has NO continuous internal symmetry at all.**
  **(4)** Under `orig` the 15-field sector is **not closed**: round406 measured k = ±1 growing to **0.24–0.28** of the
  object's amplitude within 800 time units (vs <3e−14 under `rev`). The sum-±5 terms (2,2,0,1) and (2,2,2,−1) are
  **linear in X̂_{±1}**, hence a **source, not a spectral perturbation** — so there is no stationary background to
  linearise about and "linear stability holds either way" is FALSE. **(5)** Radiation channels open across the branch
  (2ω > m₁ = 0.3594 for all ω > 0.18); Segur–Kruskal suppression only at the weak end — k_rad/κ = 5.4 at ω = 0.3946,
  **1.3 at ω = 0.27 (the confirmed stable point), 0.8 at ω = 0.2277 (the merged object)**. A radiating object **drifts
  down the branch into the J ∈ [52,95] window and dies abruptly.** **(6)** Truncation consistency = closure under
  X∘M₀(X∘X); sufficient condition is being the **fixed set of a symmetry subgroup** (Palais). `rev`: fixed set of T +
  y,w-translations ⇒ consistent. `orig`: T not a symmetry, Z₅ has no proper subgroup ⇒ fails at quadratic order.
  **(7) THE STRUCTURAL POINT: the monomials that break the U(1), break sector closure, and make the counter arithmetic
  "mod 5" rather than integer are THE SAME MONOMIALS. Stable matter and finite arithmetic are in direct conflict.**

- **R439 — corrections to how the program is characterised.** "No free parameters" is **tree-level only**: m_σ/m =
  0.2536·√(għ) and G_eff m₁² = 1.64e−5·għ assume unit quantum coupling; the **weight of the sum-±5 terms is itself a
  continuous parameter** (orig = 1, rev = 0); sign-flip symmetry admits any Aut-invariant Σλ_ij X_i²X_j², which RG
  generates. **"Classical" and "short-ranged" cannot both be asserted** — long-range classically, short-range only
  after one loop. **"Universal force strength" is just the dilaton low-energy theorem plus the virial theorem**, true
  in any theory with a classically flat scale direction. **dJ/dω < 0 is necessary, NOT sufficient** in a multi-field
  system (round406's y = 1 negative direction passed the radial charge-constrained test). **"Objects land on the
  branch" was measured under `rev`,** where J conservation forces it. **1/γ² and the absence of light bending are the
  same fact** (coupling to the trace) and were double-counted. **The exact spectrum is representation theory of the
  input group** — 25 characters plus four 5-dim irreps — exact, but it restates the choice of group and generators.
  **Aut of the FULL 625 operator should contain Heis(Z₅)×Z₅ (order 625), not 20** (left multiplication commutes with
  the right-multiplication steps); the 20 was the 25-cell operator only. Fair summary: **a Gildener–Weinberg
  multi-scalar model whose coupling matrix is the Cayley-graph Laplacian of Heis(Z₅)×Z₅, with dilaton exchange as a
  fifth force** — and, under `rev`, a legitimate Friedberg–Lee–Sirlin-type Q-ball model with a massless mediator.

- **R440 — two deflations.** **(1) |Aut(M₀)| ≥ 625 for the FULL 5⁴ operator**, not 20: all 625 left multiplications
  L_(a,b,c,d):(x,y,w,z)→(x+a,y+b,w+d,z+c+a·y) verified as automorphisms (625/625), since the hops are RIGHT
  multiplications and left ones commute by associativity. **Selection rules are Heisenberg fusion rules; round433's
  Aut = 20 and its "charge group is Z₂×Z₂" apply to the 25-cell operator ONLY and must not be quoted for the full
  theory.** Control worth remembering: the right y-step is NOT an automorphism — in a non-abelian group right
  multiplications don't commute with each other, so being a hop is what stops it being a symmetry.
  **(2) The "only at d = 3" property is just φ⁴ marginality**: [λ] = (d+1) − 4(d−1)/2 = **3 − d**, zero exactly at
  d = 3, so only there is X → aX(ax) a symmetry and only there does the ambient amplitude scale out of a lump's
  internal structure. True of EVERY quartic scalar theory. **The project's one apparent hint that three dimensions are
  selected is withdrawn.**
  **(3) "No free parameters" = ONE POINT IN A 313-DIMENSIONAL SPACE.** The 625 left multiplications act *regularly*
  (stabiliser order 1), so orbits on ordered pairs ↔ group elements; symmetrising and noting |G| = 5⁴ is odd gives
  (625−1)/2 + 1 = **313 independent Aut-invariant couplings Σλ_ij X_i²X_j²** (confirmed by direct orbit count over
  195625 pairs). The model fixes one, λ = M₀/8; **nothing protects that point and RG generates the rest**, so the mass
  ratios are predictions *conditional on* an unforced choice. Correct framing: "one calculable point in a 313-parameter
  family".

- **R439 CORRECTED — under `orig` the objects are METASTABLE, not transient.** N2 **oscillates** (j38: 38.4→28.9→36.0→
  28.7→36.9→28.3, period ~3500, ±25%) with **N1 anti-correlated — charge sloshes between counter-sectors**, it does not
  simply leak. The earlier "halves by t=5070" was an oscillation trough misread as decay. Watch **N1+N2**: after the
  initial relaxation its late-time relative decay is **−3.54e−6/t (j38)** and **−1.67e−6/t (j44)** ⇒ **e-folding
  ~2.8e5 and ~6.0e5, i.e. 23–50× the simulated span**. Both objects survive to t≈12000 with nl=1 (j44's F touched
  0.0000 and recovered). Energy conserved to 0.15% throughout, so none of it is numerics. **This is the long-lived
  oscillon picture (Segur–Kruskal), a better outcome than dissolution.** STILL TRUE: the U(1) is broken under `orig`
  (±25% vs 1e−14 under `rev`) and the k=±1 sector fills from zero. **NOT concludable: the ω-dependence** — late-time
  rates run opposite to the suppression ordering, but the pair shed different amounts and j44 briefly vanished, so they
  are not comparable. A real test needs profiles solved in `orig`.

## Dec 16, 07:29

[R1004](../round1004/body/report.md) recentering changes P odd projected residual by only +.309 ppm. [R1019](../round1019/center/report.md) gives a conditional continuum test distinguishing directional structure from a scalar and time warp. [R1024](../round1024/observed/report.md) finite records leave 31–61% of norm under a joint fit, but angular prediction misses early M/P residuals. Audit192 (`../round494/moving/audit192.txt`) 28 active, cloudml reserved. [R1021](../round1021/phase/protocol.md) rotated counter and [R1025](../round1025/time/protocol.md) independent site B time step queued. R1022 online estimator and R1023 self response under investigation.

## Dec 16, 07:39

[R1000](../round1000/time/report.md) independent half time step at A changes projected odd residual by +.0034 ppm. [R1022](../round1022/online/report.md) reconstructs incident scalar but late timing remains sensitive. [R1023](../round1023/self/report.md) rigid self field misses B magnitude. [R1026](../round1026/discrepancy/report.md) matched solver resolves the early R1024 discrepancy. [R1027](../round1027/rate/report.md) integrated causal rate estimator with extended isolated tables. [R1028](../round1028/asymmetric/report.md) unseen-pulse dense RMS 2261 → 209 microtime. Omission of target profile in training worsens all six exposures. Audit193 (`../round494/moving/audit193.txt`) 28 active including R1021 and R1025. Keep cloudml reserved.

## Dec 16, 07:57

[R985 P](../round985/finewalk/pilotP.md) fine B rest drift down 75%, projected odd residual +7.58 ppm vs +9.78 coarse. Independent dt test R1025 ongoing. [R1006](../round1006/screenreturn/partial.md) P screened return misses closure both signs. [R1041](../round1041/return/protocol.md) motion-compensated screened return queued using R1040 weights. [R1032](../round1032/radial/protocol.md) transverse refinement started. [R1037](../round1037/restore/protocol.md) restored scalar moving P queued. Audit196 (`../round494/moving/audit196.txt`). Keep cloudml reserved.

[R1029](../round1029/transfer/report.md) restricted feature transfer, [R1030](../round1030/moving/report.md) R1027 detector works better on moving uniform than arithmetic clocks. [R1031](../round1031/tangent/report.md) and [R1035](../round1035/band/report.md) computed variations alone reduce broad-pulse RMS to about 100 microtime but fail R1008. [R1033](../round1033/adversary/report.md) constrained drive increases W−P odd gap after correction. [R1034](../round1034/new/report.md) two new profiles and [R1036](../round1036/extent/report.md) extent control fail single-coefficient halving targets. [R1038](../round1038/carrier/report.md) one coefficient fails moving arithmetic, improves uniform.

## Dec 16, 08:15

[R985](../round985/finewalk/report.md) complete, axial and volume speed spreads 2.56% and 1.41%, fine B directional overlap W/M/P .326/17.048/6.980 ppm. [R1021](../round1021/phase/report.md) counter rotation changes P overlap and projection residuals −7.196/−2.296 ppm. [R998](../round998/arithreturn/report.md) all returns miss joint motion criteria. [R1006](../round1006/screenreturn/report.md) screened even age change matches free-field increment to under 1%. [R1040](../round1040/closure/report.md) motion forecast and [R1048](../round1048/site/protocol.md) opposite-site test. [R1046](../round1046/mixed/protocol.md) coarse M at B active. [R1049](../round1049/cadence/protocol.md) M fivefold denser output queued. Audit198 (`../round494/moving/audit198.txt`) 28 active, cloudml reserved.

[R1039](../round1039/adiabatic/report.md) isolated response predicts preparation-dependent coefficients. [R1042](../round1042/slow/report.md) fixed peak and [R1044](../round1044/area/report.md) equal integrated shift show slowing improves corrected active RMS relative to area for all four profiles over widths 360–1440. [R1050](../round1050/interpolation/report.md) P lookup sensitivity. [R1043](../round1043/cone/report.md) long-wave scalar sensitivity falls quadratically under refinement even for growing periods, conditional on acoustic order of limits.

## Dec 16, 08:24

[R1047](../round1047/longer/report.md) slow equal-area pulse and [R1054](../round1054/common/report.md) six-pair RMS 249.11 → 37.11 microtime with fixed .046, separate refits 35.72. [R1051](../round1051/step/report.md) smaller dt gives 36.99 pairwise, with appreciable shifts of individual clocks. [R1053](../round1053/balanced/protocol.md) opposite lobes and [R1057](../round1057/radial/protocol.md) radial check active.

[R1045](../round1045/phase/report.md) geometric phase accounts for most of M's odd overlap signal. [R1018 P](../round1018/transfer/pilotP.md) preparation shift −1123.32 vs −1127.72 predicted, closure still fails. Audit199 (`../round494/moving/audit199.txt`) 28 active, keep cloudml reserved. [R1055](../round1055/rotation/protocol.md) fine rotation and [R1056](../round1056/screen/protocol.md) screened M queued.

## Dec 16, 08:36

[R1059](../round1059/charge/report.md) fixed cycle action gives energy derivative within .084 ppm of scalar charge in four harmonic profiles. R1058 (`../round1058/action/bound.txt`) all-path scalar gain ceiling violated by raw R947 clocks. [R1062](../round1062/bound/baseline.md) confirms projection also exceeds it while .046 correction puts all six trials below. Wider ramps running. [R1052](../round1052/adiabatic/report.md) forecast, [R1053](../round1053/balanced/report.md) balanced drive three of four halve, [R1057](../round1057/radial/report.md) radial refinement 36.989 → 36.985. [R1061](../round1061/long/protocol.md) width 5760 active.

[R1037](../round1037/restore/report.md) restoration leaves P +9.319 ppm. [R1046](../round1046/mixed/report.md) M detector gap −28.201 coarse B vs +14.965 fine, both below .2 after offline counter-rotation removal. Projected residual changes −6.849 ppm. [R1060](../round1060/slowmove/protocol.md) slower M/P kicks. Audit201 (`../round494/moving/audit201.txt`) 28 active. Keep cloudml reserved. Local disk under 400 MiB, prefer remote volume reductions and compact local results.

## Dec 16, 08:42

[R1058 report](../round1058/action/report.md) two-way pulse ceiling and differential transfer. [R1065](../round1065/consistency/report.md) stationary .046 rule falls inside [.04085,.05098] joint interval across three profiles, two strengths and three motion apertures. Unit prediction off by at most .127% in R970 temporal transfer. [R1066](../round1066/sharp/protocol.md) short-edge stress test queued against R1062 wider ramps. [R1064](../round1064/slow/protocol.md) 11520 duration all four started. [R1025](../round1025/time/report.md) half dt shifts P odd projected residual −.0445 ppm, [R1032](../round1032/radial/report.md) half transverse spacing shifts −.0245 ppm. [Compact transfer](../round1063/compact/report.md) stores exact center trajectories, raw volumes retained remotely. Audit202 (`../round494/moving/audit202.txt`) 28 active, keep cloudml reserved.

[R1061](../round1061/long/report.md) width 5760 six-pair RMS 84.039 raw, 23.209 corrected vs 37.106 previous corrected. All four improve with duration. Same-duration fixed correction slightly worsens M and barely changes P. R1064 pending.

## Dec 16, 09:12

[R1064](../round1064/slow/report.md) 11520 pairwise RMS 13.675 vs forecast 13.688. P individual waveform misses 13.33 microtime despite matching RMS. [R1060](../round1060/slowmove/report.md) slower arithmetic kicks fail timing while motion passes. [R1041](../round1041/return/report.md) compensated P motion passes both signs and apertures, age changes remain large. [R1067](../round1067/inequality/report.md) midpoint contradiction rules out any constant correction for M within the proposed point law, pending dt refinement. [R1069](../round1069/causal/report.md) .046 passes finite irregular ticks, adversarial wide gaps fail.

[R1073](../round1073/direct/report.md), [R1074](../round1074/direct/report.md), [R1075](../round1075/mixed/report.md) direct-center runs active. [R1077](../round1077/midpoint/report.md) time-refined M midpoint active. Audit205 (`../round494/moving/audit205.txt`) all 32 GPUs active including cloudml.

## Dec 16, 09:32

[R1073](../round1073/direct/report.md) direct center replay reduces full-trip RMS to .10–.11% residual after subtracting predicted center jitter. [R1067](../round1067/inequality/report.md) still excludes the uncorrected point-clock law, with M midpoint excess +53.99 after coefficient cancellation. R1066 (`../round1066/sharp/transfer.log`) sharp-edge W misses joint path prediction by 2.44%, while width-200 misses .35%, matching blind finite-response forecast. R1048 (`../round1048/site/latest.log`) site-A P motion has correct sign and magnitude. [R1069](../round1069/causal/report.md) .046 passes finite one/two-frame causal sampling but adversarial gaps fail.

[R1074](../round1074/direct/report.md), [R1075](../round1075/mixed/report.md), R1076 (`../round1076/reunion/report.md`), [R1077](../round1077/midpoint/report.md), [R1078](../round1078/width/protocol.md) remain active or pending. Audit207 (`../round494/moving/audit207.txt`) active GPU processes are still running.

## Dec 16, 09:37

[R1073](../round1073/direct/report.md) direct field sampling reduces W/M/P R947 full-trip corrected RMS to .172/.283/.200% after center-jitter removal, but M coefficient-independent midpoint witness rises to +64.63 microtime under the same direct sample. [R1048](../round1048/site/report.md) site-A P motion reverses sign and matches forecast. [R1066](../round1066/sharp/pilotW.md) width-60 W misses path transfer by +2.29% vs width-200 −.50%, matching blind forecast. [R1079](../round1079/scan/protocol.md) frequency-width scan active across cloudml2/3/4/5. [R1077](../round1077/midpoint/report.md) M dt=.01 midpoint active. Audit208 saw 29 active GPU processes while hosts were transitioning, all four cloudml GPUs are in research pool.
09:38 audit209 verified 32 processes including the width 140 extension. R1073 past-only corrected RMS spans .172–.283%, while .072–.113% refers to predicting the change in projection from wobble.

## Dec 16 research synthesis

[Original goals, claim boundaries and publication plan](../RESEARCH-SYNTHESIS.md). R1049 and R1056 pass cadence and screening forecasts. R1074/75 leave directional errors after past-only tracking. [R1082](../round1082/stretch/protocol.md) doubled-duration test launched including half-step M. Audit214 recorded 32 processes. All five hosts available.

## Dec 16 10:05 allocation change

Reserve all 12 GPUs of cloudml4 and cloudml5 for the user until released. Audit217 verified zero use. R1055, R1078 and R1079 interrupted subsets on these hosts are unscored. R1082 continues on the remaining pool. R1083 proves recovery of up to five exact erasures per band and tests sparse template identification.
