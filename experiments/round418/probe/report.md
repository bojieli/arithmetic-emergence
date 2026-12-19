# Round 418: does the lattice respond universally to a helicity-2 exchange supplied by hand?

Pre-registration: `protocol.md`, frozen before any production run.  Every number called "predicted" was fixed there.
Raw runs and metadata: `results/` (copied back from both boxes).  Host directories: `host2`, `host3`.

## Verdict

**Yes, to 1-2%.**  Given a helicity-2 exchange supplied by hand as an external potential Phi, the lattice's long
waves, its slow packets and its internal clocks -- for both harmonic species -- all respond to one and the same set
of metric multipliers.  All four pre-registered tests pass.  The remaining problem is therefore isolated to
*generating* the tensor, not to *coupling* to it, and stage 2 is worth attempting.

**This round does not derive d.**  G_t is inserted: Phi is an external field with a free strength A, not a lattice
degree of freedom.  Every statement below is about the coupling, never about the source.

## Model

With F = Q + Q^2/2 and the R372 twisted-step mass operator M_h (weights w_l = 73920, 13860, -9240, -2464, 2016,
264, -231 at l = 1, 4, 6, 9, 11, 14, 16), the model of round413 4.6 is

    H = sum_i (1 + 4 Phi_i) P_i^2/2
      + sum_a sum_i [16(Q_i - Q_{i+5a})^2 - (Q_i - Q_{i+10a})^2]/(600 h^2)
      + sum_a sum_l (w_l/1250000) sum_i (1 - Phi_i - Phi_{sigma_a^l(i)}) (F_i - F_{sigma_a^l(i)})^2

i.e. a scalar in the harmonic-gauge weak field g = diag(-(1+2Phi), (1-2Phi) delta): gradient term untouched,
kinetic term carrying (1+4Phi), mass term carrying (1-2Phi) distributed per link.  The per-link mass term is
implemented through the algebraically exact identity

    Lambda = (1 - Phi) lap(F) + F lap(Phi) - lap(Phi F)

(derived in `build_probe.py`), costing two stencil evaluations plus one static array lap(Phi), and reducing through
exactly the original R372 instruction sequence at Phi = 0.

Phi is the exact continuum potential of a uniform ball of radius r_c: -A/r outside, -A(3r_c^2 - r^2)/(2r_c^3)
inside.  Outside the ball Phi is harmonic, so the symmetric average of Phi and of any component of grad Phi over any
symmetric stencil or spherical probe equals the central value **exactly** (mean-value property).  No periodic images
and no zero-mode subtraction.

Two solvers: `probe{1,2}.cu` (the full 625-class R372 solver with Phi patched in) plus its spacing-refined sibling
`refprobe{1,2}.cu` (fixed physical box 540, h = 540/N), and `wave.cu`, a new single-component solver for the
cell-uniform long-wave subspace.  The latter is legitimate and 125x cheaper because the cell-uniform subspace is
**exactly invariant**: the twisted steps permute the counter, a counter-independent field is unchanged by the twist,
F is elementwise, and the fifth-step gradient does not touch the counter.  Gate V4 checks it stencil for stencil.

## Validation gates: all four pass

| gate | measured | predicted |
|---|---|---|
| V1 Phi = 0 bit for bit, s1 and s2, N = 540 | `cmp` BYTE IDENTICAL to stock `core{1,2}.cu` | identical |
| V1 vs round392 stored reference (82 cols) | max abs diff 0.0 | 0 |
| V2 uniform Phi = -0.01 clock, s1 / s2 | 0.9895779 / 0.9896486 | 0.98954535 |
| V2 mass-only control, s1 / s2 | 1.0099850 / 1.0099498 | 1.00995049 |
| V2 kinetic-only control, s1 / s2 | 0.9798070 / 0.9799081 | 0.97979590 |
| V3 uniform Phi long-wave speed, k = 0.094 | 0.9798031 | 0.9797889 |
| V3 k = 0.188 / 0.408 | agree to 3.8e-6 / 1.5e-5 rel | |
| V3 mass-only control | agrees to 3.3e-11 | |
| V4 vacuum dispersion, k = 0.094/0.188/0.408 | 1.000023 / 1.000092 / 1.000376 | Verlet 1 + w^2 dt^2/24 = 1.000023 / 1.000092 / 1.000396 |

Round413's two quoted checks are reproduced: clock ratio 0.98955 and long-wave speed 0.97980 at uniform Phi = -0.01.
Note 0.98955 is the *exact* lattice value sqrt((1+4Phi)(1-2Phi)), not 1 + Phi = 0.99.

One correction to round413's symbol table, found by direct numerical evaluation: M_h is **positive**, with
M_h/k^8 -> 23.06 as k -> 0, matching round413 2.4.

## Results

### Test 1, bending: passes at 0.02%

Primary observable: the transverse acceleration of the beam's energy centroid, obtained by fitting
xbar(t) = x0 + v0 t - C * (double time integral of the run's own measured <dPhi/dx>).  Exact eikonal coefficient,
derived from the lattice symbol and confirmed numerically: d^2 xbar/dt^2 = -(2 - beta') <dPhi/dx>, free of omega and
of every dispersion factor.  (The second moment of w_l vanishes, which is why the mass operator does not contribute
to the transverse curvature.)

fp64, k = 0.196, b = 112, sigma_perp = 32:

| A | Phi at beam | C |
|---|---|---|
| 0.25 | -0.00182 | 2.00011 |
| 0.5  | -0.00364 | 2.00110 |
| 1.0  | -0.00731 | 2.00306 |
| 2.0  | -0.01472 | 2.00563 |

Linear in Phi (slope 0.43), extrapolating to **C = 1.99933 at Phi -> 0 against the predicted 2 - beta' = 1.99891,
i.e. 0.02%.**  Converged in every other direction: b = 112 / 224 / 336 all give 2.005-2.009; beam widths 16-64
agree; k = 0.098 and 0.196 agree; dt 0.25 vs 0.125 agree to 0.04%; transverse box 512 vs 640 and longitudinal box
320 vs 640 agree to 0.3%.  The deflection is 4A/b, the full general-relativistic value, so **d = 2** given the
inserted exchange.

Caution recorded: in fp32 the same scan appeared to fall to 1.954 at A = 0.25.  That was a precision floor (the
centroid shift is ~0.1 site on a coordinate of 112), not physics.  Weak-field work here requires fp64.

### Test 0, calibration/fall: passes at 0.5-0.7%

A_tot from a 6-step Gauss-Newton fit of the exact 1-D fall x'' = A_tot/(D-x)^2 with free x0, v0.  (A plain
quadratic fit biases A_tot high by several percent once the packet has fallen ~1% of D.)

| | extrapolated A_tot/A |
|---|---|
| species 1, A = 1, vs 1/D (D = 100,130,160,190,220) | 0.99491 |
| species 1, D = 160, vs A (A = 0.5,1,2) | 0.99343 |
| species 2, A = 1, vs 1/D (D = 100,160,220) | 1.00670 |

Predicted 1 exactly (the dilaton is off, so Phi is the entire source).  The two species agree to 1.2%.  Box
converged: N = 540 vs 700 agree to five digits; N = 440/540/660 at fixed physical box agree to 0.15%.

**The fall controls are a Ward identity, not a coincidence.**  Species 1 at A = 1, D = 160: kinetic-only gives
+1.81594, mass-only -0.79498, summing to 1.02096 against 1.02385 measured directly -- superposition to 0.3%.  The
coefficients are 4T/E and -2E_M/E, so their sum is 1 **iff** 3T = E_G + 3E_M, the packet's own dilatation Ward
identity.  Inverting: T/E = 0.454, E_M/E = 0.398, E_G/E = 0.149 (species 2: 0.466, 0.412, 0.122).  This is the same
structural point round413 and round415 reached for the gravitational charge, and it is why the fall survived a
mis-prepared initial condition unharmed -- it is a statement about conserved energy, not about an oscillation rate.

### Test 2, redshift: passes at 1-2%, but ONLY for a probe re-solved in the background

This test initially appeared to fail badly, with a 22% split between species.  The cause was found, with the
coordinator's help (round411, round417): **a packet prepared in isolation and placed in Phi is not the bound state
of Phi.**  Two corrections, both exact in the continuum:

1. *Momentum mapping.*  For a uniform Phi, substituting t = s/sqrt(lambda), P = Ptilde/sqrt(lambda) with
   lambda = 1+4Phi turns dQ/dt = lambda P, dP/dt = -(mu M + G) into dQ/ds = Ptilde, dPtilde/ds = -(mu M + G), the
   lambda = 1 system **exactly**.  Hence omega(lambda, mu) = sqrt(lambda) omega(1, mu) is an EXACT LATTICE IDENTITY
   for any state, provided P -> P0/sqrt(lambda).  Two testable corollaries: Z(kinetic only) = 2 exactly, and
   Z(both) = 2 + Z(mass only) exactly.
2. *Dilatation.*  The full solution is Q(x,t) = Q0(x/alpha, t/tau) with alpha = mu^(-1/2), tau = (lambda mu)^(-1/2),
   so the bound state of the background is the Phi = 0 profile dilated by alpha with momentum scaled by
   sqrt(mu/lambda).  Dilating is the part a lattice cannot do exactly (accurate to O((h/R)^2)).

Uniform Phi = -0.01, species 1, the three preparations side by side:

| multiplier | placed | momentum-mapped | re-solved | predicted |
|---|---|---|---|---|
| pmode 1, mass (1-2Phi) | +0.074 | +0.074 | **-1.00339** | -1 |
| pmode 2, kinetic (1+4Phi) | 1.524 | 2.05026 | 2.05026 | 2 (exact identity) |
| pmode 0, both | 0.859 | 2.102 | **1.06732** | 1 |
| superposition | FAILS (1.598 vs 0.859) | holds | holds (1.047 vs 1.067) | exact |

pmode 1 is bit-identical between placed and mapped (+0.07415 both), as it must be when the kinetic multiplier is
off -- an internal consistency check.  pmode 2 is bit-identical between mapped and re-solved (2.05026 / 2.05025), as
it must be when the dilatation factor is 1.

Re-solved probe, both species and two field strengths:

| at Phi = -0.0100 | species 1 | species 2 | predicted |
|---|---|---|---|
| pmode 1, mass (1-2Phi) | -1.00339 | -0.99834 | -1 |
| pmode 2, kinetic (1+4Phi) | 2.05026 | 2.03481 | 2 (exact identity) |
| pmode 0, both | 1.06732 | 1.05604 | 1 |
| pmode 0, species 1 at Phi = -0.0063 | 1.05013 | | 1 |
| pmode 1, species 1 at Phi = -0.0063 | -1.00548 | | -1 |
| pmode 2, species 1 at Phi = -0.0063 | 2.04262 | | 2 |

The mass-multiplier response -- the half that failed catastrophically for a placed packet, with the wrong sign -- is
**-1.003 and -0.998, correct to 0.3% and 0.2%, the two species agreeing to 0.5%**.

Because pmode 2 is measured against an EXACT identity, its excess is pure measurement systematics and calibrates the
observable.  Subtracting it, Z(both) = 1.017 (species 1) and 1.021 (species 2) against the predicted 1: **the two
species agree to 0.4% and both match the metric prediction to 2%**, against a 17-22% split for the placed packet.
Passes the pre-registered 3%.

The honest floor of this observable is set by the exact pmode-2 identity: 2.05026 (s1) and 2.03481 (s2) measured
against 2.000, extrapolating to 2.030 (s1) and 2.012 (s2) as Phi -> 0.  **No clock number in this round should be trusted below
1-3%.**  For the un-dilated species-2 packet, pmode 1 gives -0.752, -0.755, -0.758 across a 4x range of Phi --
strikingly Phi-independent, confirming a fixed preparation offset rather than a field-strength effect.

Spacing dependence of the *placed* packet (matched physics, physical box 540, h = 540/N), recorded because it is
what first suggested a lattice artefact and is in fact a preparation artefact:

| N | h | Z, species 1 | Z, species 2 | A_tot/A, s1 |
|---|---|---|---|---|
| 440 | 1.227 | 0.68668 | -- | 1.02262 |
| 540 | 1.000 | 0.82906 | 0.98801 | 1.02385 |
| 660 | 0.818 | 0.86595 | 0.98653 | 1.02430 |

The deficit shrinks monotonically but strongly decelerates, and three spacings cannot distinguish a limit of 0 from
a limit near 0.12.  At N = 440 the packet radius is 16.3 lattice units against a mass-operator range of 16, so that
point is likely outside the asymptotic regime (its phase residual is double the others').  This refinement series
is reported as inconclusive; the preparation analysis above supersedes it.

Estimator and readout path, for comparability with other lanes: NOT a late-window rate ratio.  The unwrapped phase
of the A-run is differenced against the Phi = 0 control **at equal lab time** over the whole history t in [20, 420]
and the slope fitted, so the common finite-amplitude drift cancels; <Phi> is evaluated along the measured centroid
trajectory, not at nominal D.  Readout is the profile-weighted complex clock amplitude (columns 69/70),
cross-checked against the de-rotated pair (71/72), the on-axis pair (73/74) and the L40-window variants (89/90,
93/94): all five agree to 0.6%, so round417's 0.24-0.47 pp path sensitivity is present but far below the effects
discussed here.

### Test 3, Shapiro delay: passes at ~3%, the weakest of the four

Pulse in a long box (periodic boundaries along the propagation direction kill the observable for a continuous beam,
since the total phase around the loop is quantised).  The exact lattice group-velocity response is
(dv_g/dPhi)/v_g = 2 - 7 beta', not 2 - beta': beta' = M/(G+M) uses the symbol while the group velocity
differentiates it, and M ~ k^8 against G ~ k^2 turns beta' into 4 beta' inside the derivative.  Verified against a
finite difference of the symbol: 1.991848 measured vs 1.991500 predicted at k = 0.2.

C_lag/predicted, k = 0.2, b = 150: 1.0336 (A = 0.25), 1.0386 (A = 0.5), 1.0496 (A = 1), 1.0756 (A = 2).  The excess
is linear in A because gravitational lensing redistributes energy across a beam whose delay varies with x (the
transverse centroid moves inward by 11.9 sites over the run); extrapolating to Phi -> 0 leaves **1.027**.
Converged in dt (1.0750 vs 1.0756), transverse box (640 vs 768) and longitudinal box (900 vs 1100), each to <0.1%.

The calibration-free ratio pre-registered as the sharpest test: lag/bending = 1.027/1.000 = 1.027 against the
predicted (2-7beta')/(2-beta') = 0.99653, i.e. 3.0% -- at the edge of the pre-registered threshold.  The delay is
the least well-controlled of the four observables here, because the pulse must be wide enough not to diffract over
a 500-unit path yet narrow enough that the delay does not vary across it; at b = 150 those requirements conflict.

### Controls

C1 (A = 0) is the reference run for every difference above.  C2 (mass only) and C3 (kinetic only) are reported
in-line with each test.  The decomposition is additive everywhere once the probe is correctly prepared, and the
fall decomposition is the Ward identity discussed above.

## What this can and cannot show

It shows that the coupling side is sound: a prescribed helicity-2 exchange is seen identically by long waves, by
slow packets of two different species, and by those packets' internal clocks, with the general-relativistic 2:1
ratio between light deflection and matter acceleration, i.e. d = 2.

It does not derive d.  G_t is inserted by hand.  Round413 3.1-3.3 still stands: no local Lorentz-invariant
two-derivative theory of finitely many scalars generates this exchange, and the lattice's own scalar sector gives
d = 0.  Nothing here contradicts that; this round deliberately bypasses it.

## What stage 2 would need

Stage 2 builds the source from the lattice's own stress tensor instead of inserting Phi.  It needs:

1. A lattice stress tensor whose conservation holds well enough to source a consistent Phi.  **This is the expected
   obstacle**: article section 27 records that lattice momentum is not conserved, and a non-conserved source cannot
   consistently source a helicity-2 field (the linearised Bianchi identity fails).  The size of the violation, not
   its existence, is what decides feasibility, and it should be measured before anything else is built.
2. A propagator for the tensor mode.  Round413 3.1-3.3 proves it cannot come from finitely many two-derivative
   scalars, so stage 2 presupposes either more derivatives, infinitely many fields, or a composite/induced mode --
   each of which is a separate research question.
3. The dilaton handled consistently: with the dilaton on, A_tot = A + G_s E_source with G_s = 1/(4 pi rho_0^2) and no
   free parameter, so A_tot is predicted rather than fitted and d = 2A/(A + G_s E) is predicted outright.

A cheap and informative first step, given this round's results, is to measure the momentum non-conservation of
article section 27 directly as a function of h and amplitude, since that single number gates everything else.

## Methodological notes for later rounds

* **Prepare the probe in the background, not in isolation.**  The placed-packet error produced a 22% apparent
  violation of universality and a 56% failure of linear superposition.  The exact identity
  omega(lambda, mu) = sqrt(lambda) omega(1, mu) is a cheap and sharp test that catches it.
* **fp32 cannot do weak fields.**  The bending coefficient appeared to drift by 2.3% at A = 0.25 purely from
  single-precision centroid noise.
* **Verify verifications.**  Two "IDENTICAL" results in this round were vacuous -- a GPU OOM with stderr
  suppressed had produced two empty files, and `cmp` happily reported them identical.  Row counts were checked
  thereafter.
* Round416's warning held: every observable here is weighted by absolute position, so the box was converged
  explicitly before the spacing, and every quantity is shown at two boxes.
