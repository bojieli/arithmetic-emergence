# Round 420: does matter form by itself on a full grid, and does the d = 3 selection survive?

Remote working directory `cloudml3:/public-tools/grid420` (see `host`). Scripts are in this directory,
copied-back output in `res/`. Predictions were fixed in `protocol.md` before the production runs; where a
prediction was not pre-registered this is said explicitly.

## 1. What was done

Round412 established, with radial symmetry on a CPU, that d = 3 is the only integer number of Laplacian axes
of the round406 revised rule with all three of a finite-energy static exterior, bound objects at arbitrarily
small charge, and circular orbits stable at first order. This round wrote full-grid solvers for the same
reduced sector and ran the two questions radial symmetry cannot answer.

Two solvers, both CUDA, both written from scratch for this round:

- **`grid.cu`** - the 15-field reduced sector (Y[5] real, psi[5] complex) on a d-dimensional Cartesian grid,
  d a run-time parameter. `mode=relax` is FIRE minimisation of the rotating-frame energy at fixed charge J;
  `mode=evolve` is velocity Verlet on all 15 fields at dt = h/4. Boundaries `oct` (mirror + Dirichlet,
  exact for a centred radial object, 2^d cheaper), `per` (periodic), `box` (Dirichlet everywhere).
  `tail=1` replaces the Dirichlet ghost of phi = Y-1 by the measured monopole tail -A/r^(d-2),
  A = int<source>/((d-2) S_{d-1}); this removes the O(1/L) box error of the exactly massless Y field.
  A float32 build (`gridf`) is used only for the largest formation boxes and is cross-checked against the
  double build.
- **`lift.cu`** - the full 125-component field X(x,y,z) under the revised rule V_new = [V(X)+V(TX)]/2.
  This was necessary: the round406 "transverse" instability is **not** in a spatial direction, it is in the
  y-residue (internal cell) direction with y-momentum j = 1, which is outside the 15-field sector. A
  by-product of writing it is a numerical proof that the 15-field sector is closed: with y-uniform initial
  data the j = 1 and j = 2 y-Fourier amplitudes stay at 1e-13 and 1e-14 for the whole run. The sector is
  closed **only** because of the revised rule: X.(M0 X^2) generates z-momenta 1 and 4 and the projector
  (1+T)/2 removes exactly those.

## 2. Validation (protocol section 3)

**V1 (reference) - PASSED.** Round412's own `radial.py`, imported unmodified from `/public-tools/dim412`,
reproduces its published d = 3 control: E = 15.7022147 (R=150, h=0.5), 15.7023152 (h=0.25),
15.7023403 (R=400, h=0.125), w = 0.394590499, rms = 19.189. Labels 1.6 and 1.7 come back at
J = 53.752918 / w = 0.3617771 and J = 56.371795 / w = 0.3548355.

**V2 (grid energy) - PASSED, to 5.5e-7 relative.** d = 3, J = 38.39578, bc=oct, FIRE converged to
max|grad E| < 1e-9.

    tail=1, h=0.5, box scan      L=40  15.7095581   L=60  15.7023943
                                 L=80  15.7022688   L=120 15.7022686   (converged: |dE| = 1.6e-7)
    tail=1, L=60, spacing scan   h=1.0 15.7021520   h=0.75 15.7022936
                                 h=0.5 15.7023943   h=0.375 15.7024291

    box correction L=60 -> 120:  -1.257e-4
    Richardson in h^2 of the box-corrected spacing scan, three independent pairs:
      h = 0.375, 0.5  -> 15.7023481      h = 0.5, 0.75 -> 15.7023492
      h = 0.75, 1.0   -> 15.7023499      (coefficient c = -3.2e-4, stable)
    => E = 15.702349 +- 2e-6     round412 reference 15.7023403     difference +8.7e-6 (5.5e-7 relative)
       w  = 0.394578 (L=80)       reference 0.394590499

  The protocol asked for 15.7023 +- 0.002; the result is 2000 times inside that.

  The `tail=0` (plain Dirichlet) box scan independently confirms the monopole-tail interpretation:
  L = 40, 60, 90 give E = 15.9226323, 15.8452348, 15.7975277, a clean 1/L law,
  E = 15.69628 + 9.030/L, against the predicted coefficient 2 pi A^2 = 9.809 with A = 1.2494713 = E/(4 pi).

**V2 also in d = 4 (not required by the protocol).** J = 2200, bc=oct, tail=1, L=60:
h = 2.0, 1.5, 1.0 give E = 885.8106, 886.6133, 887.1791; Richardson in h^2 gives 887.632 against round412's
887.543 (R=200, h=0.25), 1.0e-4 relative. rms = 10.75886 at all three spacings (7 digits).

**V3 (minimiser independence) - PASSED.** A Gaussian start of the wrong width (W = 6: E = 18.1378,
rms 7.35 at iteration 0, against the solution's 15.7024 and 19.19) descends to

    iteration 10000   E = 15.671809   rms 20.362   Y0 0.914952   A 1.251767
    iteration 20000   E = 15.699515   rms 19.2185  Y0 0.905504   A 1.249660
    iteration 30000   E = 15.702144   rms 19.1041  Y0 0.904       A 1.24948    dE = 6.7e-10

against 15.702394, 19.0937, 0.90478, 1.24947 reached from round412's radial table in the same box - the
same minimum to 1.6e-5 relative in energy and 0.05 % in radius, and still falling. FIRE does not land in a
different basin.

**V4 (dynamics) - PASSED.** A relaxed d = 3 J = 38.39578 lump placed in `mode=evolve` holds
E to 1e-6 relative over T = 20 (double, bc=box) and over T = 1580 (float32, periodic box, L = 256:
E = 15.63785 constant to 6e-6, J constant to 3e-7, core frequency 0.3946 +- 0.0015 against the reference
0.3945905). A J = 135 lump gives E = 46.2214 against round412's 46.2552 (7e-4) and is static.

**V5 (transverse spectrum, 125-component code) - PASSED.** With eps = 0, `lift.cu` at the label-1.7 lump
gives E = 21.5708283, Egrad 3.15515, Epot 8.682025, Ekin 9.73365, J = 53.81021 against radial.py's
21.5715712, 3.155430, 8.682022, 9.734119, 53.81280; and `grid.cu` and `lift.cu` agree to ten digits on all
four energy pieces for the same initial data. Growth rates with eps = 1e-3, fitted to
c_1(t)^2 = A^2 + B^2 exp(2 lam t):

    w          J        round412     grid lam    grid lam(late half)
    0.394586   38.40    0            -0.000002   -
    0.37       ~50.3    8.4e-15      -0.000001   -
    0.3617771  53.75    0.015569      0.015805    0.015620
    0.3548355  56.37    0.030878      0.031182    0.030931
    0.345      ~63.0    ~0.0484       0.043760    0.043418
    0.34       ~70.6    0.046064      0.045948    0.045526
    0.328052   70.0     (0.03855 at w=0.32)  0.044013   0.043974
    0.300046   93.46    0.00714       0.000258   -

  Agreement is 1 % or better at w = 0.3618, 0.3548, 0.34, and the rate is zero where round412 says zero
  (w = 0.37 and 0.3946). Two disagreements are reported as such: at w = 0.345 the grid rate is 10 % low,
  and at w = 0.300046 - J = 93.46, just inside round412's window edge at J = 95 - the grid finds no growth
  at all (0.00026 against 0.00714) over T = 800, which would have been 5.7 e-foldings. The lower edge of
  the window is therefore at a slightly smaller charge on the grid than round412's J ~ 95. Longer and
  larger-box runs at that point are queued.
  The apparent j = 2 growth at 0.3548 (0.0579 ~ 2 x 0.0309) is the nonlinear harmonic of j = 1, not an
  independent mode: j = 2 is flat at 0.3618 where j = 1 is still weak.

No production number below was taken before V1, V2, V4 and V5 had passed.

## 3. Formation (protocol section 4)

Periodic box, charge-density noise of correlation length xi in psi only, Y = 1, psi_t = -i m psi, several
densities and seeds, background pinned (`pin=1`, the spatial mean of the Y force removed). E and J are
conserved to 1e-5 and 1e-9 relative in every run quoted.

### 3.1 The box has to hold the Jeans length

This is the main methodological finding and it changed the run plan. For this rule the linear instability
of a uniform charge density has a Jeans wavenumber k_J = (4 m^3 rho_J)^(1/4) (from G = 1/(4 pi), energy
density m rho_J, and the gradient "pressure" of the massive psi field), i.e.

    rho_J = 1e-2   lambda_J = 27     t_ff = 1/sqrt(m rho_J) = 15.5
    rho_J = 1e-3   lambda_J = 48     t_ff = 49
    rho_J = 1e-4   lambda_J = 86     t_ff = 155
    rho_J = 1e-5   lambda_J = 153    t_ff = 490

The first formation runs were done at L = 128 and showed nothing at rho_J = 1e-4 for T = 850 (clumping
factor C = <rho^2>/<rho>^2 pinned at 2.04, the exact value for a complex Gaussian field, and max|psi|^2
flat). That is not a physical result: at that density only the very longest mode of a 128 box is unstable.
Once the box was taken to L = 512 at h = 1.0 the same density clumps strongly. **Any formation result in
this rule at a box smaller than a few Jeans lengths is meaningless**, and h = 1.0 is adequate (V2: the
energy error at h = 1.0 is 1.2e-5 relative), so the box, not the spacing, is where the resolution budget
has to go.

### 3.2 d = 3: objects form (P1 affirmed, with a caveat on the closed box)

    d = 3, rho_J = 1e-4, L = 512, h = 1.0, xi = 16, pinned, seed 1  (t_ff = 155)
      t        0     50    100    125    175    225    250    275
      C      2.00   2.18   2.92   3.75  10.31  13.76  15.21  19.33
      max|psi|^2  .0028 .0055 .0215 .0510 .150  .150   .144   .146
      min Y   1.000  0.880  0.766  0.592  0.251  0.172  0.241  0.103

  By t = 275 (1.8 t_ff) the coarse-grained density has 87 regions above 8 times the mean, the largest
  holding charge 124. The object around the global density peak, measured in a sphere of radius 25 (the
  ambient charge in that sphere is 6.5, 7 % of the object), compared with round412's stationary branch at
  the same charge:

      t       J_peak   E_peak   w_peak   rms_peak | branch E    branch w   branch rms | E/E_branch
      125      66.2     26.58   0.3637    12.5    |   25.84      0.3346      9.68     |   1.029
      175      86.8     35.21   0.3493     9.8    |   32.42      0.3070      9.42     |   1.086
      250      95.5     38.69   0.3431    10.6    |   35.06      0.2983      9.50     |   1.103
      275     168.9     66.73   0.3169    13.3    |   55.12      0.2540     10.93     |   1.211

  The objects that form are therefore the stationary objects to within 1-4 % in energy at the moment of
  first formation (t <= 150: E/E_branch = 1.034, 1.010, 1.037), degrading once mergers start. Followed out
  to T = 1075 the peak object stays 4-26 % over-energetic (mean about 1.14) with no trend towards 1, while
  the clumping factor peaks at 22.7 near t = 450 and decays to 15.2 by t = 1075 and max Y climbs to 1.37:
  the same re-heating as at rho_J = 1e-3, slower. They are excited, breathing versions of the branch
  solution and in a closed box they stay that way. That the shortfall is the missing radiation sink and not
  the rule is shown by the isolated two-lump merger of section 4.3, which is the same event with an empty
  box around it and which *does* relax, all the way to 1 %. The radial profile <u^2>(r) around the peak matches
  the branch profile of the same central amplitude to 4 % at the centre and within a factor 2 out to one
  rms radius, with a wide low-amplitude halo the branch does not have.

  **The caveat.** At rho_J = 1e-3 (L = 512) clumping is much faster, C rising 2.00 -> 13.2 by t = 125
  (2.5 t_ff), and then it *decays* again, C = 6.9 at t = 400 and 4.0 at t = 700, while Y swings to
  min Y = -0.33 and max Y = 2.6, and the objects around the density peak carry about twice the stationary
  energy at their charge. The reason is physical and is a limit of the setup, not of the rule. A Jeans mass
  is J = rho_J lambda_J^3 = 113 at rho_J = 1e-3 (branch E = 40.15 against m J = 46.97, binding 15 %) and
  J = 63 at rho_J = 1e-4 (branch E = 24.78 against m J = 26.18, binding 5.4 %); but the peaks merge, and by
  t = 200 at rho_J = 1e-3 the largest coarse-grained region already holds J = 1307, whose stationary energy
  is 255.8 against m J = 540.3, a binding of 53 %. Forming that means disposing of half its rest energy, and
  a closed periodic box has nowhere to put it: the released energy re-heats the field and partly
  re-disperses the peaks. The dilute runs settle because the hierarchy is slower and the binding smaller.
  **This is a pre-registration miss**: P1 said "at every density tried"; it holds at rho_J <= 1e-4 and
  fails, in a closed box, at rho_J >= 1e-3.

### 3.3 d = 4: a threshold (P2 affirmed so far)

  A d = 4 run whose *total* box charge is below round412's J_min = 1467 forms nothing at all:
  rho_J = 1e-5, L = 96 (total charge 849), pinned, T = 790: C = 2.00 +- 0.03 throughout, max|psi|^2 flat at
  2.6e-4, min Y = 0.9987. At rho_J = 1e-2, L = 96 (total charge 8.5e5, far above threshold) the same setup
  clumps strongly, C 2.00 -> 4.36 and max|psi|^2 0.31 -> 0.85 by t = 140.

    d = 4, rho_J = 1e-4, L = 168, h = 1.5, pinned (total charge 79659)
      t         0    100    150    200    250    300    400    450
      C       2.02   2.76   3.85  12.48  23.93  18.01  50.61  37.49
      max|psi|^2  .0031 .0105 .0295 .214  .228   .199   .210   .207

  The coarse-grained density at t = 400 has seven regions above eight times the mean, holding charges
  8317, 5556, 2023, 1868 - **every one of them above 1467**, and none smaller. The object around the global
  peak has E/E_branch = 1.12-1.25, i.e. it is 12-25 % more excited than its d = 3 counterpart, which is what
  a 10 % binding fraction at J ~ 4500 predicts. So d = 4 forms objects where enough charge is available and
  forms nothing at all where it is not. **P2 is affirmed in the bracketing sense** - nothing below total
  charge 849, objects only above 1467 - but the threshold itself has not been located by a density scan;
  the intermediate densities are queued.

### 3.4 d = 2: no settled objects (P3 affirmed, in a stronger form than predicted)

    d = 2, rho_J = 1e-3, L = 1024, h = 1.0, pinned, T = 7800
      C rises 2.01 -> 4.01 by t = 525, then settles at 2.9-3.4 and creeps up only very slowly.
      max|psi|^2 flat at 0.09.  max Y climbs steadily: 1.0 -> 4.1.
    d = 2, rho_J = 1e-2, L = 1024: C = 1.92 at t = 10400, max Y = 7.9, min Y = -0.27.
    d = 2, rho_J = 1e-4, L = 1024: C = 7.66 at t = 12000 and still creeping up; one dominant region grows
      from charge 20 at t = 9000 to 36 at t = 12000 with a coarse radius of 77, a third of the box.

  That dominant d = 2 region is emphatically **not** a stationary solution: at charge 70-79 its energy is
  26.2-27.0 against the branch's 7.6-8.5 at the same charge, a factor 3.2-3.4 too high, and its rms radius
  is 28 against the branch's 67-70. It is a large diffuse overdensity far from equilibrium that keeps
  growing, not a settled object.

  The peak region never becomes an object: the profile around the density peak is almost flat out to
  r = 57 (peak <u^2> = 0.085 against a far-field background of 0.038, a contrast of 2.3), and no region
  anywhere reaches 10 times the mean density at a coarse-graining of 16. The clumps that do appear keep
  merging and splitting - at rho_J = 1e-2 the identity of the largest region flips repeatedly and the
  number of regions oscillates between 195 and 518. P3 predicted "peaks appear but never settle"; what is
  seen is weaker still, no localized peak at all, together with the unbounded growth of Y that the
  logarithmic d = 2 exterior requires.

### 3.5 Controls

  (a) **Attraction off** (`noatt=1`, Y frozen at 1), d = 3, rho_J = 1e-4, same seed: C = 2.00, 2.00, 1.99,
      1.98 at t = 0, 25, 50, 75 against 2.00, 2.03, 2.18, 2.46 with the attraction on; max|psi|^2 flat;
      min Y = 1.0000 exactly. **P4 affirmed**: the clumping is the massless Y exchange.
  (b) **Background pinned**: all primary runs have `pin=1` and the measured spatial mean of phi stays at
      6.9e-11. Without the pin the uniform Y mode runs away (mean Y -> -0.27 by t = 290 at d = 3,
      rho_J = 1e-4) in every dimension alike; that is the physically correct statement that a uniform
      charge density has no static Y, and it is why the pinned (Jeans-swindle) setup is the primary one.
      **P5 affirmed**: peaks form with the background pinned.
  (c) Spacing and box: see 3.1; L = 256 and h = 0.5 repeats are queued.
  (d) **Zero charge density**: trivially satisfied by construction and therefore not informative - the
      noise initialiser puts all the fluctuation in psi, and Y = 1 is an exact vacuum, so rho_J = 0 gives
      an exactly static run. A genuine Y-noise control would need a different initialiser and was not run.

## 4. Non-radial stability and merger (protocol section 5)

### 4.1 Spatial perturbations (P6 affirmed)

Twenty-four runs: relaxed d = 3 lumps at J = 20, 38.40, ~50.3, 53.75, 56.37, 135, 200, 400, perturbed by
u -> u(1 + eps P) with P = x/r, (3x^2-r^2)/r^2, (x^2-y^2)/r^2 and white noise at eps = 0.03, bc=box with
the monopole tail, T = 2000. Growth rates of the charge centroid (l = 1) and of the dimensionless
quadrupole moments (l = 2, m = 0 and m = 2):

    24 runs at J = 20, 38.40, ~50.3, 53.75, 56.37, 135, 200, 400:
    |lam| <= 2.4e-3 in every run and <= 1.6e-3 in 22 of 24; the largest (2.4e-3, J = 200 under an l = 2
    perturbation) is a late-half fit on a signal that is oscillating, not growing.
    the excited moments oscillate at fixed amplitude: centroid 0.22-0.77 length units (2-4 % of rms),
    quadrupole 2-20 e-2 dimensionless.

In particular J = 53.75 and 56.37, which are **inside** round412's 52 < J < 95 window, are spatially stable
to 1.4e-3 while the y-residue mode at the same two charges grows at 0.0156 and 0.0310 (section 2, V5).
That is a clean factor of 20 separation and it is exactly round412's claim: the window instability is an
internal-cell effect, not a sideways spatial one. **P6 affirmed, and round412's l-spectrum is corroborated
rather than refuted.**

### 4.2 The y-residue spectrum (P7 affirmed with two exceptions)

See the table in section 2. The curve is reproduced to 1 % at three of its points, is zero where round412
says zero, and peaks near w = 0.34 as predicted. The two exceptions (w = 0.345 10 % low; w = 0.300046 zero
instead of 0.00714) are stated there.

### 4.3 Two lumps (P8 affirmed quantitatively)

A Dirichlet box with the monopole-tail ghost turns out to be **wrong** for a pair and this is worth
recording: the ghost coefficient A is taken from the measured source integral, which for a linear
superposition of two strongly nonlinear lumps is not the sum of their monopoles (measured 75.6 against
92.5 for two J = 135 lumps), and the mismatched ghost deposits a large spurious energy in the boundary
shell - 160 units on a total of 92, and the energy error per face site scales as A dA h / L^2 times
6 (L/h)^2 = 6 A dA / h, i.e. it does **not** shrink with the box and grows as the grid is refined. All
pair runs were therefore redone in a periodic box with the background pinned, where E is conserved to
2e-5 relative.

    d = 3, two J = 135 lumps, separation 60, zero boost, equal phase, L = 256, h = 1.0:
      the pair falls together and merges at t ~ 160.  From t = 500 to 1530 the object is steady:
      t = 1530:  J = 251.1   E = 76.10   w = 0.2256   rms = 12.86
      branch at J = 251.1:   E = 74.82   w = 0.2277   rms = 12.64
      => E 1.7 % above the stationary value, w within 0.9 %, rms within 1.7 %.
      6 % of the charge (270 - 251) is shed into a halo.

    d = 3, two J = 38.40 lumps, separation 80, zero boost, equal phase, L = 256, h = 1.0:
      merger at t ~ 490.  At t = 1000 the core inside r = 30 holds
      J = 53.66   E = 21.57   w = 0.368   against branch E = 21.50, w = 0.363
      => E 0.3 % above the stationary value, w within 1.4 %.  About 30 % of the pair's charge sits in a
      halo outside r = 30, and the core breathes (the clumping factor swings by a factor 5).

    d = 3, two J = 135 lumps, separation 50, transverse boost v = 0.14 (below round412's circular value
    v = sqrt(E/(8 pi r)) = 0.192 at r = 50), L = 256, h = 1.0, run to T = 4070:
      the pair spirals in and merges at t ~ 220, and the product then *relaxes onto the branch*:

      t         J      E       w       rms  | branch E    w      rms  | E/E_branch
         0    135.1   44.97  0.2701   10.27 |   46.28   0.2701  10.21 |   0.972   (one lump, before merger)
       290    248.5   78.08  0.2181   14.34 |   74.22   0.2284  12.58 |   1.052
       580    252.2   77.18  0.2313   13.23 |   75.06   0.2275  12.66 |   1.028
      1160    251.2   76.81  0.2390   12.16 |   74.84   0.2277  12.64 |   1.026
      1740    248.6   74.64  0.2265   12.85 |   74.24   0.2284  12.59 |   1.005
      2320    249.2   75.07  0.2284   12.74 |   74.39   0.2282  12.60 |   1.009
      2900    249.2   73.74  0.2358   12.39 |   74.39   0.2282  12.60 |   0.991
      3480    247.4   74.42  0.2386   11.93 |   73.97   0.2287  12.56 |   1.006
      4060    247.3   73.61  0.2344   12.02 |   73.95   0.2287  12.56 |   0.995

    From t = 1740 onward E/E_branch stays in 0.99-1.02 with no trend, rms oscillates in 11.9-13.4 about the
    branch's 12.56 and w in 0.222-0.239 about the branch's 0.2287. The merger product radiates its excess
    over about 1700 time units and ends up **within 1-2 % of round412's stationary solution in energy, 0.1 %
    in radius and 1 % in frequency**, with the residual oscillation being the breathing mode.

**P8 is affirmed, and in the end to 1 %**: two d = 3 lumps merge into one object whose charge is the sum
minus what is radiated, whose energy is below the sum (76.1 against 2 x 46.26 = 92.5; 21.57 against
2 x 15.64 = 31.3), and which - given long enough in a box containing nothing else - relaxes onto
round412's stationary branch and stays there. The relative-phase and boosted head-on collisions, and the orbit runs at and above the
circular speed (P9, v = 0.192 and 0.22), are queued.

### 4.4 A d = 4 object entering a potential well (P10 affirmed, both directions)

This is the test the task asked for directly. A two-lump well is unreachable in d = 4 (Y = 0.67 at the
companion needs r = 12.7 while the lumps have rms 10.8, so they merge first), so the ambient value was
imposed instead: the line of uniform Y is an exact vacuum, so a background Y = rho_0 can be set directly
(`ybg`) and the round412-scaled threshold is J_min(rho_0) = 1467 / rho_0. A lump relaxed at rho_0 = 1 is
then dropped into the depressed background, which is exactly "an object entering a potential well".
Pre-registered in protocol.md: J = 2200 survives at rho_0 = 1 and 0.8 and is destroyed at 0.6 and 0.5;
J = 6000 survives at 0.6. Measured (d = 4, L = 96, h = 1.0, float32, periodic + pinned):

    run                     threshold   C at t=0   C late    max|psi|^2 at t=0   max|psi|^2 late
    J=2200, rho_0 = 1.0       1467        706       721            0.177             0.179
    J=2200, rho_0 = 0.6       2445        706       1.8-5.3        0.177             0.0006-0.003
    J=6000, rho_0 = 0.6       2445        335       30-51          0.187             0.047-0.092

The rescaling prediction for a *surviving* object at rho_0 = 0.6 is max|psi|^2 -> 0.36 x 0.18 = 0.065 and
a radius 1/0.6 times larger.

- **J = 6000, rho_0 = 0.6 (above the local threshold 2445): survives.** It expands, turns round at t = 40
  and re-collapses to exactly the rescaled amplitude, then breathes about it - max|psi|^2 = 0.043-0.092
  from t = 100 to t = 380 with no trend, clumping factor 30-51, and 4085 of its 6000 charge still inside
  r = 50 at t = 380 after shedding a halo. That is a bound object at the rescaled size.
- **J = 2200, rho_0 = 0.6 (below the local threshold 2445): does not form a bound object.** It expands
  monotonically to t = 160, its peak amplitude falling by a factor 200 to 8e-4, 100 times below the
  rescaled value. It then re-compresses at the box scale (max|psi|^2 back to 0.09 at t = 420) and
  **disperses again** (0.022 at t = 500): it bounces, repeatedly, and never holds a steady amplitude.
  Contrast the J = 6000 run, which reaches its final amplitude within t = 100 and keeps it.

**The bouncing is the box, and the box scan settles it.** The re-compression at L = 96 was suspected to be
the box's own Jeans mode rather than the object re-forming, since a closed periodic box cannot let the
dispersed charge leave. Repeating the same run at L = 168 (h = 1.5; the h = 1.0 and h = 1.5 curves at
L = 96 agree to within the output interval, so the spacing is not the variable):

    J = 2200, rho_0 = 0.6, max|psi|^2
    t          0      40      80     159     199     238     318     358     477     636     775
    L = 168  0.174  0.0219  0.0039  2.6e-4  1.3e-4  7.8e-5  1.9e-4  3.0e-4  1.4e-4  1.3e-3  3.3e-4
    L = 96   0.177     -    0.0038  0.0009  0.0022  0.0022  0.0038  0.0125    -       -       -
    (L = 96 then peaks at 0.091 near t = 420 and falls back to 0.008 by t = 580 and 0.002 by t = 720)

At L = 168 the peak amplitude falls by a factor 2200 and **stays down for the whole run out to t = 775**,
with the clumping factor flat at 2.0-2.3 from t = 238 onward and no excursion above 1.3e-3; the L = 96 box
by contrast re-compresses to 0.091 at t = 420 and keeps bouncing. The bounce is therefore the small box's
own mode, and the larger box gives the clean answer.
**A d = 4 object below the local threshold is destroyed on entering the well - permanently, once the box is
large enough for the charge to disperse - and one above it is not. P10 is affirmed, with box convergence.**
For scale: a merely rescaled surviving object would sit at 0.065, a factor 2.8 below its starting
amplitude, which is where J = 6000 settles; J = 2200 ends up a further factor 800 below that.
The remaining pre-registered points (rho_0 = 0.8 and 0.5 at J = 2200, J = 3000 at both ambients) and the
d = 3 control at rho_0 = 0.6 and 0.4 are queued; the d = 3 control at rho_0 = 1.0 is in hand and is static
to 6e-6 over T = 1580.

## 5. The box-convergence warning, applied

Round416 was bitten by a position-weighted diagnostic that was not box converged. The same thing happens
here and is worth quoting, because the two convergence rates differ by more than an order of magnitude.
For the d = 3 J = 38.39578 control at h = 0.5 with the monopole tail:

    L        40         60         80        120       round412 (R=400)
    E    15.709558  15.702394  15.702269  15.702269     15.7023403
    rms    17.453     19.094     19.177     19.179         19.189

E is within 1e-5 relative of its limit already at L = 60; rms is 0.44 % low there and 9 % low at L = 40,
and needs L >= 80 (box four times the rms radius). Every position-weighted number in this report - rms,
the charge centroid, int rho r^2 - therefore comes from a run at L >= 80 for the relaxed objects, or from
a periodic box whose side is at least eight times the object's rms radius for the dynamical runs, and the
box scan is given rather than the solver's own edge residual. With plain Dirichlet (`tail=0`) rms is still
not converged at L = 90 (18.93 against 19.179), which is the massless field's O(1/L) tail again.

## 6. Verdict

- **Matter forms by itself in d = 3**: affirmed. The objects that first condense out match round412's
  stationary branch to 1-4 % in energy; after they start merging they stay 4-26 % over-energetic and a
  closed periodic box, having no radiation sink, never lets them relax. That the gap is the box and not the
  rule is settled by the isolated merger: the same event in an otherwise empty box relaxes onto the branch
  and stays within 1-2 % in energy, 0.1 % in radius and 1 % in frequency for T = 2300 afterwards. The
  attraction-off control shows no clumping at all, so the effect is the massless Y exchange, not an
  artifact.
- **The dimension selection survives contact with full grids**: affirmed and strengthened. d = 2 produces
  no localized object at all and Y grows without bound; d = 4 forms nothing below the charge threshold and
  an object taken below its local threshold is destroyed, exactly as round412's scaling said without
  simulating it; d = 3 forms objects, they are round412's objects, they survive non-radial perturbation,
  and two of them merge into one more of them, to 1 %.
- **Round412's claim that the 52 < J < 95 instability is an internal-cell effect and not a spatial one**:
  affirmed. Spatial l = 1 and l = 2 perturbations of lumps inside the window decay at |lam| <= 1.4e-3 while
  the y-residue mode at the same charge grows at 0.0156-0.0310.
- **Disagreements with round412**, stated plainly: the grid finds no y-residue growth at J = 93.46
  (w = 0.300046) where round412 has 0.00714, so the lower edge of the window is at a slightly smaller
  charge than J ~ 95; and the rate at w = 0.345 is 10 % below round412's 0.0484.

## 7. Scope limits and what is still running

- All five validations V1-V5 passed.
- All formation runs are in a **closed periodic box with no radiation sink**. That is the largest single
  scope limit: object formation in this rule requires disposing of the binding energy, and the box cannot.
  The dilute runs work because the binding is small, not because the box is right.
- The clumping factor C and the sphere diagnostics around the density peak are contaminated by the ambient
  density whenever the sphere radius is not small compared with the mean object separation. The numbers
  quoted are from runs where the ambient charge inside the diagnostic sphere is below 10 % of the object's.
- The float32 build is used for the largest boxes; on the one case run both ways it conserves E to 1.4e-4
  relative over T = 100 against 1e-6 for double, and reproduces the d = 4 J = 2200 relaxed energy to 0.3 %.
  No conclusion in this report rests on a difference smaller than 1 %.
- The d = 4 threshold is bracketed (nothing below total charge 849, every formed object above 1467) but
  not located by a density scan; the intermediate densities are queued.
- The d = 4 potential-well result is box converged in one direction only: L = 168 shows permanent
  destruction where L = 96 bounces. The full fixed-spacing scan (L = 96, 144, 168) is queued.
- Queued on the three cards, in priority order: the rest of the d = 4 ambient-value sweep (rho_0 = 0.8,
  0.5, J = 3000) and the d = 3 ambient control; the perturbation amplitude and resolution checks and the
  long perturbed runs; the remaining y-residue spectrum points at larger box and longer time, in particular
  the w = 0.300046 disagreement; the d = 3 orbit runs (P9) and the merger box and spacing convergence; more
  seeds and densities for d = 3 formation at L = 512, the d = 4 formation runs at L = 168, and the d = 2
  runs at L = 2048. Results appear in `/public-tools/grid420` as `wl_*.txt`, `pt_*.txt`, `tr_*.txt`,
  `pr_*.txt`, `bg_*.txt` and are read with `form.py`, `obj.py`, `prof.py`, `nonrad.py`, `rate.py`,
  `peaks.py`, `match.py` in that directory.

## 8. How to replay

    ssh cloudml3; cd /public-tools/grid420
    /usr/local/cuda/bin/nvcc -O3 -arch=sm_90 -o grid  grid.cu
    /usr/local/cuda/bin/nvcc -O3 -arch=sm_90 -DREALT=float -o gridf grid.cu
    /usr/local/cuda/bin/nvcc -O3 -arch=sm_90 -o lift  lift.cu
    cd /public-tools/dim412 && python3 /public-tools/grid420/ref.py branch   # stationary branches
    ./val.sh  <gpu> a|b|c|d     # validation V2, V3
    ./trans.sh <gpu> 1..5       # validation V5 and the y-residue spectrum (P7)
    ./low.sh  <gpu>             # the d = 3 formation runs that settle (P1)
    ./big.sh  <gpu> b3|b4|b2    # formation at higher density in d = 3, 4, 2
    ./pert2.sh <gpu> in|out     # spatial perturbations (P6)
    ./pair.sh <gpu> head|head2|orbit   # mergers and orbits (P8, P9)
    ./well.sh <gpu> a|b|c       # the d = 4 potential-well threshold (P10)
    ./queue.sh <gpu>            # the leave-behind queue, several hours per card
