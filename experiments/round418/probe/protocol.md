# Round 418: does the lattice respond universally to a helicity-2 exchange supplied by hand?

Written before any production run. Numbers below that are called "predicted" were fixed here and are not refitted
afterwards. The only fitting step in the whole round is step 0 (calibration of A_tot from slow packets).

## Question

Round413 section 3.1-3.3 proves that no local Lorentz-invariant two-derivative theory of finitely many scalars can bend
light: static exchange charge obeys q(v) = q(0)*sqrt(1-v^2), so the light-bending coefficient d of article section 28
is exactly 0, while general relativity needs d = 2. Round413 section 4.0 identifies the one-parameter family
0 <= d <= 2 of round379 as massless scalar-tensor gravity with d = 1 + gamma_PPN.

This round does not try to generate a tensor. It supplies the helicity-2 exchange by hand as a prescribed static
potential Phi and asks the narrower question that can be settled now:

  given that exchange, do the lattice's own clocks (two species), its slow packets, and its long waves all respond to
  one and the same set of metric multipliers, universally, at finite lattice spacing?

If they do not, no emergent tensor could rescue the model. If they do, the remaining problem is isolated to generating
the tensor rather than coupling to it.

## Model (round413 section 4.6)

With F = Q + Q^2/2, steps sigma_a^l (twisted in y: the north step shifts the counter by the column x), and weights
w_l = (73920, 13860, -9240, -2464, 2016, 264, -231) for l = (1, 4, 6, 9, 11, 14, 16):

    H = sum_i (1 + 4 Phi_i) P_i^2 / 2
      + sum_a sum_i [16 (Q_i - Q_{i+5a})^2 - (Q_i - Q_{i+10a})^2] / (600 h^2)
      + sum_a sum_l (w_l / 1250000) sum_i (1 - Phi_i - Phi_{sigma_a^l(i)}) (F_i - F_{sigma_a^l(i)})^2

Phi is a prescribed external field (not a lattice degree of freedom). The equations of motion are

    dQ_i/dt = (1 + 4 Phi_i) P_i
    dP_i/dt = -( X_i * Lambda_i + (G_h Q)_i ),   X_i = 1 + Q_i

with the Phi-dressed mass operator written, using lap() = M_h of the R372 code, in the algebraically exact form

    Lambda = (1 - Phi) * lap(F) + F * lap(Phi) - lap(Phi * F)

(derived in build_probe.py; verified to be identical to the per-link form above). At Phi = 0 this is the R372
canonical rule exactly.

Why this is the right Phi-dependence: for a scalar in the harmonic-gauge weak-field metric
g = diag(-(1+2Phi), (1-2Phi) delta_ij), the Hamiltonian is (1+4Phi) pi^2/2 + (grad phi)^2/2 + (1-2Phi) m^2 phi^2/2.
The gradient term is untouched, the kinetic term carries (1+4Phi), and the mass term carries (1-2Phi). Since the
R372 mass operator is a sum over links, (1-2Phi) is distributed as (1 - Phi_i - Phi_j) per link.

### Prescribed Phi

Phi is the exact continuum potential of a uniform ball of radius r_c centred at the source point x_s:

    Phi(r) = -A/r                        for r >= r_c
    Phi(r) = -A (3 r_c^2 - r^2)/(2 r_c^3) for r < r_c      (C^1, exactly -A/r outside)

Two consequences used below: (i) outside the ball Phi is harmonic, so the mean-value property makes the
spherically-weighted average of Phi and of any component of grad Phi over a spherical probe equal to the value at the
probe's centre exactly; (ii) no periodic images and no zero-mode subtraction enter, because Phi is imposed rather than
solved. The price is a gradient kink where Phi meets itself across the periodic faces; both the probe packet and the
test beam stay far from the faces, and the field is static, so the kink cannot propagate.

Controls: pmode = 0 both multipliers (the model), pmode = 1 mass term only, pmode = 2 kinetic term only, and A = 0.

## Lattice dispersion constants fixed in advance

Symbols at spacing h = 1 for a cell-uniform field, k along one axis (computed in symbols.py, printed to symbols.txt):

    G_h(k) = sum_a [64(1 - cos 5k_a) - 4(1 - cos 10k_a)]/600          -> k^2 + O(k^4)
    M_h(k) = (6 - sum_l w_l sum_a 2 cos(l k_a)/78125)/8               -> 23.10 k^8
    beta'(k) = M_h/(G_h + M_h)        (article section 26's beta)
    omega_0(k) = sqrt(G_h + M_h),  v_ph = omega_0/k,  v_g = d omega_0/dk

| k | G_h/k^2 | M_h/k^8 | beta' | v_ph | v_g |
|---|---|---|---|---|---|
| 0.05 | 0.999957 | 22.81 | 3.56e-07 | 0.999979 | 0.999936 |
| 0.1 | 0.999321 | 21.94 | 2.196e-05 | 0.999671 | 0.998986 |
| 0.2 | 0.989836 | 18.80 | 1.214e-03 | 0.995510 | 0.986510 |
| 0.4 | 0.875196 | 10.09 | 4.508e-02 | 0.957349 | 0.893530 |

(v_g values recomputed exactly in symbols.py; the table is for orientation.)

**Where the dilaton (scalar) contamination is negligible.** The response of the long-wave branch to a uniform Phi is

    omega^2 = (1 + 4 Phi) [ G_h(k) + (1 - 2 Phi) M_h(k) ]   =>   v/v_0 = sqrt((1+4Phi)(1 - 2 Phi beta'))

so the *relative* size of the scalar (mass-operator) part of the response is beta'(k) = 23.06 (k h)^6 + O(k^8),
exactly the article section 26 coefficient. The light-bending coefficient is reduced by the factor
(1 - beta'/2). At k h = 0.1 that factor is 0.999989 and at k h = 0.2 it is 0.999393: **we therefore run the primary
bending and delay tests at k h = 0.1 and k h = 0.2, where the scalar contribution to the bending is below 0.06%, well
under the ~1% precision of the measurement.** We additionally run k h = 0.4, where the predicted deficit is 2.25%, as a
positive check that the artefact is there with the predicted size and the predicted (k h)^6 scaling.

## Validation gates (run before any production; if either fails, stop and report)

V1. **Phi = 0 bit for bit.** probe.cu with A = 0 must reproduce, bit for bit, the R372 runs
    /tmp/core392.ruo2vd4X/s{1,2}/n{540,700}_s{1,2}_a12_dt250_v0_0.dat (all 122 columns, difference exactly 0).
V2. **Uniform Phi = -0.01, clock ratio.** A k = 0 small-amplitude harmonic-r plane wave (uniform envelope) must change
    its frequency by the factor sqrt((1+4 Phi)(1-2 Phi)) = **0.98954535** for both species, to within 1e-4 relative
    (fp32 and phase-fit error). Round413 quotes 0.98955 and 1 + Phi = 0.99; the exact lattice value is the former.
V3. **Uniform Phi = -0.01, long-wave speed.** wave.cu must give v/v_0 = sqrt((1+4Phi)(1-2 Phi beta'(k))), which at
    k -> 0 is **0.97979590** (round413 quotes 0.97980) and at k = 0.2 is 0.97981, to within 1e-4 relative.
V4. **Vacuum dispersion of wave.cu.** omega(k) measured at Phi = 0 must match sqrt(G_h(k) + M_h(k)) to 1e-4 relative at
    k = 0.1, 0.2, 0.4 (this validates that the new single-component code carries the same stencils as core.cu, which
    is legitimate because the cell-uniform subspace is exactly invariant: the steps permute counters, and a
    counter-independent field is unchanged by the twist).

## Pre-registered tests

### 0. Calibration (the only step at which anything is fitted -- and even it is a prediction here)

Addendum written before production, after the coordinator's reminder that G = 1/(4 pi rho_0^2) has no free parameter
and must be predicted rather than fitted (round413 2.3). Two variants:

* **Dilaton off (primary).** The source is Phi and nothing else: there is no lattice scalar field at the source, so
  A_tot = A exactly, and the "calibration" is itself a prediction. d = 2A/A_tot = 2.
* **Dilaton on (secondary, variant c of round413 4.6).** A_tot = A + G_s E_source with G_s = 1/(4 pi rho_0^2), so the
  scalar part is predicted too: round373/article section 26 measured E/(4 pi) = 2.33 for species 1 and 1.73 for
  species 2 at amplitude 1.2, against measured accelerations 2.27/2.32/2.27 and 1.66/1.74/1.67. Nothing is fitted in
  this variant either; d = 2A/(A + G_s E) is predicted outright. We therefore report the calibration fit only as a
  consistency check against the prediction, never as a parameter.

Because the probe responds linearly to a weak background, the dilaton-on A_tot can be obtained either by adding the
source's 1/r scalar tail to the initial lattice field (run DS below) or by composing this round's measured tensor
response with the already-established scalar response. We do the composition for the headline number and run DS as a
direct check if time allows.

A prepared R372/R382 packet (species 1: m1 = 0.35943567; species 2: m2 = 0.41562694), amplitude 1.2, self-consistent
scalar tail, is placed at the box centre at rest. The Phi source sits at distance D along +w. Measure the extra
displacement of the packet's energy centroid relative to the A = 0 control, Delta wbar(t), and fit
Delta wbar = c0 + c1 t + a t^2/2 over 0 < t <= 420. Define

    A_tot = a * D^2.

Dilaton off (the source has no lattice scalar field of its own: Phi is the entire source), so the prediction is
A_tot = A. **The two species must agree.** Accept if |A_tot/A - 1| < 2% for both species and the two species agree to
2%. This is the only step at which anything is fitted.

### 1. Bending

A long-wave (cell-uniform branch) Gaussian beam is launched along +w at impact parameter b in x. Measure
theta_k = p_x/p_w with p_i = -sum_j P_j (Q_{j+e_i} - Q_{j-e_i})/2, and the energy-weighted transverse centroid xbar(t).

Predicted (corrections from the symbols above, all < 2% at k <= 0.2 and computed exactly in predict.py):

    theta_k = -f_theta_k * integral of dPhi/dx along the path,
              integral = (A/b) * [z2/sqrt(b^2+z2^2) + z1/sqrt(b^2+z1^2)]  ->  2A/b for a long path
    f_theta_k = (v_ph/v_g)(2 - beta')  = 2.00254 at k = 0.1, 2.03172 at k = 0.2, 2.23944 at k = 0.4 (symbols.txt)
    bending coefficient  B = |theta_k| * b = A * f_theta_k * [path factor]  ->  4A in the continuum limit

The energy-centroid deflection uses f_theta_g = f_theta_k/(v_ph v_g) instead (2.00642 at k = 0.1, 2.08386 at k = 0.2).

and the measured d/2 = A/A_tot = B/(4 A_tot). Because the dilaton is off, the prediction is d = 2 exactly, i.e. the
full general-relativistic deflection. Accept if B/(4 A_tot) = 1 within 3%.
The transverse Gaussian average of the deflection needs no correction at second order, because x/(x^2+y^2) is harmonic
in the transverse plane; the exact Gaussian and finite-path averages are done numerically in predict.py.

### 2. Redshift

With the same packet runs as test 0, measure the internal oscillation frequency of the packet (unwrapped phase of the
profile-weighted complex clock amplitude, columns 69/70 of the output) and compare to the A = 0 control at the same D.
Predicted fractional shift -A_tot/r, evaluated along the measured centroid trajectory r(t) so that the packet's own
fall does not bias the result. Run D = 100, 160, 220 and fit the shift against 1/D. Accept if the fitted coefficient
equals A_tot to within 3% for both species.

### 3. Shapiro delay

From the same beam runs as test 1: the arrival-time lag of the beam's energy centroid relative to the A = 0 control,

    lag(t) -> (2 - beta')/v_g * A * ln(4 x1 x2 / b^2)

with x1, x2 the path lengths before and after closest approach. **The ratio lag/theta_k needs no calibration at all**
and is therefore the sharpest test:

    lag / |theta_k| = (f_lag / f_theta_k) * b * ln(4 x1 x2 / b^2) / 2

with f_lag and f_theta_k the exact symbol factors tabulated in symbols.txt (both equal 2 in the continuum limit; A
and the whole normalisation of the source cancel).  At k = 0.1 the factor f_lag/f_theta_k is 1.00033 and at k = 0.2 it
is 1.00451, so this ratio is parameter-free to better than 0.5%.  Using the energy-centroid deflection instead of the
wavevector deflection replaces f_theta_k by f_theta_g.

Accept if the measured ratio matches to within 3%.

### Controls

C1. A = 0 (also serves as the reference run for every difference measured above).
C2. pmode = 1, Phi in the mass term only. Predicted: clock ratio sqrt(1-2Phi) (opposite sign, so A_tot = -A, a
    *repulsive* source), bending coefficient B = -2 A beta' (essentially zero), hence d = 0. This is round413's
    scalar-only no-go reproduced inside the same code.
C3. pmode = 2, Phi in the kinetic term only. Predicted: clock ratio sqrt(1+4Phi), A_tot = 2A, B = 4A, hence d = 1.

C2 and C3 together decompose the d = 2 of the full model into its two halves and are a strong check that the measured
numbers are not an artefact of the measurement pipeline.

### Convergence

* Two spacings. Packets: box 540 and 700 at fixed h (box convergence) and, for the beam, the matched-physics pair
  (N=540, h=1, k=0.2, b=60, A=0.5, dt=0.25) versus (N=1080, h=1/2, k=0.1, b=120, A=1.0, dt=0.125). In lattice units a
  halving of h means k -> k/2, b -> 2b, A -> 2A, dt -> dt/2, all physical lengths doubled.
* Two time steps per test: dt = 0.25 and 0.125.
* Two box sizes for everything with a 1/r tail: 540 and 700 for the packets (round373 found boundary effects between
  540 and 660), 540 and 660 for the beam.
* Two amplitudes for the beam (1e-3 and 2e-3) to confirm the linear regime, and two A values (0.5 and 1.0) to confirm
  linearity in the source strength.
* Round416's protocol warning applies directly here: every observable in this round (centroid displacement, transverse
  centroid, arrival lag) is weighted by absolute position, so the box must be converged explicitly before the spacing,
  and the solver's own edge diagnostic is too crude to catch contamination. Every quantity reported is therefore shown
  at two boxes.

## What this can and cannot show

Can show: whether the lattice's actual clocks, packets and long waves obey one set of metric multipliers universally
at finite h, and whether the two clock species agree.

**Cannot show, and we state it in the report:** this does not derive d. G_t (equivalently A) is inserted by hand. The
d = 2 predicted above is a consequence of what was put in, not of the lattice. Stage 2, where the source is built from
the lattice's own stress tensor, is where the lattice momentum non-conservation of article section 27 becomes the real
obstacle.
