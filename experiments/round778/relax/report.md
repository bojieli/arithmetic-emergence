# R778 • A rotating core rebuilds its missing neutral field

**All five short-duration criteria pass.** By time 200 the neutral profile inside radius 100 has recovered to within 0.079% of the full reference in radial L². At 10–20k the core keeps 98.17% of its initial E100 and its mean radius agrees with the reference to 0.004%. Its clock predicts a further 10k of phase with 0.019 rad RMS error. Larger residual oscillations give reason to expect earlier energy loss. The [late forecast](predictions.md) is a separate, conditional test.

![Energy retention, neutral field recovery and held-out phase](relax.svg)

## What was allowed to form

W starts from the full [R657 weak solution](../../round657/leak/report.md) built from the .407 R494 profile. Z uses the [R759](../../round759/zero/init.py) preparation. Remove the full internal mean of displacement and velocity at each radius and taper the rest to zero over physical radii 80–96. For the homogeneous unit-speed radial reduction, physical radius is .71276819 times the solver radius. The initial mean of r(X−1) is below 8×10⁻¹⁶ in absolute value. The rotating part inside r=100 is prescribed from W. Recovery here means nonlinear reconstruction of its missing envelope around a prepared localized carrier. This experiment cannot establish capture from disordered fields, spontaneous selection of rotation, angular stability or persistence of matter in a layered medium.

The original interaction can generate a mean even if the initial mean vanishes. Write L for the internal graph Laplacian including its weights and angular brackets for the average over 125 labels. In speed-one coordinates the mean obeys

    (∂tt − Δ) ⟨X−1⟩ = −½ ⟨X L(X²)⟩.

For positive X, each edge contributes a nonnegative multiple of (Xᵢ−Xⱼ)²(Xᵢ+Xⱼ) to the average on the right before the minus sign. Linearization about X=1 removes this source. The mean-free linear control keeps the mean near roundoff, broadens from 32.08 to 77.57 and retains just .91% of its E100 by t=5000. The nonlinear Z central mean reaches −.04040 by t=500. Outward integrated flux at r=150 during 0–500 is .187990, of which .187922 is neutral. E150 drops .187869, within .00013 of that flux estimate. The initial E100 values differ, 11.314414 for Z and 11.105791 for W.

## Timing, profile and boundary checks

All runs use h=1, R800, no added noise or pinning and the same 125-label graph. The primary treatment uses the [R683](../../round683/split/report.md) outgoing mean boundary and damps deviations from the mean beyond 400. The common sponge damps all velocities beyond 400 as in R657. Time averages below span 10k–20k. The phase prediction uses the fitted slope and intercept from 5k–10k with no held-out alignment. The neutral error is the RMS of the norm of the difference from initial W divided by its norm inside 100. The radial measure is built into u=r(X−1). The width is the E100-weighted RMS radius. Energy includes 4π.

| Preparation | dt | E100 | Width | Neutral error | Angular frequency | Withheld RMS rad |
|---|---:|---:|---:|---:|---:|---:|
| Z outgoing mean | .05 | 11.10727 | 32.47344 | .001395 | .40700639 | .01935 |
| W outgoing mean | .05 | 11.10464 | 32.47454 | .000126 | .40701000 | .00565 |
| Z outgoing mean | .10 | 11.10634 | 32.47402 | .001427 | .40702659 | .02225 |
| Z common sponge | .05 | 11.11657 | 32.44677 | .061312 | .40734614 | .41056 |
| W common sponge | .05 | 11.10464 | 32.47454 | .000127 | .40701002 | .00563 |

Z outgoing mean retains .999892 of the preceding 5k E100 in its last 5k. Its carrier shape, after allowing a global phase, has mean cosine .999913 with W's initial fundamental. There is continuing motion. RMS width variation is .1905 vs .0048 for W and fractional central amplitude SD is .01323 vs .000188. Outflow in 10k–20k is .00236 vs .00109. The central frequency difference between Z and W is smaller than the change when doubling the timestep.

The common sponge returns a neutral wave to Z. Neutral profile error at time 1000 rises to .206, compared with .00141 for the outgoing treatment. Integrated neutral flux from 500–2000 changes from +.000004 to −.01189. The W control is much less affected. The common-sponge CPU W run matches the first five archived R657 E50, E100 and E150 records to 6.01×10⁻¹² after multiplying those records by 4π. This verifies the comparison convention. The returning wave limits how directly late common-sponge measurements can be interpreted as free-space results.

## Why 20k of successful timing may still precede a leak

The fastest retained R662 instability would amplify by just 1.00487 in 20k. The pilot does not measure a growth rate. It estimates the amplitude of motion with a known spatial shape and frequency, then tests whether the earlier rates and powers transfer. Fit the 25 complex j=2 coordinates at r=1 over 2k–20k, using Hann weights and the five R662 even-mode frequencies Ω−2ω, where ω is the measured central carrier slope. Include two nuisance lines with Ω=.02023 and .01146 from the short histories. Project each fitted complex vector on the corresponding unit R662 vector and remove growth to the midpoint. Apply the R662 energy model

    fractional loss(t) = Σᵢ Pᵢ |cᵢ|² expm1(2γᵢt) / (2γᵢ × 11.1054).

| Preparation | Amplitude Ω=.021306 | Spatial cosine | Amplitude Ω=.159941 | Spatial cosine | Estimated 1% time |
|---|---:|---:|---:|---:|---:|
| Z outgoing mean | 1.011×10⁻⁶ | .938 | 1.545×10⁻⁴ | .985 | 39.146M |
| Z common sponge | 9.795×10⁻⁷ | .358 | 1.340×10⁻⁴ | .981 | 39.354M |
| W common sponge | 6.050×10⁻⁸ | .955 | 6.224×10⁻⁷ | .983 | 51.072M |

For W this recovers the [R662](../../round662/engineered/report.md) 51.060M estimate and R657's measured 51.210M trailing-mean time. For common-sponge Z, the model assigns 87.9% of the first percent of loss to Ω=.021306 and 12.1% to Ω=.159941. The small .021306 component lies close to a much stronger .021820 component. Independent peak fits in satellites.log (`satellites.log`) are susceptible to spectral leakage. Joint fits (`resolve.log`) allowing the two frequencies to vary recover .021306 amplitudes 1.019×10⁻⁶ and 1.008×10⁻⁶ for outgoing and common Z. The common case has poor spatial agreement at this frequency. Removing the carrier phase drift before fitting raises the cosine from .358 to .647 and shifts the estimate to 39.300M. Splitting the window, dropping nuisance lines and offsetting frequencies by ±.00002 give common-sponge times between 39.21M and 39.47M. This range describes estimator sensitivity only. It excludes growth-rate errors, competing modes, nonlinear shifts and evolution of the boundary response. The weak pair near Ω=.012 is poorly resolved and carries little predicted power. No permanent stability inference follows from these extrapolations.

These five modes would account for only 1.57×10⁻⁹ fractional loss at t=20k for common-sponge Z. The observed early relaxation is much larger. A fit to initial E100 slopes cannot measure the posited leak. Removing Ω=.021306 from the forecast moves the 1% crossing from 39.354M to 49.645M, and removing Ω=.159941 moves it to 39.619M. The large high-frequency component is predicted to emit most of the modal radiation through 30M. The smaller, faster-growing mode sets the forecast near 1% loss. Power decomposition (`interpretation.log`).

## Further controls

The outer taper alone changes the radial L² norms of the initial non-neutral displacement and velocity vectors by relative differences of .00578 and .01073, respectively. To isolate its effect, I added two runs after the initial six. Both use the outgoing mean and dt=.05. Removing the entire mean while leaving transverse fields untapered gives a phase RMS of .01649 and Ω=.021306 and .159941 amplitudes of 1.012×10⁻⁶ and 1.546×10⁻⁴. Its 39.141M estimate differs by .005M from Z.

Keeping W's mean while applying Z's taper to the rotating fields gives amplitudes 6.655×10⁻⁸ and 6.223×10⁻⁷ and an estimated 50.681M onset, close to W. The large residual oscillations track removal and reconstruction of the neutral field. The taper affects early outflow independently. Its 10–20k flux is .00221 even with the mean retained, versus .00132 when only the mean is removed. The outflow contrast alone would therefore poorly identify the delayed-loss mechanism.

## Prospective comparison and replay

[R784](../../round784/loss/predictions.md) extends the common-sponge comparison to 100M with matched unperturbed W controls. The .05 target remains 39.354M ±10% for the first 20-output mean below .99 of median E100 at 30–120k. A secondary CPU experiment with dt=.025 and [R641](../../round641/native/report.md) matched poles gives 37.4857M from the first 20k (`fine.log`), compared with measured W at 55.165M. The W ordering across timesteps reverses in the Z forecasts. The quantitative targets were recorded after R784 was queued and before seeing its trajectories. See primary hashes (`hashes.sha256`) and secondary hashes (`fine.sha256`). The threshold is unrelated to the immediate drop on formation, which is normalized out. With the initial value as baseline Z already loses more than 1% before time 200.

Run `sh reproduce.sh` in this directory using clang++ and Python with NumPy and SciPy. Set PYTHON to override the project environment. The [CPU source](radial.cpp) is generated by [make.py](make.py) from R683. Measurements (`results.log`), gate inputs (`summary.log`), forecast sensitivity (`forecast.log`), taper controls (`taper.log`) and per-run CSV histories are included. The *_summary.npz files retain cadence-10 energy, flux and central observables for plotting. The report uses every time unit for phase and flux and every 100 units for profiles. Rerun the solver to regenerate full-rate raw samples and core snapshots. Run `python3 check.py` with NumPy once local R784 trajectories arrive to verify early E50/100/150 and late endpoints against the forecasts.

A sharper independent next test would evolve Z and W through 65M with the split outgoing boundary and save cadence-1 central j=2 coordinates for the first 20k of every million. This checks the growth assumption directly, separates returning waves from intrinsic motion and tests whether the common and split boundaries give comparable post-formation leakage. Additional launches with non-eigenprofile carriers would be needed for a claim of untailored clock formation.
