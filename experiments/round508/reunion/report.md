# R508 • Can the clock make a round trip?

Two native orig preparations returned nearly to the origin with a phase lag close to the relativistic path prediction under a broad drive whose scalar potential vanished at the moving center. **One missed the preset 10% endpoint criterion.** Moving only the scalar zero to the lab origin reversed the sign of the lag in both clocks. A separate, stationary, radial test predicted this difference to about 1% at nominal speed .02.

Journey and phase traces (`journey.svg`) show how little the two measured paths differ and how much the clocks disagree. Each comparison uses two independent identically prepared copies with and without forcing. No interaction, exchange of signals or twin comparison inside a single shared field was simulated.

## Experiment

Use the 25-component y,w-independent sector and axisymmetric physical space, with R466 four-harmonic initial data at A=.394591845 and B=.407. The initial axial RMS extents are 11.39 and 17.52 using the on-axis k=2 counter intensity through |z|<100. The R497 CUDA code evolves the original equations with an external time-dependent term in the acceleration,

    λ F(t) [z − Z(t)] χ(r) δX

where δX=X−counter mean, F(t)=f(t)−2f(t−S)+f(t−2S), f(t)=2 sin²(πt/D)/D during 0<t<D and zero outside. Here z is physical position. Use D=120, S=300, T=840, leaving 120 after release. The taper χ is unity through radius 90 then falls as cosine squared through 120. Set λ=γv E/A from each stationary state using R497's momentum integral. This sets the strength from a target momentum and does not enforce a trajectory. The drive zero Z is one of the following.

* **Local** uses the measured I centroid at each step, as an external feedback input.
* **Lab** uses Z=0 throughout.
* **Open** uses Z''=v F with zero initial data, programmed in advance and independent of measured motion. This follow-up tests whether tracking feedback itself was responsible.

Use the fixed-origin k=2 phase lag L=φrest(t)−φmoving(t) at reunion, positive for a slower traveler. The path prediction is P=φrest(t)−φrest(τ), τ=∫√(1−u²)dt, with u the measured center velocity. Compute the fractional residual (P−L)/P at the endpoint and separately average this ratio over the final 60. No phase, position, speed or clock-rate fit enters P. A 41-sample cubic Savitzky–Golay derivative with .5 sample interval gives u. Compare the I centroid and energy centers inside spheres of radius 150 and 100 as in R497. Track-relative phase uses the same k=2 coefficient interpolated to the relevant center. The energy excludes the applied potential. Results below use energy inside 150 unless otherwise specified.

## Results at target .02

All values are for h=1 dt=.05 except the final two lines. Phase is in radians.

| Zero | Clock | Predicted lag | Fixed-origin lag | Endpoint error | Mean error |
|---|---|---:|---:|---:|---:|
| Local | A | .04127 | .03795 | 8.05% | 7.50% |
| Local | B | .04277 | .03825 | 10.55% | 9.15% |
| Lab | A | .04130 | −.03169 | 176.74% | 178.67% |
| Lab | B | .04260 | −.04434 | 204.09% | 200.08% |
| Open | A | .04127 | .03805 | 7.79% | 7.24% |
| Open | B | .04277 | .03820 | 10.68% | 9.27% |
| Local h=.75 dt=.025 | A | .04127 | .03794 | 8.07% | 7.54% |
| Local h=.75 dt=.025 | B | .04277 | .03824 | 10.58% | 9.26% |

A and B travel about 5.63 and 5.64 units, .49 and .32 initial RMS. During the last 60 of the broad .02 experiment their offsets stay below .3% RMS across all three paths. The central amplitude at reunion exceeds .98 of initial, with residual speed below .00025 and peak speed mismatch below .0002. The fixed and moving endpoint readings agree to .05 percentage point of the lag. Halving dt alone gives local errors 8.074% and 10.582%. The alternate I and E100 paths confirm the A pass and B miss. Reversing the motion changes the endpoint ratio by less than 2×10⁻¹². Changing the derivative length to 21 or 81 samples gives shifts below .01 percentage point on the E150 path.

A narrower 50–80 taper at .02 worsens the local result to 17.00% and 76.65% despite peak speed mismatch only .000062. At .04 local, A misses the spatial return criterion (.0111 RMS vs limit .01). B is borderline on timing with 9.99% at fixed origin on E150, 10.01% at the moving center and 10.05% on I. The .04 lab drive fails spatial return on B and exceeds .001 residual E150 speed on A. These stress runs provide no additional joint pass.

## Why the scalar zero matters

Even when two drives have the same central gradient, shifting a scalar potential offsets the carrier's effective mass squared. The difference in acceleration, lab minus open, is +λF Z χ δX. At a turnaround with positive Z and negative F this raises the squared frequency. The weak scalar oscillator estimate gives Δφ≈−λ∫F Z dt/(2ω). For a programmed return, ∫F Z dt=−∫(Z')²dt/v. Thus a phase **advance** of order twice the kinematic lag is plausible. The applied offset is a physical change to the evolution.

I tested this independently by integrating a stationary radial solution with only +λF Z χ δX in addition to the original dynamics. Subtract the radial unforced phase at the same time. This calculation receives no moving-clock phase or trajectory measurements. An initial sign error tested the reversed offset, retained as a polarity control in the scalar archives and documented in protocol3.md.

| Clock | Lab minus open, measured | Stationary prediction | Relative endpoint error | Max discrepancy / final split |
|---|---:|---:|---:|---:|
| A | .069744 | .069206 | −.77% | 2.52% |
| B | .082542 | .081556 | −1.19% | 1.73% |

The analogous maxima using moving I centers are .90% and 1.81%. Reducing the imposed scalar strength by approximately half and doubling the measured response changes the A prediction by 3.08%, B by .31%. At .04 the radial prediction disagrees with the lab minus feedback endpoint split by 1.90% and 3.72%, with larger differences during motion. The spatially uniform part of the drive explains most of the split. Differences from the relativistic path prediction remain after removing this contribution.

This is a test of an accelerated composite clock with externally specified forces. A useful approximation to path time in a restricted class of preparations and a large direct susceptibility to the driver can coexist. These comparisons cannot establish observer-independent clock behavior, a universal clock hypothesis, an internally generated actuator, or Lorentz symmetry from arithmetic.

## Longer coasts

The open-loop test at S=450, T=1140 gives a useful counterexample to the idea that the above errors can simply be diluted with longer coast time. A and B reach .757 and .493 axial RMS then return to within .00044 RMS on E150. A now lags by .07865 vs predicted .06457, a −21.81% residual. B gives .06295 vs .06717, or +6.28%. The respective last-60 errors are −21.20% and +6.38%. Changing the spacing changes which clock misses the criterion.

A is already 2.10 mrad behind the path prediction after the reversal, 8.36 mrad behind at the start of braking and 14.11 mrad behind at the end. At the end its central modulus is .77% smaller and its width .64% larger than the resting copy. The S=300 counterparts are .13% smaller and .04% larger. Variation in the internal state accompanies the extra lag. Establishing the responsible modes requires a separate test with the relative phases of the excitations controlled. As the longer coast failed the coarse joint criterion the conditional finer S=450 test was skipped.

The initial S=450 pilot exposed an artifact. The native profile table ends at radius 1000.25 in an almost purely neutral 1/r tail. Clamping this tail causes an incoming perturbation near t=1000 and changes A's absolute rest phase by .080 radians by t=1140. I repeated the entire longer experiment with X−1 continued as 1/r and P=0 outside the table. The quoted S=450 results use this rerun. Pilot rows retained with prefix 'clip' are excluded. The differential measurement cancels much of the common effect. For example the uncorrected residual for A had been −21.99%. The S=300 runs end at 840, inside the table's light crossing time even for the radius-150 energy center.

## Reproduction

Use the R497 directory for force calibration and CUDA conventions. make.py generates reunite.cu and run.py. launch.sh compiles and launches both profiles remotely on cloudml GPUs 2 and 3, assuming the R497 inputs are available. narrow.sh generates the smaller-taper variant. build_open.py generates the prescribed-zero version compiled by open.sh. extend.py prepares the longer runs with the continued tail. extended.sh uses the same open executable. pull.sh copies the compact position and phase histories from /public-tools/r508. The native inputs are byte-identical to R466. For a fresh rerun check available hardware first and adjust GPU assignments if necessary.

Run score.py then summarize.py using the R408 clocks environment. score.csv retains every measurement and filtering choice. 'track' refers to I, e150 and e100 to the two energy measurements. The 'end' and 'avg' fields always use the phase at physical position zero. 'trackEnd' measures the phase at the center identified by the key. 'trackMax' is normalized to the final lag. Raw histories preserve the complex readouts and moments. chart.py generates journey.svg and times.py reports individual events.

Compile scalar.cpp with clang++ -std=c++17 -O3 scalar.cpp -o scalar, then run scalar.py and extendedscalar.py before control.py. These radial evolutions use the fourth-order spherical Laplacian on a node-centered mesh with regular r=0 limit. In the archives, positive_ names denote the additive λF Z coefficient in the acceleration, and bare names give reversed perturbations or the unforced state. control.csv stores comparisons including instantaneous and endpoint discrepancies. Each discrepancy over the entire trajectory uses the final measured phase split as denominator.

The refined h=.75 dt=.025 S=300 lab−feedback differences are .069745 and .082644. Independent stationary response on the same grid gives .069331 and .081622. The longer corrected S=450 lab−open results are .105581 and .135967, compared to stationary .102701 and .136684. This predicts the long-coast split within 2.8% despite A failing the path test in isolation.
