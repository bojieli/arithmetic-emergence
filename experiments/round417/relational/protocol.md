# R417 relational: is the external time parameter of the canonical model observable?

Written 2026-12-14 before any analysis or integration in this directory was run. CPU only, no GPU.

## Question
The canonical model (R372; smooth limit R404) is an autonomous Hamiltonian system evolved in an external parameter t.
Can an observer made of the model's own fields recover the dynamics from correlations between subsystems, using one
subsystem as a clock, without access to t? Which part of t is a redundancy (gauge / convention) and which part is
physical input?

## Part 1, mathematics (no data)
State and prove, for H = P'P/2 + U(Q) with U = (F'MF + Q'GQ)/2:
1. what the set of relations {(theta_A, s_B)} along an orbit determines (the unparametrized orbit) and when;
2. what fixes the parametrization (kinetic form / law-simplicity), up to which group (affine);
3. whether a "bad" clock is detectable from inside (friction term criterion; mutual affinity of clocks);
4. what Lorentz invariance of the smooth limit adds (foliation redundancy; moving clock identity) and exactly where the
   lattice and the integrator break it (leading symbol errors of G_h, M_h, velocity Verlet).
Failure cases to state: equilibria, periodic orbits (circle-valued clocks), turning points, non-injective readouts,
simultaneity for separated subsystems.

## Part 2a, existing trajectories (lattice, R395/R397 data harvested in round408/clocks/legacy)
Files: n{540,700}_s{1,2}_a{10,12}_dt{250,125}_v{0_0,22_3,31_3}.dat, 122 columns, one sample per time unit, T=420.
Readouts (0-based columns, from core392 source): centre-point complex carrier amplitude (93,94) -> phase theta_c;
Gaussian-aperture amplitude (89,90) -> theta_g; demodulated Gaussian (91,92) -> theta_d; centre mean field av (95);
centre action density (96); aperture modulus (99); energy inside R (87); in rest runs the box-centre second harmonic
(48,49) -> theta_2.
Tests, all with t eliminated:
 E1 clock-clock closure in one trajectory: residual of the best affine map between pairs of clock phases, compared with
    the residual of each phase against t. Prediction: if the clock were stationary every residual would be at readout
    noise; R406/audit says no stationary clock exists, so a nonzero residual against t is expected. The relational
    question is whether pairs of readouts of the same object are affine in each other more tightly than in t.
 E2 relational law of a slow variable B (centre mean field, aperture modulus, core energy) as a function of the
    unwrapped clock phase theta_c: S_B(theta). Closure across trajectories:
      (num)  dt=.25 vs dt=.125, and N540 vs N700 at the same physical setup: numerical floor of S_B(theta);
      (move) moving run vs rest run of the same species: for an exactly boosted packet in the continuum the functions
             S_B(theta) coincide for Lorentz-scalar B (centre mean field). The phase-gradient launch of R395 is not a
             boost, so a residual above the numerical floor measures preparation, not time dilation.
    Metric: rms[S_mov(theta)-S_rest(theta)]/std[S_rest] on the common phase range, late half and full.
    Comparison pairings that do use t: equal t, and t/gamma.
 E3 species: the two species are different objects in different runs; no common-orbit relation exists in these files.
    Stated as a limitation, not tested here.
Decision rule: "closes" if the residual is within 3x the numerical floor (num); otherwise the excess is attributed by
elimination to (i) non-stationarity if it is present in the rest run alone, (ii) preparation if it appears only in
rest-vs-moving.

## Part 2b, one universe with several clocks (new small CPU integrator, continuum 25-component sector)
Existing files never contain two different clocks in one trajectory, so the claims "second clock", "other species" and
"moving clock" need a new trajectory. Model: the invariant 25-component sector of the R404 continuum equations in 3D
(the sector of R406/matter; fields independent of y mod 5 and w mod 5),
    X_tt = Lap X - X M0(X^2)/2,   M0 = 25-node graph Laplacian/8 of R406/matter.cpp.
Fourth-order centred Laplacian on a uniform grid, velocity Verlet, fixed boundary values, no sponge. This is NOT the
microscopic lattice (no fifth-step G_h, no seven-link M_h); the microscopic stencil errors are treated analytically.
Initial data: R382/R392 profiles (round408/clocks/src/profile{1,2}.bin), amplitude 1.0 with the standard scalar tail.
 A: species 1 at rest;  B: species 2 at rest;  C: species 1 moving at v=0.31;  D: species 2 moving at v=0.31.
Moving packets are prepared as exact Lorentz boosts of the rest solution: the rest history X(r,t') is produced by a
radial integrator (python port of matter.cpp, run forward and backward in time) and sampled at
(r' = sqrt(x^2+y^2+gamma^2 w^2), t' = -gamma v w), with P = gamma (d_t' - v d_w') X. No phase-gradient kick.
Readout: centre-line dumps of Q and P; centre of each packet from the envelope of its carrier amplitude; clock phase =
phase of the complex carrier amplitude interpolated to the centre.
Predictions fixed now:
 P1 theta_B(theta_A) is affine; slope equals the ratio of the isolated rest rates (radial runs) up to the mutual scalar
    potential shift of order |S(d)| ~ 1.8/d (about 2% at d~100; sign and size to be reported, not fitted).
 P2 d theta_C / d theta_A = sqrt(1-v^2) and d theta_D / d theta_B = sqrt(1-v^2), v measured from the centre track in
    the same run. Target: |error| < 0.05 percentage points (the R408 criterion) and decreasing under h and dt
    refinement. R408/R397 kick-launched lattice clocks show 0.15-0.28 pp.
 P3 history form: theta_C(t) = theta_A-like rest history at t/gamma (rest history from the radial run of the same
    packet), residual in radians reported.
 P4 the same sqrt(1-v^2) for both species within 0.05 pp.
Controls: (c1) radial integrator vs R406 results.txt energy fractions is not attempted (different duration); instead
the 3D rest clock A is compared with the radial rest history (same equations, different discretization);
(c2) h in {3, 2, 1.5} at fixed dt, dt in {0.25, 0.125} at h=2; (c3) a deliberately Lorentz-violating run with a
second-order Laplacian at coarse h, to show the size and sign of a stencil-induced violation against the analytic
dispersion estimate.
Failure reporting: if packets are disrupted (centre amplitude falls below half), say so and report the window used.

## What is put in by hand
Continuous-time law form, the kinetic term, the lattice/continuum coordinates used as rulers (space is supplied), the
profiles, the boost construction (uses the Lorentz invariance being tested: the test is whether the discrete system
propagates a boosted solution as one), and the lattice-frame simultaneity used to pair readings of separated clocks.
