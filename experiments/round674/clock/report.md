# R674 · What two clocks can tell each other without a calibrated sampler

**The relative number of cycles is recoverable without knowing a sampling interval. Which events count as simultaneous still matters.** In the R496 mixed free-fall runs, the second clock completed 1.028251 or 1.028965 cycles per cycle of the first, depending on their initial separation. Uneven sampling changed the inferred ratio by at most 3.38 ppm across 14 archived runs when both clocks were observed at the same events. An independent timing drift in one channel changed the inferred rate by almost the entire imposed drift.

In R604, one real signal also reveals a dimensionless frequency change if successive observations are evenly spaced. The spacing need never be supplied. Going further and estimating the spacing in simulation units requires an additional standard. A projected waveform model provides one. This recovers sample cadence relative to a chosen physical law, leaving the absolute time unit free.

The analysis uses archived original-rule 25-component axial simulations. The cases and earlier findings were public. These are retrospective measurements, with no additional independent simulation trials. [Protocol](protocol.md) and replay checks (`checks.txt`) record the gates and results.

## 1 · A dimensionless ratio from clocks in the same free-fall run

Let a and b be the two unwrapped counter-2 phases in turns relative to their initial readings. Over a monotone run form the graph b(a) directly from matched observations, with a cubic interpolant in a. If k is the last integer reached by a, report

    R = [b(k) − b(k−12)] / 12.

This calculation never reads a timestamp, velocity, distance, force coefficient or step size. The origin of the 12-cycle measurement is tied to the initial phase convention. The [R496](../../round496/freefall/report.md) traces already include tracked centers, complex internal projection and phase unwrapping. Those are substantial readout assumptions. The observation pairs share a simulation slice even though the sites are separated. The two extra rest traces supply a reference R₀ for interpreting relative slowdown. They are distinct runs paired on the same numerical grid.

| Initial separation | B turns per A turn | Rest ratio | (R/R₀−1) in ppm |
|---:|---:|---:|---:|
| 220 | 1.02825146 | 1.03144905 | −3100.10 |
| 260 | 1.02896523 | 1.03144905 | −2408.09 |

These are the in-phase h=2, dt=.05 cases. R₀ uses its own last 12 complete A cycles. The late differential shift changes by 5–6 ppm when the integration step doubles, and less than .28 ppm with spatial refinement from h=2 to 1.5 at dt=.1. At dt=.2, D220 varying the initial translation across −1,0,1 gives −3149 to −3132 ppm. Unscaled preparation gives −3227 ppm. This ratio combines all physical effects on the two carriers. It does not by itself measure gravitational potential, velocity or equality of proper-time laws.

### Timing and sampling controls

The 14-record audit (`pair.csv`) includes two separations, different integration steps, preparation and phase controls. A common monotone relabeling of the same matched observations leaves R exactly unchanged. To test actual changes of sampling density, interpolate all four unwrapped phases onto an irregular grid s=i+q L sin(2πi/L)/(2π) with q=.03,.15,.4 and L the last index. Relative to the original grids, worst errors were 3.38 ppm on R and 4.39 ppm on the rest-normalized shift. Removing a seeded quarter of interior observations gave 1.45 and 4.23 ppm. Constant phase-origin offsets canceled to numerical precision.

Subsampling every fourth event gave errors up to 82.4 ppm on R. All these tests start from already unwrapped phases, so they understate the ambiguity of raw sparse records. Warping only b with q=.03 produced errors up to 23,235 ppm. A 100 ppm linear drift of that channel gave 100.02 ppm. A one-sample shift with the last value held fixed gave up to 22.15 ppm. Accurate event association matters even where the common scale cancels.

## 2 · What an exchange protocol changes

The [radar extension](radar_plan.md) uses actual R496 worldlines with **synthetic** signal crossings. Signals were not evolved in the field. Assume propagation at unit coordinate speed on the axis with immediate turnaround at B. For each integer A emission phase solve for B reception and A return. Save only the triple of cycle readings in D220 (`triples220.csv`) and D260 (`triples260.csv`). Assign B's event the midpoint of the two A phases. The comparison uses the last 12 emission intervals that have completed echoes.

| D | B/A using simultaneous coordinates at these B events | B/A using radar | Radar excess ppm | Refer only to emission ppm | Refer only to return ppm |
|---:|---:|---:|---:|---:|---:|
| 220 | 1.02852966 | 1.03249927 | 3859 | −36172 | +47361 |
| 260 | 1.02912806 | 1.03260276 | 3376 | −23101 | +31329 |

The simultaneous comparison in the table is earlier than the endpoint window in section 1 because pulses must return before the record ends. Radar removes much of the one-way shift but defines a different event pairing for accelerating clocks. Correctly relabeling the same exchange events cannot affect the triples. Reapplying a constant coordinate speed after a nonlinear relabeling changes the events, giving −33,828 ppm radar bias at D220. At prescribed speed .85 the D220 excess is +5381 ppm on the last complete echoes at that speed. Quantizing all phase readings to 1/4096 turn changed the two unit-speed radar results by less than 6.1 ppm. The radar calculations (`radar.csv`) separate the arithmetic of exchange from the assumed causal channel. At a physical reunion, two shared endpoint events would remove the need for a simultaneity convention over the intervening path.

## 3 · What remains in R604 with only uncalibrated counter measurements

[Five R604 records](../../round604/compact/report.md) give 361 ordered samples of one real counter at fixed locations. On the center channel alone estimate the dominant oscillation in the first and last 145 samples. Pick the strongest non-DC Fourier peak using a Hann window, then fit up to four harmonics with offset and linear drift. Report 10⁶ times the late/early frequency ratio minus one. No dimensional frequency interval, template, distance, gain, start time or sample duration is supplied. Compare to the Hann-weighted slope of the fixed-center complex counter phase on the same windows. Both channels come from the same evolution.

| Case | Real counter ppm | Complex phase ppm | Difference ppm |
|---:|---:|---:|---:|
| 0 | −86.57 | −97.40 | +10.83 |
| 1 | −96.81 | −87.00 | −9.81 |
| 2 | −73.41 | −75.91 | +2.50 |
| 3 | −61.49 | −76.89 | +15.40 |
| 4 | −75.93 | −78.22 | +2.29 |

All pass the 100 ppm comparison gate. Keeping every second observation changes this estimate by at most .054 ppm and every third changes it by up to 12.51 ppm. A smooth index warp i+4 sin(πi/360) changes the estimate by up to 53,841 ppm, even as both readouts still agree to 23 ppm. Deleting three samples without marking the gaps changes the estimate by up to 1206 ppm. Thus agreement of two channels cannot detect a shared change of cadence. See single.csv (`single.csv`).

The high-frequency component of the pole difference near twice the measured central carrier gives a distinct dimensionless response ratio 2.03279–2.03637. Interpolating observations between positive threshold crossings of the central waveform and measuring 16 phases per turn gives agreement within .000064. Under the smooth warp this event estimate changes by less than .000008, whereas the frequency ratio measured on the sample index changes by up to .00521. Uniform interpolation within each turn still supplies a local time convention.

A [stricter event construction](crossing.py) uses only direction and crossing order at eight central levels per half-cycle. Interpolate the pole difference against the central reading on each short transit. The 16-point cycle no longer presumes equal physical spacing within each turn. This alternative differs from the spectral ratio by up to .00371. At triple decimation it fails to find complete crossing sequences in four cases. Direct counts of rising crossings of the mixed pole waveform yield only 1.18–1.64 per central turn because multiple components affect threshold counts. A 1% relative gain error between the poles shifts the fitted high-component ratio by .00521. These signals are responses of an extended field. A peak near twice the central rate is not evidence for an independent universal clock.

## 4 · Conditional recovery of the numerical interval

In an [additional test](joint_plan.md), use 289 resampled frames from the two poles and equator. The first and last frame positions lie in t400…880, before the R604 timing score t900…1100. Hide continuous start, common gain and uniform spacing. The latter was drawn from [.8,1.25] in stored-frame units. A 4-node interpolation of [R604 projected CPU waveforms](../../round604/local/report.md) supplies the frequency reference. Profile likely origins from the carrier, jointly fit the three waveforms, and predict the central cycles per sample without using the center in the fit. An optional correction uses the 20 earlier R563, R572, R579 and R590 axial records, as in the R604 compact linear correction. That training includes the center. The R604 target labels and measured timing were used only to score this retrospective fit.

| Worst error across five resampled launches | Projection | Plus earlier axial calibration |
|---|---:|---:|
| Sampling interval, ppm | 1.608 | .052 |
| Predicted center cycles per sample, ppm | .200 | .034 |
| Origin, simulation units | .00068 | .000035 |
| Distance | .0235 | .00229 |
| Complex source multiplier | .0328 | .00678 |
| Later timing, ppm | .03213 | .01431 |
| Corrected timing, ppm | .03234 | .00965 |

The projected fit (`reference.csv`) misses the .025 ppm timing and correction gates on one case. The calibrated fit meets them all. Cubic observation resampling matches the interpolation model. Fifth- and seventh-order resampling still pass but increase worst spacing error to 1.73 ppm. Linear resampling fails on all five. These are synthetic changes of a stored sample grid, without fresh native measurements between frames.

In sensitivity tests (`stress.txt`), an unmodeled quadratic timing term with derivative ranging from −.0001 to +.0001 or opposed pole gain changes of ±.0001 made the source reconstruction miss the .02 target in all five cases. Small cadence error by itself does not guarantee correct nuisance inference. A [post hoc fit](flexible_plan.md) adds a quadratic timing term and two relative gains. With random gain and timing perturbations up to .001 plus Gaussian noise of standard deviation 10⁻⁶, all five pass on each of two sampling seeds. Maximum spacing error was .371 ppm. An additional unmodeled sinusoidal shift of amplitude .001 left 3/5 joint passes on each seed. These are repeated analyses of the same cases. See retest.csv (`retest.csv`).

## What fixes time

* A clock with a resolved monotone phase supplies an ordering and a cycle count. Two matched endpoints and the phase increments of two clocks suffice for their elapsed-cycle ratio. Between encounters a synchronization convention, a signal model or a known event map must supply the association. An arbitrary independent monotone relabeling of B can change which B events correspond to the A endpoints while preserving the entire ordered B record.
* A single frequency in radians per sample identifies the product ωΔ. Replacing ω by cω and Δ by Δ/c leaves every sample unchanged. More generally for X″=F(X), the trajectory X(ct) solves the equation with force c²F and initial velocity multiplied by c. Changing every supplied sampling interval by 1/c leaves the data identical. A calibrated period, force scale or fixed wave-speed and length standard breaks that degeneracy. R604 template inference uses its force and profile conventions. Even a known periodic reference requires enough samples to reject integer-cycle aliasing.
* With unknown nonlinear time changes, a single monotone phase admits any positive apparent rate by reparameterizing its graph. If only elapsed cycle ratios are sought, common endpoints avoid that ambiguity. A clock signal with an assumed constant period can instead label intermediate events, at the cost of making that signal the reference.
* The experiments take ordered evolution, which observations are jointly accessible and the rule of the field as inputs. They show operational dimensionless comparisons and limits on synchronization. They leave the origin of temporal order and universality of a relativistic metric open.

## Reproduction

Run `sh replay.sh` in this directory with the project Python environment, or set PYTHON to a NumPy/SciPy interpreter. Checks (`checks.txt`), main ratio samples (`single.csv`), paired rates (`pair.csv`), radar events (`radar.csv`), resampling results (`reference.csv`) and sensitivity controls (`stress.csv`) are generated locally. No GPU, remote access or new trajectories are required.
