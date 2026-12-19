# R411 protocol: exactly periodic clocks set in motion by ordinary interactions

Written before the main run matrix. One pilot run (b=1.0, gauge-potential kick, target p=4.94, h=0.5 and 0.25) was looked at while debugging the diagnostics; its result (see report) is not used to choose any criterion below.

## Question
In the revised counter rule (R406/lift) the exactly rotating localized solutions X = Y + sqrt2 u cos(4 pi z/5 - w t) are exactly periodic clocks and are stable for b=1, 1.2. When such a clock is set in motion by an ordinary interaction (no Lorentz transformation applied to the state), does its tick rate follow sqrt(1-v^2), and do clocks b=1.0 and b=1.2 agree?

## Model and closed sector
Smooth limit, L = -<dX.dX>/2 - V_new(X), 3D isotropic gradients, X = Y_i + psi_i e^{i theta} + c.c. with theta = 4 pi z/5, i = x residue 0..4, Y real and psi complex: 15 real fields. Normalisation: means over the five x residues (as in round406/lift/solve.py).

    V = s B s/8 + (Y psi)^+ C (Y psi) + (psi^2)^+ D (psi^2)/4,  s = Y^2 + 2|psi|^2,  B,C,D = M_0, M_2, M_4.
    d^2 Y/dt^2 = lap Y - dV/dY,   d^2 psi/dt^2 = lap psi - dV/d psibar.
Closure was checked numerically (test/closure.py): the 25-component revised force of round406/lift/evolve.cpp, evaluated on X built from random (Y, psi), has vanishing +-1 harmonics (1e-16), its Y projection equals my dV/dY and its harmonic-2 projection equals dV/d psibar (ratio 1 to 1e-16); the energy equals 5 times my V (sum over 5 counters vs mean).
Conserved: charge N = int sum_i i(psibar psidot - c.c.)/5 (rest: N = w int u^2), energy, momentum. Rest solutions are the R411 family files (family/sol*.npz, produced by the earlier agent with the R406 boundary value solver, R=300, tol 1e-9; E, N and w for b=1 and 1.2 reproduce R406/lift/report.md: E=15.70235, 18.07553).

## Solver
Axisymmetric (rho,z), cell-centred rho grid with reflection at the axis, 4th-order stencils, Strang splitting (phase rotation, kick, drift, kick, phase rotation), Verlet or Yoshida-4 composition, CUDA double precision (ax.cu). The domain is causally isolated: boundary at 400 from the initial clock, fields on the outermost two cells frozen at their initial static tail Y = 1 - E/(4 pi r); run times T <= 400 so the boundary cannot have been influenced. No periodic box, so no drift of the mean Y.

## Ways to set the clock in motion (none is a Lorentz transformation of the state)
A. Gauge potential on the conserved charge: L contains |(d_t + i Phi) psi|^2 with Phi(z,t) = Phi_0 g(t) ell tanh((z-z0)/ell), g = sin^2(pi t/tau) for 0<t<tau. In the Hamiltonian this is an exact local phase rotation, split exactly. Force on the clock = -N dPhi/dz. Phi_0 is chosen so the nominal impulse is the target momentum; the realised v is measured.
B. Scalar mass-square potential on the psi density: added term S(z,t)|psi|^2 with S = S_0 g(t) (1 - tanh((z-z0)/ell))/2, nominal force -int dS/dz |psi|^2.
C. Absorption of a charged wave packet (free psi wave packet of the lowest vacuum eigenvector, k=0.3, N_p ~ 6) sent at the clock. Tested; see report (it is an attempt, result may be negative: the clock may be transparent).

## Measurements (all after the kick is off, window t in [250,400])
- velocity v: slope of the charge centroid (this is the clock). Cross-checks: slope of the energy centroid, P/E in windows. The total P, E contain forward-moving massless radiation emitted during the kick; the corrected clock values use E_c = (E-P)/(1-v) (assumes the excess is collinear radiation at c; stated as an assumption).
- tick rate: phase of A(t) = sum_i int K_i(|x - x_c|) psi_i d^3x, K = rest profile u_i, centred at the charge centroid; slope of unwrapped phase vs lab time. This is the phase of psi at the centroid.
- charge N, energy E, momentum P (whole domain and windows r<60, r<100 around the centroid), core charge in the r<60 window, residual breathing (rms of detrended |A| and core charge relative to their means).
- Reference tick: w_rest from the profile and, to separate discretisation error, the same-grid rest run (no kick) and the same-grid exactly boosted initial condition (reference only).
- If the final core charge differs from the initial one (clock lost or gained charge) the prediction uses w_rest(N_core) from the family table.

## Predictions fixed in advance
1. The continuum field equations are exactly Lorentz invariant (derivative terms are the d'Alembertian, potential is local and has no spatial structure). Therefore a clock left in a clean stationary moving state with the same N must have tick = w_rest/gamma, E = gamma E_rest, P = gamma E_rest v. The measured quantity (tick/w_rest) * gamma - 1 should be 0 up to (i) discretisation, which should converge to 0 as h->0, dt->0, (ii) breathing from imperfect adiabaticity, which should shrink with longer kick duration tau and smoother profile ell, (iii) fits of v and phase.
2. Quantitative expectation: |dev| < 3e-4 for all v in 0.1..0.5 for both b, no trend with v, and difference between b=1.0 and 1.2 < 1e-4. Resolution h=1, 0.5, 0.25 should change dev by <1e-4 (rest-frame tests already show frequency errors 1e-5 (Verlet) and 1e-7 (Yoshida) independent of h from 1 down to 0.25).
3. Falsifiers: a systematic dev growing like v^2 or v^4, a dev that differs between the two clocks, or a dev that does not converge with h, dt or tau.
4. The exact Lorentz invariance means this test does not probe the underlying lattice rule; it probes the smooth-limit field theory with the real (not Lorentz-prepared) dynamics of how a clock is accelerated. Statements about the original lattice rule are not made.

## Controls and convergence
Rest runs (stationary, phase advancing at w) for h in {1, .5, .25} x dt in {.2,.1,.05} x Verlet/Yoshida for both clocks (done first); exact boost reference; tau in {50,100,200}; ell in {100,200,400}; h in {1,.5,.25}; dt in {.1,.05}.

## Scope limits
Closed 15-field sector only: it cannot show y-dependent instabilities (b>=1.6, and not tested at b=1, 1.2 within this sector). Axisymmetric only (kick along z); a 3D Cartesian check of the same equations is run as a separate code test. Continuum equations only.

---

# Addendum, 2026-12-15 00:20 (second agent, after reviewing the completed rest matrix and pilot kick matrix)

Written BEFORE the runs it describes. Nothing below was chosen after seeing a number it is used to judge, except
where explicitly flagged as post hoc.

## What the first matrices already settled (inputs to this addendum, not predictions of it)
- The rest matrix (results/rest, 36 runs) is complete. Yoshida-4 reproduces the boundary-value frequency with
  |w_meas/w_prof - 1| = 1.2e-6, 8.1e-8, 7.7e-9 at h = 1, 0.5, 0.25 (b=1.0, dt=0.05); 6.1e-6, 3.8e-7, 2.1e-8 (b=1.2).
  Those ratios are 15.4/10.5 and 16.0/18.2 per halving, i.e. h^4.
- The pilot kick matrix (results/kick, h=0.5, box 400, T=400) gives dev = tick*gamma/w_rest - 1 of order 1e-4..1e-3,
  and that number is the SAME to 3 digits at h = 1, 0.5, 0.25 and at dt = 0.1, 0.05. It is therefore not a
  discretisation error. It moves by a factor of a few with the kick duration tau and the kick width ell, and it comes
  with phase-fit residuals of 1e-3..1e-2 rad and core-charge loss of 1e-4..1e-3. It is residual excitation left in
  the clock by a non-adiabatic kick.

## Consequence: the measurement is split in two
The quantity the round413/round416 context asks for -- how fast the LATTICE's own deviation from exact time dilation
vanishes with spacing -- cannot be read off a kicked clock, because the kick's own residual excitation dominates it
by three orders of magnitude at h=0.5 and does not shrink with h. It must be read off the exactly boosted state,
where no kick is applied and the only error sources are (a) 4th-order Lagrange interpolation of the rest profile onto
the boosted grid and (b) the 4th-order spatial stencils. Both are O(h^4).

### Run E4: boosted-reference spacing ladder (new; the main new production set)
    ./ax prof=prof<b>.bin boost=<v> h=<h> yosh=1 dt=<dt> rhomax=800 zlo=-800 zhi=800 T=400 tout=2
for b in {1.0, 1.2} x v in {0.3, 0.5} x h in {1, 0.5, 0.25, 0.125}, dt=0.05, plus h=0.125 at dt=0.03125 as a
time-step control, plus one h=0.5 run in the old rhomax=400 box to quantify how much the pilot boost run was
contaminated by its boundary.
Box justification: the frozen outer two cells differ from the boosted tail at t=0, so that mismatch propagates
inward at speed 1. With |z_clock| <= 200 at T=400 the boundary at 800 cannot reach the clock before t=600 > T.
The pilot boost run (rhomax=400) does NOT satisfy this: its boundary mismatch reaches the clock at t~280, inside
the [250,400] measurement window. Its dev=6.7e-5 is therefore an upper bound, not a measurement.
Step-size safety: Yoshida-4's middle substep has |w0|=1.702, so the effective Courant ratio is 1.702*dt/h. The rest
matrix was stable at 0.68 (h=0.25, dt=0.1) and unstable at 1.36 (h=0.25, dt=0.2). h=0.125 with dt=0.05 sits at 0.68,
which is why dt=0.03125 (ratio 0.43) is run as well.

Predictions fixed now, before these runs:
P1. dev for the boosted state falls with h. The leading expectation is dev ~ C h^4 with the same exponent 4 that
    round416/floor measures for the evolution operator's own relativistic identities and that the R411 rest matrix
    measures for w. Fitted exponent should come out 4.0 +- 0.5 over h = 1 -> 0.125.
    A clearly different exponent (2, or 8) is a reportable result; 2 would mean the stencils are not doing what the
    code claims, 8 would mean dev is quadratic in an O(h^4) excitation amplitude rather than linear in it.
P2. dev -> 0 as h -> 0: the extrapolated h=0 intercept must be below 1e-7 in magnitude for both clocks and both
    speeds. A nonzero intercept at the 1e-6 level or above would mean the continuum limit of this discretisation
    does not have exact time dilation, contradicting round413/structure.
P3. The two clocks agree: the h=0 intercepts for b=1.0 and b=1.2 differ by less than 1e-7, and the fitted C for
    b=1.2 is within a factor of ~5 of that for b=1.0 (the b=1.2 object is slightly larger and its rest-frame
    coefficient is 5x that of b=1.0, so the ladder coefficients are expected to be in that ratio).
P4. The dt=0.03125 and dt=0.05 runs at h=0.125 agree to better than the h=0.125 dev itself, confirming the ladder
    measures spacing and not time step.
P5. Falsifier for the whole lane: if the boosted ladder does NOT converge, or converges to a nonzero intercept,
    then exact time dilation fails for this discretisation and the pilot's 1e-4 deviations cannot be blamed on
    preparation.

### Run E5: adiabatic limit of the kicked clock (already queued by the first agent, scope recorded here)
jobs2_* and jobs3_g* raise tau from 100 to 300, 600 and 1000 at ell=400 in a box of 1700 with T up to 3000.
Prediction fixed now: dev of a kicked clock falls monotonically towards the boosted-reference value as tau grows,
and the residual tracks the measured radiated power and core-charge loss rather than h. If dev instead plateaus at
1e-4 independent of tau, the clock cannot be set in motion adiabatically by these two interactions and the lane's
answer for "ordinary interactions" is a bound, not an agreement.

## Gravitational charge and the virial identity (analysis of existing data; no new runs)
Round405's identity E_total = Q + dD_R/dt with Q = 4 pi R (1 - mean_i Y_i(R)) becomes Q = E for an exactly periodic
object, because for these solutions Y is exactly static and psi = u e^{-i w t}, so D_R is exactly constant.
This is a prediction with no free parameter. It is tested by comparing, for each family member, the tail coefficient Q
against the total energy E, where E is an independent volume integral of the energy density plus the exterior Q^2/(8 pi R).
Decision criterion fixed before looking: agreement at or below the boundary-value solver tolerance (1e-9 relative)
counts as the identity closing; any residual above 1e-7 relative counts as a failure and must be reported as one.
Circularity check performed first: the solver's outer boundary condition (solve406.py, bc) imposes only the Robin
form dY/dr = -(Y-1)/r, i.e. that the tail IS a 1/r, and never its coefficient. The coefficient is an output.

## Binding energy and radiated power, reported together (analysis of existing data)
Free threshold is N*m with m = sqrt(min eig C) the mass of a free psi quantum; m is computed from the same matrices
the solver and the evolution code use. Binding = 1 - E/(N m). Radiated power is minus the slope of the energy inside
the r<60 and r<100 windows in a late fit window, from the long rest production run (T=1600) and from each kicked run.
Solutions are labelled by the conserved rotation charge N as well as by the solver's amplitude parameter b.

## Analysis scripts added
gq.py (gravitational charge, binding, free quantum mass, tail flatness), rad.py (radiated power, core charge loss,
tick, size). Both read-only. Existing: ana.py, summ.py, summ2.py, slide.py, excite.py, conv.py.
