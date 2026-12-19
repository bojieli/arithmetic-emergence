# Round 410: does matter form by itself from disordered initial conditions?

Lane: round410/formation. Protocol and its 2026-12-15 amendment: protocol.md (predictions P0-P5 were
fixed before any production run; the amendment states exactly which later additions are post hoc).
Remote working dirs: see `host` (cloudml2:/tmp/r410, cloudml3:/public-tools/r410). All result files
are copied into res/ here; nothing of record lives only on a cloud box.

## Question

Under the revised counter rule of round406 -- which has an exact continuous counter-rotation symmetry
and hence a conserved charge -- do localized charged objects form by themselves from disordered
(random-phase) initial data, and are the objects that form the rotating bound solutions that round406
computed? The pinned ("Jeans swindle", uniform k=0 momentum held at zero) and free background variants
separate genuine clumping from an artifact of holding the background fixed; the "noattr" control
(local cell mean of the acceleration removed, which deletes the massless attractive field and keeps
every other interaction) gives the false-positive rate.

## Verdict in one paragraph

Clumping is **established** for the revised rule with a pinned background, at two resolutions, three
densities and three or more seeds, and the linear growth rate matches the **absolute, unfitted**
Jeans prediction built from G = 1/(4*pi*rho_0^2) to a few percent. Objects form, persist for the whole
run, conserve charge exactly, and carry the predicted parameter-free 1/r tail in the squared amplitude.
Three results are negative or qualified, and they matter: (i) with a **free** background no clumping
is seen at all, because the homogeneous dilaton collapses first, on exactly the timescale predicted by
P0 -- so the pin is not a cosmetic idealization but the only way this lane can study clumping at all;
(ii) the **noattr** control is not a null -- at low velocity dispersion it also makes long-lived lumps,
through a non-gravitational contact instability, so P4 is refuted as stated and "formation" at
sigma_v <= 0.05 cannot be attributed to gravity; (iii) the objects that form are **not** the round406
rotating branch -- they carry 10 to 50 times its charge, and where the comparison is clean they lie
above the branch in frequency at given charge. The lane answers "yes, matter forms" and "no, it is not
the round406 ball".

## What was run

form.py (CuPy RawKernel, double precision, 4th-order Laplacian, kick-drift-kick leapfrog) on 8 GPUs
(cloudml2 5,6,7 and cloudml3 0,1,5,6,7). Configurations: `revpin` (revised rule, pinned background),
`revfree` (revised rule, free background), `origpin` (original rule, pinned), `fzpin` (= noattr:
revised rule, pinned, local cell mean of the acceleration removed). Stages, all in res/:

| stage | what | boxes | status |
|---|---|---|---|
| g1 (s1) | baseline, 4 configs x 3 seeds | N=128, T=1500 | 18/18 done (5 re-run by this agent; see below) |
| s2 | main grid rho0 x sigma_v x config x 3 seeds | N=128, T=3000 | 117/117 done |
| c2, c3, s7 | cold initial data for linear growth rates | N=128 and N=256, T=600-1500 | 24/24 done |
| e6 | longer runs | N=128, T=4000 | 48/48 done |
| b4 (s4) | big box | N=256, T=8000 | 26/36 done, 10 still running |
| s5 (r5, y5) | dx=1 resolution and 125-component | N=128/256 | 30/30 done |
| q8 | 456-job queue: N=384 boxes, dx=1, T=10000-30000, 125-component, many seeds | all | 3 done, 453 queued, 8 x ~12 h |

Housekeeping found on arrival. (a) The five stage-s1 jobs on slots 0 and 3 had never executed: the
previous agent launched `runq.py` there without arguments and it died immediately on `IndexError`.
They were re-run unchanged and all 18 g1 jobs are now complete. (b) The 456-job q8 queue had not
started. Its per-GPU waiters from the previous agent's chain.sh were in fact alive (an earlier check
of mine reported them dead; that check's shell quoting was wrong and the conclusion was mistaken), and
on cloudml3 GPUs 6 and 7 they had already fired. The duplicate detached drivers this agent had added
in the meantime were therefore removed, leaving exactly one q8 runner per GPU, which is what is in
place now. (c) An N=384 smoke test was run first to confirm the largest queued jobs fit in memory
(66 GB of 143 GB, alone on a card, which is how the chain runs them). No process started by anyone
else was touched; the only processes killed were the duplicate drivers this agent itself started.

## Validation (all of it passed before production numbers are quoted)

1. **Rule implementation.** form.py's force and energy agree with a transcription of
   round406/lift/evolve.cpp to machine precision, for both rules: max relative force difference
   1.34e-15, max relative energy difference 2.86e-15 (forcecheck.py).
2. **Sector closure.** The 25-component model and the 125-component model started from y-uniform data
   agree to 8.4e-16 in C2s and 5.3e-16 in energy, and the y-variance stays at 1.9e-33. With a 1e-3
   y-noise added, agreement is 8.2e-5 and the y-variance stays at 2.9e-8. The sector is exactly closed.
3. **The round406 solutions placed in the production box stay put.** b=1.0: T=1000, peak position drift
   0.00 grid units, dE/E = 6.7e-5, dN2/N2 = 3.5e-11, J40 = 37.90 against the exact N = 38.396.
   b=1.2: dE/E = 6.4e-5, dN2/N2 = 3.3e-11, J40 = 44.37 against 44.477.
   Measured omega/m = 0.9515 +- 0.0015 (b=1.0) and 0.9299 +- 0.0019 (b=1.2), against the
   **pre-registered** round406 values 0.9494 and 0.9271: agreement to 0.2 and 0.3 percent.
   Whole-object binding E/(m*N) = 0.98736 and 0.98143, i.e. 1.26 and 1.86 percent below the free
   threshold, inside the 1.6-2.2 percent band quoted for the branch (which spans b = 1.2-1.5).
4. **Time step and grid.** Same seed, N=128, rho0=1e-4, sigma_v=0.15, T=1500: C2s(end) = 8.672, 8.615,
   8.620 at dt = 0.4, 0.2, 0.1. The baseline dt=0.4 is converged to 0.7 percent, dt=0.2 to 0.06 percent.
   Energy drift falls as dt^2 (2.5e-4, 6.0e-5, 1.5e-5); charge is conserved to 1.5e-12 throughout.
   dx=1 against dx=2 at T=1500, same seed: origpin C2s 4.042 vs 4.243, F40 0.232 vs 0.198, dSc -0.638
   vs -0.706 -- 5 to 17 percent, which is the honest resolution uncertainty on late-time aggregates in
   a chaotic nonlinear system, not on the linear growth rates. The dx=1 revpin runs are still going;
   16 more are in the q8 queue.
5. **Determinism.** Jobs repeated across stages reproduce bit-for-bit (g1_orig_pin_s1 and
   r5_dx2_origpin_s1 agree in every digit of every aggregate).
6. **The noattr control really does remove the massless sector.** In the free + noattr runs
   (g1_rev_fz_s1, s3) the mean amplitude Y0 stays at exactly 1.0000 for the whole run, while every
   free run without the freeze collapses (next section). The massless Bose entropy in noattr runs
   changes by 1e-25 nats, i.e. not at all.

## P0, the free background: confirmed, and it dominates the free runs

P0 predicted, before any run, that a periodic box with matter has no static homogeneous state and that
Y0(t) = 1 - rho_0 t^2/2, reaching zero at t = sqrt(2/rho_0), with no free parameter. Measured first
zero crossing against prediction: rho_0 = 4e-4, 70.5-78.2 against 70.7; rho_0 = 1e-4, 148.6-154.9
against 141.4; rho_0 = 2.5e-5, 287.0-290.3 against 282.8. Maximum deviation of Y0 from the parabola,
over the range where the parabola exceeds 0.2, is below 0.02 for sigma_v <= 0.15. The agreement is 0.3
to 9 percent with no fit, the excess being pressure support.

The consequence is the main structural result of the lane: **with a free background nothing clumps.**
Across all 36 revfree grid points, C2s stays at 1.07-1.59, the charge fraction in lumps is 0.000, and
the spatial charge entropy does not fall (dSc = -0.03 to +0.23). The background reaches zero amplitude
before the Jeans instability has time to act, because both happen on the same timescale -- which is
what P0 said would happen. So this lane cannot test clumping with a free background, and every
positive result below is conditional on the Jeans swindle. That is an honest limitation, not a
technicality: in this model the homogeneous state is not a legitimate background to perturb around.

## P1, the growth rate: matches an absolute prediction

Measured from the charge-density power in shells 1-8 during the linear window, on **cold** initial
data (c2, c3), against gamma_pred(k, rho_0) exactly as written in P1 -- 4*pi*G = 1 from
G = 1/(4*pi*rho_0^2), no screening term (the attractive mode is exactly massless at every spacing,
R413 2.4), contact term c = 0, nothing fitted.

| rho_0 | config | shells with gamma_pred > 0.3 sqrt(rho_0), shell <= 5 | mean(measured/predicted - 1) | rms |
|---|---|---|---|---|
| 2.5e-5 | revpin | 12 | +0.055 | 0.128 |
| 2.5e-5 | origpin | 12 | +0.012 | 0.077 |
| 1e-4 | revpin | 13 | +0.031 | 0.039 |
| 1e-4 | origpin | 13 | +0.009 | 0.029 |
| 4e-4 | revpin | 15 | +0.097 | 0.248 |
| 4e-4 | origpin | 10 | +0.119 | 0.326 |
| 1e-4 | **noattr** | 4 | **-0.959** | 0.959 |
| 4e-4 | **noattr** | 13 | **-0.889** | 0.890 |

Shell by shell at rho_0 = 1e-4, revpin: measured/predicted = 1.063, 1.020, 1.013, 1.017, 1.035 for
k = 0.0123 to 0.0614. The cutoff behaviour is also right: at rho_0 = 4e-4 the prediction has
k_Jq = (4 m^2 rho_0)^(1/4) = 0.0905 and the measured rate collapses to 0.26-0.28 of prediction at
k = 0.086 and 0.098, i.e. just above it. The noattr control, which removes only the massless field,
grows at 4 to 11 percent of the predicted rate: the growth is the massless field's doing.

Two notes on honesty here. First, the original and revised rules give the same linear rate to within
seed scatter, as they must -- the revision changes the counter sector, not the massless one -- so this
test validates the gravity, not the revision. Second, the R419 correction (no thermal discount: the
full energy density is the source) was checked rather than assumed. In the cold runs where the rates
were measured, the measured energy density is rho_E/rho_0 = 0.998-1.000, so the correction moves the
comparison from +0.0408 to +0.0414 (revpin) and +0.0122 to +0.0127 (origpin) -- immaterial. In the
sigma_v > 0 gas runs rho_E/rho_0 is 0.95 to 1.12, tracking 1 + 1.5 sigma_v^2 as the protocol estimated,
so using the full energy density would raise gamma_pred by up to 6 percent at sigma_v = 0.3; that is
inside the seed scatter and no gas-run rate is quoted above.

## P2, formation under the revised rule: established, with the pin caveat

Late-time aggregates, main grid s2 (N=128, T=3000) and e6 (N=128, T=4000), 3 seeds each.
F40 = charge fraction inside radius 40 of detected lumps; dSc = change in the spatial entropy of
coarse-grained charge (32-cubes, <= 0 by construction); N2/N2_0 = charge conservation.

| rho_0 | sigma_v | config | C2s | F40 | dSc | N2/N2_0 |
|---|---|---|---|---|---|---|
| 1e-4 | 0.15 | revpin | 13.35 +- 0.21 | 0.423 | -1.348 +- 0.032 | 1.000 |
| 1e-4 | 0.15 | origpin | 3.37 +- 0.02 | 0.058 | -0.533 +- 0.011 | 0.547 |
| 1e-4 | 0.15 | noattr | 1.40 +- 0.00 | 0.004 | -0.017 +- 0.005 | 1.000 |
| 1e-4 | 0.15 | revfree | 1.24 +- 0.02 | 0.000 | +0.018 +- 0.013 | 1.000 |
| 1e-4 | 0.05 | revpin | 16.58 +- 0.33 | 0.460 | -1.415 +- 0.032 | 1.000 |
| 1e-4 | 0.05 | noattr | 9.39 +- 0.87 | 0.479 | -0.574 +- 0.090 | 1.000 |
| 4e-4 | 0.15 | revpin | 5.17 +- 0.31 | 0.496 | -1.061 +- 0.036 | 1.000 |
| 4e-4 | 0.15 | noattr | 3.34 +- 0.20 | 0.798 | -0.312 +- 0.008 | 1.000 |
| 2.5e-5 | 0.05 | revpin | 42.79 +- 1.94 | 0.501 | -1.397 +- 0.116 | 1.000 |
| 2.5e-5 | 0.05 | noattr | 2.35 +- 0.05 | 0.135 | -0.134 +- 0.031 | 1.000 |
| 1e-4 | 0.3 | revpin | 2.56 +- 0.10 (s2) | 0.125 | -0.395 +- 0.011 | 1.000 |
| 1e-4 | 0.3 | noattr | 1.09 +- 0.00 (s2) | 0.000 | -0.002 +- 0.003 | 1.000 |

Charge conservation under the revised rule is exact to integrator accuracy in every run: N2/N2_0 =
1.000000 to 11 digits at T=1000 and to 7 digits at T=8000, with N1 staying at 1e-8 of N2. This is the
imposed symmetry doing its work, not a measurement of anything emergent.

Box dependence. At rho_0 = 1e-4, sigma_v = 0.15 the charge fraction in lumps is 0.423 at N=128 (L=256)
and 0.430 at N=256 (L=512) -- box-independent to 2 percent. The *number* of lumps is not: 1.0 at N=128
and 21.3 at N=256, and the charge per lump correspondingly drops from J40 ~ 1700 to ~700. So at N=128
a single object absorbs essentially all the available charge and its mass is set by the box. Every
statement about lump *mass* below is therefore quoted from the N=256 runs, and the N=384 jobs in the
queue will test it again.

Persistence. The pre-registered detector (association radius 24 between analysis times) fragments the
tracks of the large revpin objects, because the smoothed-peak position of an object much larger than
the 24-unit radius jitters by more than that between samples 50-100 time units apart. At
rho_0 = 2.5e-5, sigma_v = 0.05 the pre-registered criterion is met unchanged: 1 to 3 tracks per run
lasting 3800-3900 of 4000 time units. Elsewhere it is met only after widening the radius to 60, which
is a **post-hoc change** and is flagged as such: with radius 60, N=128 runs give one track lasting
3900 of 4000 and N=256 runs give 39-44 tracks lasting 7000-7200 of 7200-7900, about 420 rotations.
Independently of any tracker, the fraction of analysis times after first detection at which at least
one lump is present is 1.000 in every revpin run, and 0.899-0.987 in origpin runs.

Entropy compatibility (the pre-registered test of whether formation is consistent with increasing
entropy): at rho_0 = 1e-4, sigma_v = 0.15, revpin, the spatial charge entropy falls by 1.25-1.35 while
the Bose entropy of the massless modes rises by 2.8e3 to 3.2e3 nats and the total mode entropy by
1.3e4 to 1.4e4 nats, with 10-12 percent of the total energy ending up in the massless field. In the
noattr control the massless entropy changes by 1e-25 and the charge entropy barely moves. Clumping is
paid for in massless radiation, as predicted.

## P3, the original rule: confirmed negative

The original rule has no exact charge, and it shows. N2/N2_0 at the end of the run: 0.25-0.26 (free,
T=1500), 0.70-0.72 (pinned, T=1500), 0.24-0.56 (pinned, T=4000), with N1 going negative at 6-8 percent
of N2 -- charge leaks from pair 2 into pair 1 and into neutral radiation. Total energy is conserved to
2e-3 throughout, so this is genuine charge non-conservation, not integrator error. Lumps do form,
transiently: F40 peaks and then decays, and the end-of-run F25 is 0.000 in 11 of 19 pinned runs at
rho_0 >= 1e-4. At rho_0 = 2.5e-5 the leakage almost stops (N2/N2_0 = 0.9956), so the effect is
amplitude-driven.

## P4, the noattr control: refuted as stated

P4 predicted no growth of clumping in the noattr control. That is right at sigma_v >= 0.15 and
rho_0 <= 1e-4 (C2s 1.40, F40 0.004, dSc -0.017, 7-100 times smaller than revpin) but **wrong** at low
velocity dispersion: at rho_0 = 1e-4, sigma_v = 0.05 the control reaches F40 = 0.479 against revpin's
0.460, with 7-11 long-lived tracks per run by the *pre-registered* criterion, and at
rho_0 = 4e-4, sigma_v = 0.15 it reaches F40 = 0.798 against 0.496. The linear growth-rate test shows
why this is not gravity: in the same runs the low-k growth rate is 4-11 percent of the Jeans
prediction. What the control is doing is a contact/modulational instability of the nearly cold pair-2
condensate at high k, which thermal pressure kills by sigma_v = 0.3 (F40 = 0.000). The consequence for
the lane's decision criterion ("F at least 5x the noattr control") is that it is satisfied at
sigma_v >= 0.15 with rho_0 <= 1e-4 (factor 7-100) and **fails** at sigma_v = 0.05 and at
rho_0 = 4e-4. Formation at low dispersion is real but is not attributable to the massless field.

## P5, the 125-component model: not yet decided

Lumps of J40 = 1473-2134 form in the 125-component runs, far past the b >= 1.6 (J >= 54) threshold at
which round406 found a y-dependent instability with rate 0.015-0.04. Seeded with 1e-3 y-noise, the
y-variance grows from about 1.4e-8 to 2.1e-5 over T=3000, an amplitude growth rate near 0.0012, which
is 12 to 33 times slower than round406's rate, and the objects do not break: C2s is 12.158 with
y-noise against 12.161 without it, and the lump count and charge are unchanged. With y-noise set to
zero the y-variance stays at 1e-33, confirming closure again. Either the instability is much weaker in
this regime or T=3000 is too short; 80 more 125-component runs at T=4000 are queued.

## Are the objects that form the round406 rotating solutions? No.

This is the question the lane was set, and it needed work beyond the pre-registered comparison,
because P2 listed three branch points at charge J = 38.40, 44.48, 51.58 while the objects that
actually form carry 10 to 50 times that. Two things were built (both flagged post hoc in the protocol
amendment, B1 and B3):

**The branch, extended.** branchx.py continues the same boundary-value problem as
round406/lift/solve.py, reparameterised by the rotation frequency and seeded from round406's own
stored solution, from N = 44.5 out to N = 1431. It reproduces round406's tabulated points exactly
where they overlap (N = 44.48 -> omega/m = 0.9271; N = 51.58 -> 0.8861; both to 4 decimals), which is
the check that it is the same branch.

| N | 44.5 | 67 | 102 | 118 | 182 | 281 | 499 | 816 | 1431 |
|---|---|---|---|---|---|---|---|---|---|
| omega/m | 0.9271 | 0.8007 | 0.7044 | 0.6755 | 0.5986 | 0.5312 | 0.4542 | 0.3965 | 0.3387 |
| binding 1-E/(mN) | 0.022 | 0.062 | 0.127 | 0.152 | 0.228 | 0.302 | 0.394 | 0.465 | 0.538 |
| rms radius | 15.7 | 9.6 | 9.6 | 9.9 | 11.2 | 13.2 | 17.1 | 21.8 | 29.3 |

**The frequency estimator, calibrated.** omega_c = (G*n2)/(G*rho2) was only validated at N = 38 and 44.
Branch solutions of known frequency were put in the production box and passed through the production
detector (calib3.py; form.py's ball initial condition had to be given one relaxation iteration instead
of twelve, because for the deep solutions that fixed-point iteration diverges and inflates the initial
energy forty-fold -- the corrected initial energy is within 1-5 percent of the solver's own E):

| true N | 38.4 | 68.0 | 104.0 | 181.6 | 357.4 | 815.7 |
|---|---|---|---|---|---|---|
| true omega/m | 0.9494 | 0.7972 | 0.6998 | 0.5987 | 0.4977 | 0.3966 |
| measured omega/(m Y0) | 0.9525 | 0.8029 | 0.7080 | 0.6100 | 0.5157 | 0.4258 |
| bias | +0.33% | +0.71% | +1.18% | +1.88% | +3.63% | +7.37% |

The bias is small and, importantly, always **positive**: the detector never under-reports the
frequency of a coherent rotor.

**The comparison.** Lumps from all revised-rule pinned runs, last 25 percent of each run, charge taken
as J40 minus the uniform background inside radius 40, frequency as omega_c/(m Y0):

| charge bin | n | median charge | measured omega/(m Y0) | branch omega/m at that charge | ratio |
|---|---|---|---|---|---|
| 30-50 | 12 | 42.4 | 0.916 | 0.927 | 0.99 |
| 50-80 | 26 | 68.9 | 0.880 | 0.794 | 1.11 |
| 80-150 | 109 | 117.7 | 0.829 | 0.676 | 1.23 |
| 150-300 | 152 | 214.4 | 0.702 | 0.572 | 1.23 |
| 300-600 | 979 | 490.6 | 0.354 | 0.456 | 0.78 |
| 600-1200 | 298 | 673.1 | 0.359 | 0.418 | 0.86 |
| >1200 | 628 | 1515.9 | 0.379 | 0.339 | 1.12 |

Reading it with the calibration in hand: at the lightest charges, where the branch itself was
computed, the formed objects sit on it (ratio 0.99 at N = 42). From N = 69 to 214 they rotate 11 to
23 percent **faster** than the branch at the same charge, far outside the 0.7-1.9 percent estimator
bias: they are less bound than the ground-state rotating solution. From N = 300 to 1200 they rotate 14
to 22 percent **slower** than the branch -- which a coherent ground-state rotor cannot do, and which
the estimator bias cannot produce because that bias is positive. The only consistent reading is that
those objects are not coherent rotors at all: part of their pair-2 amplitude is not co-rotating, so
the charge-weighted mean rotation rate falls below the coherent value. Either way the answer is the
same: **the objects that form are not the round406 rotating balls.** They are heavier, less coherent,
and in the calibrated range less bound.

The 1.6-2.2 percent binding of the round406 branch was reproduced, but only for the round406 solutions
themselves placed in the box (1.26 percent at b=1.0, 1.86 percent at b=1.2), not for anything that
formed by itself. Whole-object binding could not be measured for formed objects, because the lump
detector's radius-25 energy is not a binding measure (on the validated ball it gives E25/(m*J25) = 0.50
against the true 0.987; the radius-25 aperture truncates the total-derivative term that form.py adds
back to the energy density). Binding for formed objects is instead constrained by the tail below.

## The 1/r tail in the squared amplitude: confirmed, and absent in the control

New parameter-free prediction received mid-lane (protocol amendment A3): an object of energy E carries
delta<X^2>(r) = -E/(2 pi r), equivalently (delta<X^2>)_k = -2 e_k/k^2 with the measured energy density
as source. Fitted as A/r + c over [r0, 3 r0], the prediction is that 2*pi*|A| equals the energy
enclosed within r0, for any r0 outside the object. Nothing is fitted but A and the additive constant,
which exists only because the box is periodic.

Validation on the round406 b=1.0 ball, whose energy 15.756 is known independently:

| r0 | 30 | 40 | 60 | 80 | 100 | 120 |
|---|---|---|---|---|---|---|
| E enclosed | 14.60 | 15.38 | 15.52 | 15.40 | 15.17 | 14.82 |
| 2 pi \|A\| | 15.20 | 15.32 | 15.00 | 14.70 | 14.44 | 14.06 |
| ratio | 1.041 | 0.996 | 0.967 | 0.954 | 0.951 | 0.949 |

and at field level, with no aperture and no fit at all, the measured delta<X^2> equals 0.9962 times the
predicted field with correlation 1.0000 over 99.5 percent of the box.

On a formed object (revised rule, rho_0 = 2.5e-5, N=256, T=5000, the sparsest box, where one object
dominates) the ratio is 0.900, 1.267, 1.403, 1.051, 0.842 at r0 = 30, 40, 60, 80, 100: it brackets 1
and is within 5 percent at r0 = 80, which is where the object's own charge profile has fallen to 8
times the background. The formed object carries the predicted tail. Below r0 = 30 the fit window lies
inside the object and the ratio falls away, as it must. In the crowded box (rho_0 = 1e-4, about 20
objects) the ratio is 0.95 at r0 = 60 and then falls as the enclosed energy starts counting
neighbouring objects whose tails are not in the fit, which is what it should do.

In the **noattr control**, where the massless field is deleted and everything else is kept, there is no
tail: the ratio is 0.000-0.004 at every radius from 20 to 120, around an object with 47-61 units of
enclosed energy, and the field-level correlation with the prediction is -0.17. This is the cleanest
control in the lane.

One number does not come out right and is reported as open: the field-level slope around formed
objects is 0.75 (sparse box) and 0.60 (crowded box) rather than 1, while the shape correlation is
0.994 and 0.988. The far field has the right form everywhere and the right coefficient around an
isolated object, but is weaker than the total measured energy density would source when integrated
over the whole volume. See the scope section for the candidates; none was tested.

## The R419 correction, tested rather than assumed

The correction says internal kinetic energy of a bound body gravitates in full, so the source is the
full energy density with no thermal discount, while genuinely unbound motion shows a deficit. Two
places in this lane bear on it.

For the growth rates it makes no difference, because they were measured on cold data where
rho_E/rho_0 = 0.998-1.000 (the comparison moves from +4.08 to +4.14 percent).

For the free-background collapse it can be tested, because P0 and R405 both say the mean amplitude
falls as -E t^2/(2 L^3), i.e. the source is the full energy density, while P1's cold form uses
rho_0 = m*nbar. Measured first zero crossing divided by sqrt(2/rho):

| rho_0 | sigma_v | n | measured | / sqrt(2/rho_0) | / sqrt(2/rho_E) |
|---|---|---|---|---|---|
| 2.5e-5 | 0.05 | 6 | 287.9 | 1.018 | 1.017 |
| 2.5e-5 | 0.15 | 5 | 287.5 | 1.017 | 1.026 |
| 2.5e-5 | 0.3 | 3 | 308.7 | 1.091 | 1.156 |
| 1e-4 | 0.05 | 6 | 151.6 | 1.072 | 1.061 |
| 1e-4 | 0.15 | 11 | 148.5 | 1.050 | 1.062 |
| 1e-4 | 0.3 | 3 | 154.9 | 1.095 | 1.159 |
| 4e-4 | 0.05 | 3 | 77.1 | 1.091 | 1.121 |
| 4e-4 | 0.15 | 8 | 75.3 | 1.065 | 1.070 |
| 4e-4 | 0.3 | 3 | 70.6 | 0.998 | 1.053 |

The cold rest-mass source gives a flat +5 to +9 percent offset with no trend in sigma_v; the full
energy density gives a systematic drift with sigma_v (1.02 to 1.16 at rho_0 = 2.5e-5). That is what
the correction's own caveat predicts: these are free-streaming wave quanta, i.e. genuinely unbound
motion, which is the case that does show the deficit. The measurement is suggestive rather than
decisive, because the thermal pressure that is being discounted also slows the collapse directly, and
the two effects are not separated here. The flat +5 to +9 percent offset in both columns is pressure
support, not a failure of the coupling.

## Resolution: the decision criterion at two resolutions

Matched box (L=256), matched seeds, T=1500, rho_0 = 1e-4, sigma_v = 0.15, 3 seeds each:

| config | dx | C2s | F40 | dSc32 |
|---|---|---|---|---|
| revpin | 2 | 8.25 +- 0.26 | 0.350 +- 0.052 | -1.053 +- 0.040 |
| revpin | 1 | 8.94 +- 0.22 | 0.378 +- 0.070 | -1.072 +- 0.019 |
| origpin | 2 | 4.00 +- 0.17 | 0.173 +- 0.019 | -0.679 +- 0.019 |
| origpin | 1 | 3.92 +- 0.09 | 0.153 +- 0.058 | -0.650 +- 0.008 |
| noattr | 2 | 1.45 +- 0.06 | 0.016 +- 0.023 | -0.025 +- 0.009 |
| noattr | 1 | 1.43 +- 0.02 | 0.024 +- 0.017 | -0.012 +- 0.004 |

C2s changes by 8 percent between dx=2 and dx=1 for revpin, F40 by 8 percent, dSc by 2 percent -- all
within seed scatter for the latter two. The ratio F40(revpin)/F40(noattr) is 22 at dx=2 and 16 at
dx=1, both far above the pre-registered threshold of 5. **The decision criterion for "formation
established" is met at both resolutions**, at rho_0 <= 1e-4 with sigma_v >= 0.15, with three seeds and
long-lived objects.

## Scope, limits and things this lane did not settle

- **Everything positive is conditional on the pin.** With a free background the homogeneous amplitude
  collapses before clumping can happen (P0, confirmed to 0.3-9 percent with no fit). The pin is the
  standard Jeans swindle, and it is not a local rule. This lane therefore shows that the model's
  gravity clumps matter *as a linear-response statement*, not that a realistic cosmology in this model
  produces objects. Whether a genuinely expanding or otherwise stabilized background exists in this
  model is not addressed here and is the obvious next lane.
- **The noattr control is not a null at low velocity dispersion**, so "formation" at
  sigma_v <= 0.05, and at rho_0 = 4e-4, is partly or wholly a contact instability, not gravity. The
  clean gravitational regime in this lane is sigma_v >= 0.15 with rho_0 <= 1e-4.
- **Lump masses at N=128 are box-limited** (one object takes 42 percent of the box charge). Masses are
  quoted from N=256; N=384 runs are queued.
- **The omega_c estimator is calibrated up to charge 816** (bias +0.3 to +7.4 percent, always
  positive). That is enough to cover every charge bin quoted, but the bias grows with charge and the
  calibration at N=816 is itself degraded by a 5 percent error in the initial condition, so the
  heaviest bin carries the least weight.
- **The 1/r tail amplitude around formed objects is below prediction and that is not explained.**
  The method is validated to better than 1 percent on an object of known energy and the control shows
  no tail at all, so the qualitative conclusion is safe; the amplitude deficit is a real open number.
  Candidate causes, none tested here: the unbound-radiation fraction, which per R419 does not
  gravitate, is 10-12 percent of the total energy in the massless field alone; the mean squared
  amplitude has drifted to 1.125 so the linearisation delta<X^2> = 2 phi is only approximate; and the
  field is time-dependent, so the static Poisson relation is itself an approximation.
- **P5 is undecided.** The y-dependent instability of round406 grows 12-33 times more slowly than its
  quoted rate and does not break the objects within T=3000.
- Nothing here is quantum. Charge conservation under the revised rule is imposed by construction, not
  emergent, and is reported only as a check that the integrator respects it.

## What is queued and where results will appear

Each of the 8 GPUs (cloudml2 5,6,7; cloudml3 0,1,5,6,7) runs the remaining s4/s5/e6 jobs and then,
through a waiting driver already in place, 57 jobs from jobs_q8_<slot>.txt. Per slot that is roughly
12 hours: 2 x N=384 (L=768) boxes at T=6000, 6 x dx=1 at T=4000, 10 x N=256 at T=10000, 25 x N=128 at
T=4000 with fresh seeds, 10 x 125-component at T=4000, and 4 x N=256 at T=30000 for lifetimes. Results
land in <remote>/runs as `<name>.full.jsonl`, `.light.jsonl`, `.args.json`, `.done`; fetch.sh (tar over
ssh, not scp globbing) pulls them into res/ here. The analysis scripts that produced every number
above are analyze.py, growth.py, table.py, track.py, ana2.py, ana3.py, rhoE.py, cmp_branch.py,
branchx.py, branchsave.py, calib3.py, tail.py, figs3.py; run them with res/ in the working directory.

## How to replay

    # on cloudml2 (has numpy/scipy/cupy; PYTHONPATH=/tmp/r410/py for cupy)
    cd /tmp/r410/ana
    python3 ana2.py val jeans ent conv free orig y5   # every table in this report
    python3 ana3.py                                   # lump spectroscopy
    python3 rhoE.py                                   # the R419 no-thermal-discount check
    python3 branchx.py sol1.2.npz                     # extend the R406 branch (CPU, ~10 min)
    python3 cmp_branch.py                             # lumps against the branch
    python3 figs3.py                                  # fig/r410_main.png
    # the 1/r tail (needs a GPU):
    cd /tmp/r410 && PYTHONPATH=py R410PY=py CUDA_VISIBLE_DEVICES=<n> python3 tail.py \
      --ic ball:sol1.0.npz --N 256 --dx 2 --pin 1 --T 200 --rho0 1e-4 --tailR 40 160 --out tl/ball1.0
    # the omega_c calibration (needs a GPU):
    bash calib3.sh

## Suggested article changes

1. Section on gravity: the Jeans growth rate of this model is an absolute prediction, not a fit. The
   measured linear growth rate agrees with gamma^2 = rho_0 k^2/(k^2+gamma^2) - k^4/(4 m^2) built from
   G = 1/(4 pi rho_0^2) to +3 percent at rho_0 = 1e-4 over k = 0.012-0.061, and the noattr control that
   deletes the massless mode grows at 4-11 percent of that. This is the strongest quantitative
   gravity result in the series so far and should be stated with the no-free-parameter claim explicit.
2. Add the parameter-free far-field statement: an object of energy E carries delta<X^2> = -E/(2 pi r).
   It is verified to 1.1 percent on a known object and is absent in the control. Report the amplitude
   deficit around formed objects honestly as an open number.
3. Correct any claim that matter forms by itself in this model without qualification. It forms only
   with the background pinned; with a free background the homogeneous amplitude reaches zero at
   t = sqrt(2/rho_0), verified, and nothing clumps. The article should state the Jeans swindle
   explicitly wherever formation is claimed.
4. Do not claim that the objects that form are the round406 rotating balls. They carry 10-50 times the
   charge and, where the frequency estimator is calibrated, rotate faster than the branch at the same
   charge, i.e. they are less bound and are not coherent rotors.
5. The original rule's charge leakage is now quantified: pair-2 charge falls to 0.25-0.75 of its
   initial value while total energy is conserved to 2e-3. That is a clean argument for the revised
   rule and belongs next to the round406 lift discussion.
6. Entropy: clumping is paid for in massless radiation. Spatial charge entropy falls by 1.25-1.35
   while the massless Bose entropy rises by ~3e3 nats and 10-12 percent of the energy ends up in the
   massless field. The control shows neither.
