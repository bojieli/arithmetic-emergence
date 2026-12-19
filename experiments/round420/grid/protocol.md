# Round 420: does matter form by itself on a full grid, and does the d = 3 selection survive?

Written before any production run of this round. (The validation runs named in section 3 were started while
this file was being written; their target numbers were taken from round412's report, which was published
before this round began, so they are pre-registered in the only sense that matters.)

## Question

Round412 settled, with radial symmetry, that d = 3 is the only integer number of Laplacian axes of the
round406 revised rule with all three of a finite-energy static exterior, bound objects at arbitrarily small
charge, and circular orbits stable at first order. Two things radial symmetry cannot decide:

1. **Formation.** Starting from a disordered field at a fixed total charge density, do localized objects
   appear by themselves, and are they the stationary solutions round412 solved?
2. **Non-radial stability and interaction.** Do round412's lumps survive perturbations that are not radial,
   at the rates its linear spectrum predicts, and what happens when two of them meet?

## Setup

Same per-link rule, same reduced sector, only the number d of Laplacian axes changed. Fields per spatial
site: Y[5] (written phi = Y - 1 in the code) and psi[5] complex, 15 real fields.

    a = (Y^2+|psi|^2)/2, B = M(0), C = M(2), D = M(4), M(k) = (diag(4-2cos(2 pi k x/5)) - U - U')/8
    V = <a B a>/2 + <conj(Y psi) C (Y psi)>/2 + <conj(psi^2) D psi^2>/16
    Y_tt   = Lap_d Y   - [Y Ba + Re(conj(psi) C(Y psi))]
    psi_tt = Lap_d psi - [psi Ba + Y C(Y psi) + conj(psi) D(psi^2)/4]
    charge density = (pi pr_t - pr pi_t)/5,  free threshold m = sqrt(min eig C) = 0.4156269378

This is the same system as round412/dimension/radial.py; the only change is that Lap_d is the d-dimensional
Cartesian 2d+1 point Laplacian instead of the radial one. The reduced sector is a *closed* truncation of the
125-component field only because of the revised rule: X.(M0 X^2) generates z-momenta 1 and 4, and the
projector (1+T)/2 of V_new = [V(X)+V(TX)]/2 removes exactly those. The y-residue directions (the round406
transverse instability) are outside this sector and need the 125-component code (section 5).

Solver `grid.cu`, written for this round, CUDA, double precision unless stated:
- `mode=relax`: FIRE minimisation of E[Y,u] = int <|grad Y|^2+|grad u|^2>/2 + int V + J^2/(2 int<u^2>) at
  fixed charge J, real u (the rotating-frame energy), converged on max|grad E| per field value.
- `mode=evolve`: velocity Verlet on all 15 fields, dt = h/4.
- `bc=oct`: mirror at the low face of every axis, Dirichlet at the high face. Exact for a centred radial
  object and 2^d cheaper. `bc=per`: periodic (used for formation). `bc=box`: Dirichlet everywhere.
- `tail=1`: the Dirichlet ghost value of phi is set to the measured monopole tail -A/r^(d-2),
  A = int<source>/((d-2) S_{d-1}), instead of 0. This removes the O(1/L) finite-box error of the exactly
  massless Y field. `tail=0` is plain Dirichlet and is what the box-convergence scan uses.

## 3. Validation before any production result (must pass)

V1 (reference). Round412's own radial.py, imported unmodified, must give its published d = 3 control:
E = 15.702215 at h = 0.5 and 15.702315 at h = 0.25 for J = 38.39578, and the lab 1.6 / 1.7 lumps at
w = 0.3617771 / 0.3548355.
V2 (grid energy). `mode=relax`, d = 3, J = 38.39578, bc=oct, over h in {1, 0.75, 0.5, 0.375, 0.25} and
L in {60, 90, 120} with tail=0, and the same with tail=1. Richardson in h^2 and an explicit box fit in 1/L
must land on 15.7023 +- 0.002 (0.013%), with w -> 0.39459 and rms -> 19.19.
V3 (minimiser). The same solve started from a Gaussian of the wrong width must reach the same energy.
V4 (dynamics). A relaxed lump placed in `mode=evolve` must hold E and J to 1e-6 relative and keep a constant
core frequency for T >= 2000.
V5 (transverse spectrum, 125-component code). Growth rate of the y-nonuniform norm at w = 0.3617771 and
0.3548355 must reproduce round412's 0.01557 and 0.03088 to within 10%, and must be zero (|rate| < 2e-3) at
w = 0.37 and w = 0.27, which are outside the window.

No production number is reported unless V1-V4 pass; the non-radial section is not reported unless V5 passes.

## 4. Formation (question 1)

Periodic box, side L_box, spacing h, in d = 2, 3, 4. Initial data: psi_x(r) = vec_x * Psi(r) with Psi a
complex Gaussian random field smoothed to a correlation length xi, normalised so that the mean charge
density is rho_J = m <|Psi|^2>; psi_t = -i m psi; Y = 1, Y_t = 0. Several seeds per setting.

Diagnostics: E, J (both conserved), the clumping factor C = <rho^2>/<rho>^2, max|psi|^2, min Y, the volume
fraction above |psi|^2 = 0.01, and a block-averaged charge density dumped to disk so that peaks can be found
and their charge, energy and radial profile compared with the `relax` branch at the same charge.

**Predictions fixed now**, from round412's tables (each may fail):

P1. **d = 3 forms objects at every density tried.** The charge collects into localized peaks; the peak
    charge, radius and frequency settle onto the d = 3 stationary branch (J, E, rms, w within 10%) and stop
    drifting. No lower threshold in density.
P2. **d = 4 has a threshold.** Objects form only where a region gathers charge above J_min = 1467; below
    that the charge disperses and C relaxes towards 1. Settings with total box charge well under 1467 must
    form nothing at all.
P3. **d = 2 forms clumps that never settle.** Peaks appear but Y keeps falling logarithmically, the peaks
    keep moving, and no peak matches a static solution to better than its own drift.
P4. **The clumping is driven by the massless Y exchange.** With attraction off (Y frozen at 1) C stays near
    its initial value and no peak grows, in every d.
P5. **The clumping is not the uniform background collapse.** With the spatial mean of the Y force removed
    (background pinned) the peaks still form in d = 3 with the same peak charges.

Controls: (a) `noatt=1`, Y frozen at 1; (b) `pin=1`, the spatial mean of the Y force removed; (c) the same
seed at two spacings and two box sides; (d) a run at zero charge density (pure Y noise) to show that nothing
forms without charge.

Decision: "matter forms by itself in d" is affirmed only if, in at least two seeds, a peak's (J, E, rms, w)
matches the stationary branch to 10% and stays matched for a time long compared with 1/w, while control (a)
shows no such peak.

## 5. Non-radial stability and merger (question 2)

5a. Spatially non-radial perturbations of a relaxed d = 3 lump, inside (J = 53.75, 56.37, 63.05, 75.6) and
outside (J = 20, 38.40, 50.97, 93.46, 135, 400) round412's 52 < J < 95 transverse window: multiply u by
(1 + eps P) with P = x/r (l = 1), (3x^2-r^2)/r^2 (l = 2, m = 0), (x^2-y^2)/r^2 (l = 2, m = 2), and white
noise, at eps = 0.01 and 0.03, bc=box, T >= 2000.
P6. **Prediction: no growth in any of these, inside or outside the window**, because round412's l = 1 and
    l = 2 spectra are stable everywhere and its window instability lives in the y-residue direction, which is
    not a spatial direction. Measured growth rates |rate| < 2e-3 and the lump returns to its radial shape.
    If instead the window shows spatial l >= 1 growth, round412's l-spectrum is wrong and this is reported.

5b. The y-residue direction, 125-component code `lift.cu` (section 3, V5): rates at
w = 0.37, 0.3617771, 0.3548355, 0.345, 0.34, 0.32, 0.30, against round412's
0, 0.01557, 0.03088, (0.0484 branch), 0.04606, 0.03855, 0.00714.
P7. **Prediction: the grid rates follow that curve**, zero below w = 0.365 and above w = 0.30, peaking near
    w = 0.34. The nonlinear outcome inside the window (saturation, fission or dispersal) is *not* predicted;
    it is measured.

5c. Two lumps. `init=radial nl=2`, separation 40-80, head-on boost v = 0, 0.02, 0.05, 0.1, relative phase
0 and pi, plus a transverse boost (orbit). d = 3 at J = 38.40 each, and d = 4 at J = 2200 and 3000 each.
P8. **d = 3, v = 0, phase 0: the pair falls together and merges into one object** whose charge is the sum
    and whose energy is below the sum (the released binding energy appears as radiation and internal
    oscillation). Phase pi: expect repulsion or a bounce (the standard Q-ball result), which the scalar-Y
    attraction may override; not predicted, measured.
P9. **d = 3 orbit:** at the boost that matches round412's exact circular-orbit condition the pair stays
    bound for several orbits without disrupting (round412: first-order stable).
P10. **d = 4 near threshold** (this test was designed after the solver was written and before it was run;
    a two-lump well turns out to be unreachable, because Y = 0.67 at the companion needs r = 12.7 while the
    lumps themselves have rms 11-12, so they would merge first). The line of uniform Y is an exact vacuum,
    so an ambient rho_0 can be imposed directly (`ybg`, periodic box, background pinned). Round412's
    scaling E(N;rho) = rho^(4-d) E_1(N rho^(d-3)) gives, at d = 4, E = E_1(N rho), so a charge N in ambient
    rho behaves as charge N*rho at rho = 1 and the threshold moves to J_min(rho) = 1467/rho. Pre-registered:
    a J = 2200 lump survives at rho_0 = 1 and 0.8 (thresholds 1467 and 1834) and is destroyed at rho_0 = 0.6
    and 0.5 (thresholds 2445 and 2934); a J = 6000 lump survives at rho_0 = 0.6 (threshold 2445).
    Control, from the same scaling at d = 3 (E = rho E_1(N), internal structure independent of rho): a d = 3
    lump at J = 38.4 is unaffected at rho_0 = 0.6, only rescaled.

## Convergence and the position-weighted warning

Every production setting is run at two spacings (h and h/1.5 or h/2) and two box sides. Round416 was bitten
by a position-weighted diagnostic that was not box converged: here the position-weighted quantities are the
rms radius, the charge centroid and int rho r^2, and **each of them is reported only with an explicit box
scan at fixed spacing**, not with the solver's own edge residual. The massless Y field makes this
unavoidable: its energy has an O(1/L) tail, so E itself is a box-sensitive quantity and is reported both
from the 1/L fit at tail=0 and from tail=1.

## What would change the round412 verdict

- Objects forming in d = 4 below J = 1467, or failing to form in d = 3: P2/P1 refuted, the threshold is an
  artifact of radial symmetry.
- Spatial l >= 1 growth in the 52-95 window: round412's claim that the window is a y-residue effect is wrong.
- Two d = 3 lumps failing to merge, or merging into something that is not on the stationary branch: the
  "bound matter" half of the selection argument weakens.
- d = 2 clumps settling into genuinely static objects: the d <= 2 exclusion weakens.
