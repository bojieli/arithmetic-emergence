# R408 clocks: does universal relativistic time hold for moving localized clocks in the continuum limit?

Written 2026-12-14 night, after harvesting the running R379/R386 sweeps and re-scoring the R395/R397 data, BEFORE the new
convergence runs finished. Predictions and decision rules below are fixed now.

## Question
In the canonical model, moving-to-rest tick ratio of a localized clock (species 1 = first-harmonic carrier, species 2 =
second-harmonic carrier of the five-fold counter) at matched local speed v = 0.31 and 0.22: does the error
eps = ratio - (relativistic prediction) go to zero when spacing h -> 0, time step dt -> 0, box L -> infinity?
Three separate contributions: (a) discretization (h, dt), (b) finite box L and internal excitation of the launched packet
(launch amplitude, observation window), (c) whatever survives = physical deviation.

## What is reused (no new solver)
* Solver: R392 `core.cu` (species 1 and 2, CUDA float32) with the R397 `build1.py` physical-spacing edits (h = L/N,
  radial profile / phase gradient K per physical length, G and its energy scaled by 1/h^2, absorbing radius L/2-16,
  width 25, five residue classes preserved). `build408.py` applies exactly those edits with the physical length L as a
  compile-time macro and optional 64-bit site indices (needed for N >= 740). 
* Scorer: R395 `score.py` definitions (local energy centre radius 40, column 82; phases at columns 89/91/93; savgol
  window 31/15/61; history prediction from the rest trajectory at accumulated proper time; check() compactness rules).
  `score408.py` adds the window start and a constant-speed variant `simple = ratio - sqrt(1-v^2)` (v = late-window fit).
* Launch: identical to R395/R397: packet profile x amplitude `a`, carrier phase gradient K per physical length, matched by
  secant on the late-window speed of the local centre (t >= T/2). Speed tolerance 1e-4 (R397 used 2e-5; the sensitivity
  d eps/dv from R397 pairs is <= 0.03 so 1e-4 costs <= 3e-6 = 0.0003 percentage points).

## Controls (done before trusting anything)
1. Build verification: `ref` (h=540/N, int32) and `wide` (int64) binaries reproduce the R397 N700 species-1 moving
   trajectory (v=.31 launch, dt=.25) bit-for-bit in all 122 columns for t <= 16, and wide == ref bitwise.
2. Full-length replay of the R395 N540 species-1 v=.31 trajectory (T=420, all 122 columns): max abs diff 0.0.
   (further replays are in `verify_*.txt`).
3. Legacy data (R395 h=1 at L=540 and 700; R397 h=.9,.771 at L=540; dt .25 and .125; amplitudes 1.2 and 1.0) are
   re-scored with `score408.py`; the primary `main` numbers reproduce R397 interim.md (0.2233 / 0.1502 at N700 dt.25).

## Design
Fixed physical setup: R=20, absorber width 25, T=420 (fit window 210..420), amplitudes 1.2 (R395/397 baseline,
strongly excited) and 1.0 (R379 shows it is far more durable), both species, v = .31 and .22.
* spacing: h = 1, .9, .771 (legacy), .667 (N810), .6 (N900) at L=540;  dt = .25, .125 (legacy), .0625 (new).
* box: L = 360, 450, 540, 630, 720 at h = .9 (dt=.25); legacy L=540 vs 700 at h=1.
* excitation: amplitude 1.2 vs 1.0; window start (210 vs 315); T=840 runs with fit windows 420.. (relax before timing).
Richardson: eps(h,dt,L) ~ e0 + c_h h^p + c_t dt^q + c_L f(L); p,q fitted from the three-level sets when the sequence is
monotone, otherwise reported as non-asymptotic with the spread as the uncertainty.

## Decision criteria (fixed now)
* "Converges to special relativity" for a clock/speed: extrapolated e0 consistent with 0 within 2 sigma of the combined
  (extrapolation + window + estimator-range) uncertainty and |e0| < 0.05 percentage points.
* "Persistent deviation": |e0| > 0.1 percentage points and stable under L, T-window and amplitude changes.
* Species agree if |e0(1) - e0(2)| < 0.1 pp.  Otherwise state non-universality of the packet, not of time.
* Anything whose value changes by > 0.1 pp between amplitude 1.0 and 1.2 is dominated by internal excitation (b).

## Scope limits stated in advance
float32 arithmetic; one profile family; launch is an instantaneous phase-gradient kick (no adiabatic ramp is available in the
existing solver: the only excitation controls are amplitude and observation window); the absorbing layer scales with L.
