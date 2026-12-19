# Round 410: do localized charged objects form from disordered initial fields?

Written before any production run (2026-12-14).

## Question
Under one fixed local rule and disordered (random-phase) initial data, do localized long-lived objects form
spontaneously, and how is that compatible with increasing entropy?

## Model (what is put in by hand)
- Continuous time, three space dimensions, the R404 smooth limit: box X = grad V(X), V = <X^2 M0 X^2>/8.
- Sector: fields independent of the y and w cell remainders. 25 real components, index (x mod 5, counter z mod 5):
  g_c = [4 b_c - b(x+1,z) - b(x-1,z) - b(x,z+x) - b(x,z-x)]/8 with b = X^2, force f_c = X_c g_c / 2.
  This sector is exactly closed (cell translations in y and w are symmetries). Closure is verified numerically against
  the 125-component model (x,y,z; w independent). It contains the cell mean (5 x-components: one massless collective
  amplitude s = <X>, four massive neutral modes) and both counter pairs (+-1, +-2).
- Revised rule (R406/lift): f_new = [f(X) + T f(TX)]/2, T flips the sign of counter harmonics +-1. This has an exact
  continuous counter-rotation symmetry; conserved charge N = integral <(G X) P>, weight 1 for pair 2 and 1/2 for pair 1.
  The symmetry and hence the conserved charge are IMPOSED, not emergent.
- Original rule: f(X) only. Control "noattr": revised rule with the local cell mean s(x) frozen (cell mean of the
  acceleration removed at every point), which removes the massless attractive field and keeps every other interaction.
- Background variants. "free": the unmodified rule. "pin": the single spatial k=0 mode of the uniform-cell momentum is
  held at zero (Jeans swindle). pin is NOT a local rule; it is an idealization used to compare with static Jeans theory.

## Numerical method
CuPy RawKernel, double precision, periodic cube N^3, 4th-order centred Laplacian, kick-drift-kick leapfrog.
Baseline dx=2, dt=0.4; convergence checks dx=1 and dt=0.2, and box N=128/256/384(512).
Validation before production: (a) 125-component run from y-uniform data equals the 25-component run; (b) charge and energy
conservation; (c) the R406 b=1.0 and b=1.2 rotating solutions placed in a box stay put (pin), with energy/charge drift
and peak position/frequency reported; in "free" mode the mean of s must fall as -E t^2/(2 L^3) (M_grav = E, R405).

## Predictions fixed in advance
P0 (found while planning, before any run). Because s is massless and sourced by positive energy density, a periodic box
   with matter has NO static homogeneous state: the mean amplitude obeys Y0'' = -rho0/1 (cold matter, rho0 = m*nbar,
   m = 0.415627), i.e. Y0(t) = 1 - rho0 t^2/2, reaching zero at t = sqrt(2/rho0). This is the Nordstrom-gravity analogue
   of cosmological contraction and occurs on the same time scale as clumping. Hence free and pin variants are both run.
P1 (Jeans). Particle mass is m*s, so with phi = s-1: Laplace(phi) = rho, acceleration = -grad(phi) (4 pi G = 1).
   Cold uniform rotating condensate, pin: gamma(k)^2 = rho0 k^2/(k^2+gamma^2) - k^4/(4 m^2) + c k^2, where the first term
   includes retardation of the massless field, the second is wave pressure, and c (contact interaction, sign unknown
   in advance, |c| expected << rho0/k_J^2) is NOT fitted: the comparison is made with c=0 and the misfit is reported.
   Maximum rate ~ sqrt(rho0); cutoff k_Jq = (4 m^2 rho0)^(1/4).
   Free background, cold: delta obeys ((1 - tau^2/2) delta_tau)_tau = delta, tau = t sqrt(rho0) (for k >> sqrt(rho0)).
P2. Revised rule: charge condenses into lumps; lump charge fraction grows and stays; charge is conserved to integrator
   accuracy; lumps rotate with omega_c/(m s_bg) < 1 on the R406 branch (b=1: J=38.40, omega/m=0.9494; b=1.2: J=44.48,
   0.9271; b=1.5: J=51.58, 0.8861); energy of the massless field (kinetic) and its mode entropy increase while the
   spatial entropy of coarse-grained charge decreases.
P3. Original rule: no exact charge; lumps form transiently (same attraction) but lose pair-2 charge (N2 not conserved,
   leakage into pair 1 and neutral radiation) and decay.
P4. noattr control: no growth of clumping, lump charge fraction stays at the random-fluctuation level.
P5 (hierarchy, 25-sector). Lumps merge. In the 125-component model lumps exceeding J ~ 52-54 (b>=1.6) are unstable to
   the y-dependent mode (rate 0.015-0.04) and should shed or break.
Any of these may fail; failures are reported as such.

## Initial data
X = 1 + dY + sqrt2 Re[psi e^{i 4 pi z/5}] e2_x + noise, P = sqrt2 Re[psi_t e^{i 4 pi z/5}] e2_x, where e2 is the lowest
eigenvector of M(2) (pair-2 gap m). psi = sum_k a_k e^{ikx}, psi_t = sum_k (-i w_k) a_k e^{ikx}, w_k = sqrt(m^2+k^2),
a_k complex Gaussian with <|a_k|^2> ~ exp(-k^2/(2 k0^2))/w_k, k0 = m*sigma_v. Normalized to charge density nbar.
Energy density ~ m nbar (1 + 1.5 sigma_v^2). dY is the static neutral response (k^2 + B) dY = -source, k != 0, so that
no artificial burst of radiation is made (for noattr the massless component is left at 1).
White noise of relative size 1e-4 in all components seeds the other sectors. "cold" data: uniform psi plus 1e-3 noise.
Grid: rho0 = m nbar in {2.5e-5, 1e-4, 4e-4}, sigma_v in {0.05, 0.15, 0.3}, seeds >= 3 at the central point.

## Observables (definitions fixed here)
- n(x) = <(G X) P> charge density (n2 pair 2, n1 pair 1); rho2 = <(G2 X)^2>; e(x) energy density.
- Lump detector: n_s = Gaussian(sigma=8) * n. A lump is a point that is the maximum of n_s within the periodic cube of
  half-side 24, with n_s > 8 nbar and charge inside radius 25, J25 >= 10. Recorded: position, n_s, J15, J25, J40, E25,
  omega_c = (G*n2)/(G*rho2), local s. Tracks: nearest-neighbour association between analysis times (max move 24).
  Long-lived = tracked for >= 1000 time units (about 60 rotations). The noattr control gives the false-positive rate.
- Lump charge fraction F = sum J25 / N_total.
- Clumping factor C2 = <n^2>/<n>^2 (raw) and of n_s.
- Spatial entropy of charge: cubes of side 32, p_i = |N_i|/sum|N_i|, S_c = -sum p ln p - ln(#cubes) (<= 0).
- Mode-occupation (wave) entropy: project on the 25 linear normal modes about the instantaneous uniform background Y0
  (frequencies sqrt(k^2 + mu Y0^2)), n_k = (|a'_k|^2 + w^2 |a_k|^2)/(2w) dx^3/N^3; for the massless mode the kinetic
  form n_k = |a'_k|^2/w (static fields bound to lumps excluded). S = sum_k ln n_k per group: massless neutral,
  massive neutral, pair-2 lowest branch, pair-2 higher, pair 1. Reported with group energies and binned spectra.
- Density power in low-k shells versus time for growth rates.
- Conservation: total energy, N, N2, N1.

## Decision criteria
Formation "established" for a rule if, in >= 3 seeds, long-lived lumps exist at the end with F at least 5x the noattr
control and S_c lower than control by more than seed scatter, at two resolutions. "Transient" if lumps appear and F decays
by more than half by the end. Entropy compatibility: S_massless (and total mode entropy) rises while S_c falls.

---

# Amendment, 2026-12-15 (second agent on this lane)

Written before the runs it describes. The pre-registered part above is unchanged; nothing in it was
edited after data were seen. This amendment records (a) two external facts that arrived after the lane
was briefed, (b) analyses added after seeing the first results, clearly flagged as post hoc, and
(c) the runs launched to settle them.

## A. External corrections received (not formed from this lane's data)

A1 (round413/structure/report.md 2.3, 2.4). The long-range attractive mode is exactly massless at
every lattice spacing, because the rule has an exact line of equilibria: no screening length, so no
screening term belongs in the growth-rate prediction. The coupling is fixed with no free parameter,
G = 1/(4 pi rho_0^2), i.e. 24 pi G = 6 at rho_0 = 1, equivalently 4 pi G = 1 in the units of P1.
The prediction gamma_pred(k, rho_0) already in P1 therefore stands as an ABSOLUTE prediction, with
c = 0 and no screening: it is used unfitted, exactly as written above.

A2 (round419/math/verify.md). Internal kinetic energy of a BOUND body gravitates in full; only
centre-of-mass or genuinely unbound motion shows a 1/gamma deficit, and unbound null radiation does
not gravitate. The gravitational source is therefore the full energy density, with no thermal
discount. P1 wrote the source as the cold value rho_0 = m*nbar. Decision taken before re-analysis:
report the growth comparison BOTH against rho_0 (as pre-registered) and against the measured full
energy density rho_E = E(t=0)/L^3, and report rho_E/rho_0 for every run, so the reader can see what
the correction does. No prediction is re-fitted either way.

A3 (new, parameter-free, from the same identity). Any periodically repeating object of energy E
carries a tail in the squared amplitude
        delta<X^2>(r) = -E/(2 pi r),
equivalently, since <X^2> = rho^2 = (1+phi)^2 ~ 1 + 2 phi with Laplace(phi) = e and 4 pi G = 1,
the whole far field obeys  (delta<X^2>)_k = -2 e_k / k^2  with the MEASURED energy density e as source.
Prediction fixed here, before measurement: around every object that forms, the coefficient of 1/r in
delta<X^2> equals -E_enc/(2 pi) with no free parameter, and the field-level slope of measured against
predicted delta<X^2> is 1. Tested first on the round406 b=1.0 ball, whose E is known independently;
the test only counts as evidence about formed objects if it passes there. This is a cleaner test of
boundedness than the energy budget, because the radius-25/40 energy aggregates of the lump detector
truncate the gradient-energy total derivative and are NOT reliable binding measures (see B2).

## B. Analyses added after seeing data (post hoc, labelled as such)

B1. Extension of the round406 rotating branch. P2 compared formed lumps with three tabulated points
(J = 38.40, 44.48, 51.58). The lumps that actually form carry 10-50 times that charge, so those three
points cannot decide the question. branchx.py continues the SAME boundary-value problem as
round406/lift/solve.py, reparameterised directly by the rotation frequency omega (solve.py prescribed
omega from a perturbative formula and needed a profile file that no longer exists), seeded from
round406's stored sol1.2.npz, and marches omega down to cover N = 44.5 .. 1431. It must reproduce
R406's tabulated (N, omega/m) where they overlap; that is the check. The comparison of measured
omega_c/(m*Y0) against this curve is absolute, with no fitted parameter, but the CURVE RANGE was
chosen after seeing the charges that formed, so the comparison is post hoc in scope, not in content.

B2. The lump detector's E25 is not a binding measure. On the validated b=1.0 ball, E/(m*N) = 0.98736
(1.26 percent below threshold, agreeing with round406) while E25/(m*J25) = 0.50; the difference is the
total-derivative term that form.py adds back to the energy density, which integrates to zero over the
box but not over a sphere of radius 25. Binding is therefore reported only from whole-object energies
(validation runs) and from the 1/r tail of A3, never from E25.

B3. omega_c estimator calibration at high charge. omega_c = (G*n2)/(G*rho2) was validated at N = 38.4
and 44.5 (bias +0.2 and +0.3 percent). The measured omega_c saturates near 0.36-0.38 m for J > 300,
which may be estimator bias in the strongly nonlinear core rather than physics. Decision taken before
the runs: place branch solutions at omega/m = 0.8, 0.7, 0.6, 0.5, 0.4 (charges N ~ 60 to 750) in the
same box with the same detector and report the measured-minus-true bias as a function of charge. If
the bias explains the saturation, no claim is made about heavy lumps being on or off the branch.

## C. Runs launched by this agent

C1. Re-run of the five stage-s1 baseline jobs (g1_rev_s1, g1_rev_fz_s2, g1_orig_pin_s3, g1_rev_pin_s1,
g1_rev_fz_pin_s2) that never executed: the previous agent's launch for slots 0 and 3 failed with an
argv error before starting. Same job lines, unchanged.
C2. tail.py runs for A3: the b=1.0 ball (validation) and N=256, T=4000, rho0=1e-4, sigma_v=0.15,
seed 1, revised rule, pinned, with and without the noattr freeze. The noattr run is the control: with
the massless mode removed there must be no 1/r tail at all.
C3. N=384 smoke test, to confirm the queued box-convergence jobs fit in memory before they run.
C4. The 456-job queue jobs_q8_*.txt that the previous agent generated but never started (its chain
waiters died with the ssh session). Re-chained with detached per-GPU drivers.
