# The lattice deflects fast bodies by (2GM/b)(1-v^2)/v^2, and a moving packet's active charge falls as 1/gamma

Round 409. Protocol fixed before measurement in protocol.md; the predictions, the controls and the pass/fail windows
were all written down first. Remote working directory in `host`. All numbers below are from the microscopic R372
lattice rule, evolved by the R392 CUDA solver with the dynamics kernels untouched.

## 1. What was asked and what was found

R404 showed the smooth limit of the canonical rule is Nordstrom-type scalar gravity with matter moving in g = rho^2 eta.
R405 showed the gravitational charge of a resting localized object equals its energy. Both of those are also true of
Newtonian gravity and of general relativity. Two places where the three theories separate at leading order were
measured here.

**(a) Velocity dependence of the deflection.** A packet of speed v passing a resting packet of energy M at impact
parameter b is deflected by alpha = (2GM/b)(1-v^2)/v^2 in this model, against (2GM/b)/v^2 for Newton and
(2GM/b)(1+v^2)/v^2 for general relativity. Measured over v = 0.35 to 0.60 at b = 80 and 120 with no fitted parameter:

    alpha_measured / alpha_predicted      mean over four speeds        trend d(ratio)/d(v^2)
      Nordstrom  (1-v^2)                  1.018 +- 0.033  (b=120)           +0.16
                                          1.072 +- 0.045  (b= 80)           +0.03
      Newton     (1)                      0.760 +- 0.096  (b=120)           -0.91
      Einstein   (1+v^2)                  0.582 +- 0.120  (b=120)           -1.14

The pre-registered discriminant Lambda = alpha v^2 b /(2GM) = 1 + c v^2 gives **c = -0.98 (b = 120) and c = -1.24
(b = 80)**, against c = -1 (Nordstrom), 0 (Newton), +1 (general relativity). Both values satisfy the declared
Nordstrom window |c + 1| < 0.35 and exclude the other two by 3 to 6 window widths.
Verdict: **established, Nordstrom-type (1-v^2)**.

**(b) Active charge of a moving source.** The long-range scalar couples to the trace of the stress tensor, so the
active charge of a source in centre-of-mass motion is q(0)sqrt(1-v^2) (R413 sections 3.1/3.2 prove this for any local
Lorentz-invariant two-derivative scalar theory), equivalently the field is the rest-frame field read at the
Lorentz-contracted distance. Measuring the cell-mean field in co-moving rings around a single packet (seed = 0 runs,
in which the field has to build itself from nothing):

    speed v            0.192   0.338   0.454   0.535   0.579
    gamma              1.019   1.062   1.123   1.184   1.227
    transverse ring    1.000   1.001   1.005   1.006   0.969    (predicted 1 for a trace source, gamma if energy sourced)
    longitudinal ring  0.970   0.934   0.879   0.812   0.778    (predicted 1/gamma = .981 .941 .891 .845 .815)

The transverse coefficient is **independent of speed to 0.6 % up to v = 0.54**, where sourcing by total energy would
require a rise of 18 %. The lab-frame charge q(v)/q(0) = (transverse coefficient)/gamma therefore follows sqrt(1-v^2)
to better than 1 % up to v = 0.54 and 3 % at v = 0.58. The longitudinal rings confirm the gamma-contraction of the
equipotentials with a 1-5 % deficit that grows with v. Verdict: **established**.

Circularity control: the initial condition installs the rest-frame field, which is already the predicted answer, so
every ring measurement was repeated with seed = 0, i.e. with no installed field at all. The relaxed field agrees with
the installed one to 6 significant figures at v = 0 and to 1 % at v = 0.54, so the result is not an artefact of the
initial condition.

Both results are deviations *from* a law proved in the continuum (R413), so the quantity of interest is the size of
the lattice deviation. It is <= 2 % (b = 120) to 7 % (b = 80) for the deflection after control subtraction, and
<= 0.6 % for the active charge up to v = 0.54. Neither deviation has been resolved into a lattice-spacing effect:
every run here is at unit spacing, and the spacing scan is the first item of the queued follow-up (section 7).

## 2. Derivation (full version in protocol.md section 2)

dtau = rho sqrt(1-v^2) dt gives L = -m rho sqrt(1-v^2), hence p = m rho gamma v, E = m rho gamma and
dp/dt = -(m/gamma) grad rho. The passive response carries 1/gamma, the inertia carries gamma. With rho = 1 - GM/r and
a straight unperturbed line at impact parameter b,

    Delta p_y = -2GMm/(gamma v b),   alpha = |Delta p_y|/p = 2GM/(gamma^2 v^2 b) = (2GM/b)(1-v^2)/v^2.

v -> 1 gives zero bending, matching R401's null-beam result; v -> 0 gives the Newtonian limit, so the three theories
agree in the slow limit and the test lives entirely in the v^2 term. Because the trace source gives a moving body the
scalar charge of its rest mass while its field is contracted by gamma, the *mutual* impulse in a flyby stays symmetric
and Newton's third law holds; the active/passive asymmetry per unit energy (1/gamma active, 1/gamma^2 passive) is
visible only in the field measurement (b) and in the deflection (a). Following the correction in
round419/math/verify.md, **no internal-speed equivalence-principle violation is claimed or tested here**: for
stationary bound bodies the virial theorem plus scale covariance makes charge and weight both proportional to total
energy, and the 1/gamma deficit applies only to centre-of-mass or unbound motion. Measurement (b) is centre-of-mass
motion of a single bound packet.

## 3. Normalisation, measured not fitted

The source's own static field was measured from the run, in eight radial shells of the cell-mean field (to which the
five-fold carrier contributes exactly zero, since sum_z cos(2 pi z/5) = sum_z sin(2 pi z/5) = 0). Fitting
rho - 1 = -GM/r with the exact shell geometry gives

    GM = 1.7940 (shells r = 130-150 and 210-230);  1.7893 at r = 30-50 (core softening, 0.26 % low)

against the solver's tabulated tail coefficient m0 c0/(4 pi) = 1.7938875 for amplitude 1.0 - agreement to 0.006 %. The
total box energy of that packet is 22.120, so charge/energy = 22.545/22.120 = 1.019, confirming R405's charge = energy
to 2 %. G = 1/(4 pi rho_0^2) with rho_0 = 1 is therefore verified, not assumed, and every prediction below is absolute.

Independent corroboration from R373: its static two-body acceleration gave a*D^2 = 2.270, 2.319, 2.269 at
D = 128, 160, 192 for a packet of measured energy 29.284, against GM = E/(4 pi) = 2.3302, i.e. 2.7 %, 0.5 %, 2.7 %.

Field staticity: over 400 time units the resting source's shell field fell by 1.5-1.9 % and its 2R-ball energy by
2.5 %. That 2 % is carried as a systematic on GM.

## 4. What was run

Solver: R392's core.cu (remote /tmp/core392.ruo2vd4X/s1), patched by build.py into flyby.cu with asserted string
substitutions, in the style of R397's build1.py. Only `init` (two packets, transverse offset, independent amplitudes)
and `measure`/host output (two tracked balls with a two-dimensional iterated centre, transverse momentum density,
radial field shells and co-moving rings) are changed; `step`, `lap` and `rows` are byte-identical to R392, so the
dynamics is unchanged.

Verification: with srcA = 0, movA = 1, b = 0, w0 = 0 the patched binary reproduces the prebuilt R392 binary on the
same arguments (N = 700, K = 0.11420224391326758) to 7e-9 relative on the tracked centroid and to float round-off
elsewhere. **Honest note:** neither the patched nor the unpatched binary reproduces the *archived* R392 file
s1/n700_s1_a12_dt250_v31_3.core, whose tracked centroid is uniformly 0.97 % larger (6.4569 against 6.3944 at t = 20).
Columns 0-81, which is all R392's own check.sh compared, are unaffected by the patch. The archived discrepancy is in
the R392 archive, not introduced here, and was not chased further.

Two bugs were found and fixed before any registered run: new statistics slots 64-95 were never reduced because the
reduction kernel was launched with 64 threads, and the co-moving ring slots were polluted by earlier unconditional
writes in the same slots. Both were found by sanity-checking that the measured shell field reproduced the known tail
coefficient.

Fixed parameters: N = 700, dt = 0.25, R = 20, amplitude 1.0, seed = amp^2 = 1.0, bc = 1 (exterior frozen beyond
r = 334 with a quadratic sponge from r = 309, which removes periodic images entirely - unlike R373, which had to
compare boxes 540 and 660 for image effects), sample period 2. Source at rest at the centre with its static self-field
installed; mover launched at (y = b, w = -200) with carrier K and tracked to w = +200.

Calibration (not part of the registered measurement): the carrier-to-speed map saturates. v = K/sqrt(K^2+k0^2) with
k0 = 0.3498 holds at v <= 0.31 and fails above; at amplitude 1.2, K = 0.202, 0.299, 0.466 gave v = 0.468, 0.531, 0.606
with 2R-ball retention 93 %, 66 %, 42 %. **Amplitude 1.0 is much better behaved** (retention 98 %, 90 %, 62 % at
v = 0.54, 0.59, 0.61) and was adopted; amplitude 0.8 is worse (76 %). The group velocity saturates near 0.61 and the
packet fragments there (the centroid iteration stops converging), so v ~ 0.60 is the honest ceiling for this packet.
This is a real limitation: the sharpest discrimination would be at v -> 1, which this packet cannot reach.

Registered runs completed at the time of writing: 20 flybys (4 speeds x b = 80, 120, 170, plus no-source controls,
mirrored offsets and one box check), 13 single-packet active-charge runs and one source-only normalisation run.

## 5. Controls and convergence

* **C1 no-source.** With the source removed the mover still shows alpha_control = +0.0090, +0.0059, +0.0042, +0.0037 at
  v = 0.349, 0.463, 0.548, 0.600 and b = 120, i.e. 4.4 %, 6.0 %, 6.7 %, 7.2 % of the signal, with the same sign. This
  is the mover drifting toward the box centre because the absorbing shell is not centred on it. It passes the declared
  gate (< 15 %) and is subtracted in the primary numbers; the raw (unsubtracted) Nordstrom ratios are 1.068, 1.042,
  1.084, 1.142 at b = 120 instead of 1.021, 0.979, 1.011, 1.060. Both versions are tabulated in final.json.
* **C2 mirrored offset is vacuous.** y -> -b reproduces the mirrored trajectory to 7e-7 sites: the twisted y step
  composed with z -> -z is an exact symmetry of this setup, so the mirror run carries no independent information. This
  was not anticipated in the protocol and is reported as such.
* **C3 source phase flip** (srcA = -1) and **amplitude 1.2** runs were still running at the time of writing;
  the amplitude 1.2 runs matter most, since they change GM by x1.44 and so test the absolute GM scaling of alpha.
* **Box.** N = 700, w0 = 200 against N = 540, w0 = 140 at v = 0.55, b = 120: the Nordstrom ratio moves 1.011 -> 0.999
  (1.2 %), Newton 0.705 -> 0.697, GR 0.515 -> 0.516. Inside the declared 8 % gate.
* **Time step.** Halving dt from 0.25 to 0.125 at v = 0.55, b = 120 changes the raw deflection from alpha = 0.063490
  to 0.063480, i.e. 1.6e-4 relative, against a declared gate of 5 %. Passed with four orders of margin. (No dt = 0.125
  no-source control exists yet, so this is the raw-alpha comparison; more dt = 0.125 points are queued.)
* **Impact parameter.** b = 170 with w0 = 200 fails the geometry requirement that the fitting window start beyond the
  impact parameter (window starts at |w| = 140 < 170); its ratios (1.21-1.31) are biased high and it is excluded from
  the fits by that objective rule. b = 80 and b = 120 both satisfy it and agree within 5 %.
* **Retention.** 2R-ball energy retention at the end of the flyby: 0.90-0.98 at v <= 0.55, 0.78 at v = 0.60. Total box
  energy drift <= 1.2 %. The centroid iteration converged (< 24 iterations) in every run used.
* **Predictor.** The three theories are integrated numerically rather than compared to the linearised formula, using
  the *measured* source trajectory as input so that the (large) recoil comes from the data: the source moves 45, 24,
  15 and 13 sites transversely at v = 0.349...0.600 with b = 120, up to 37 % of b. Halving the predictor time step
  from 0.1 to 0.025 changes the predicted angles by < 2e-5 relative.
* **Momentum bookkeeping.** The transverse momentum of mover and source sum to zero to 2-17 % of their individual
  magnitudes (|Delta p| = 0.51-1.72 in model units), i.e. Newton's third law holds for the integrated impulse, as the
  derivation requires.

## 6. Scope limits and what is not shown

* Speeds above 0.61 are not reachable with this packet, so the regime where Nordstrom and general relativity differ
  most (v -> 1) is untested for massive packets. R401 covers the null limit.
* All runs are at unit lattice spacing. The residual 2-7 % excess deflection over the point-particle Nordstrom
  prediction is therefore **not** attributed to anything: it could be lattice spacing, the finite physical size of the
  packet, the energy-weighted ball centroid, or the control subtraction. A spacing scan at fixed physical geometry
  (compose R393's build.py rescaling with this round's patch) is the decisive next test and has not been done.
* The deflection angle is a slope difference over matched outer windows |w| in [140, 200], not an asymptotic angle;
  the identical fit is applied to the predicted trajectories, so the comparison is consistent, but Lambda itself is
  window-defined, which is why its intercept is 0.90 at b = 120 and 1.07 at b = 80 rather than exactly 1.
* The two packets have equal mass, so this is a two-body problem, not a test-particle problem. The recoil is handled
  by feeding the measured source trajectory to the predictor; it is not independently verified that this is correct
  to better than the quoted few per cent.
* Measurement (b) uses the cell-mean field as a proxy for rho - 1. They agree to first order about X = 1 (R404) but
  are not identical.
* The charge-versus-energy series requested by the coordinator (bound packet = full energy; two counter-propagating
  packets < full energy; radiation = 0) is established here only at leading order, by linearity of the far field from
  the single-packet measurement. No explicit two-packet counter-propagating run was made.
* The finite-frequency bending correction noted in round419 (bending falling as omega^-2 for short-wavelength packets)
  is not probed: the mover here is a massive packet, not a ray.

## 7. Queued work (running on cloudml2 GPUs 0, 2, 3, 4)

310 further jobs, roughly 8.4 GPU-hours per card, in qt_0..3, then qt2_0..3, then qt3_0..3, driven by super.sh -> runq.sh:
impact parameters 50-240 at each speed for the 1/b extrapolation; nine more speeds (K = 0.0713, 0.09, 0.16, 0.22, 0.29,
0.38, 0.42) to lengthen the lever arm in v^2; no-source controls at every impact parameter; dt = 0.125 at every speed
and at two impact parameters; N = 540 and N = 600 box checks at every speed; amplitude 1.2 repeats, which change GM by
x1.44 and test the absolute GM scaling; source phase flips; longer flights with w0 = 250 at every speed (a longer lever arm for the asymptote fit); and longer (T = 800)
single-packet runs with seed = 1 and seed = 0 for the active charge. Results land as fly_*.dat / solo_*.dat in the
remote directory; re-run `python3 final.py` and `python3 kappa.py` there to regenerate the tables.

The first item not yet queued, and the most important one, is the lattice-spacing scan.

## 8. Replay

On the compute host, in the directory named in `host`:

    python3 build.py                                   # regenerates flyby.cu from R392's core.cu
    /usr/local/cuda/bin/nvcc -arch=native -O3 flyby.cu -o flyby
    bash runq.sh <gpu> <queuefile>                     # queue files qf_*, qt_*, qt2_*
    python3 final.py                                   # deflection table + fits  -> final.json
    python3 kappa.py                                   # active-charge table      -> kappa.json
    python3 score.py solo                               # raw per-run reduction

Column layout of the .dat files is documented at the top of score.py. Local copies of the reduced tables are
final.json and kappa.json; the raw .dat files (5-20 MB each) stay on the host.
