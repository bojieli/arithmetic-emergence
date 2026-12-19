# R1155 | Joint space and time refinement of the k1 axial clock

**The measured inverse age followed the additive forecast within .009 ppm on all 12,263,628 eligible intervals.** The largest remaining difference from the nominal timing law was 19.135 ppm. The agreement between numerical resolutions is more precise than the clock law itself.

## Test

Repeat [R1137](../../round1137/spatial/report.md) at h=.5 and dt=.025 for the k1 Gaussian with W=70, isolated at rest and in contracted axial motion at v=.3. Keep transverse radius 4800, extend the axial walls from ±6000 to ±7000 to provide a shared rest clock for speed .5. Supply no drive after launch. Invert unwrapped phase at radius 10 and z=vt on the matching rest trace by monotone cubic interpolation. Compare ages with elapsed nominal proper time √.91 Δt for every integer pair in 2000–8000 separated by ≥1000 proper units. The longer test uses ≥3000. See [protocol](protocol.md), [R1114 methods](../../round1114/transfer/methods.md).

Let A be [R1123](../../round1123/timestep/report.md), B be R1137, and C be [R1135](../../round1135/confirm/report.md). The frozen forecast (`prediction.log`) for D is B+C−A applied at each lab time independently to the moving and resting phase. A second forecast applies the same combination to their calibrated ages. All table values are signed ppm. Lab and matched compare regression slopes at common lab times and corresponding nominal proper ages respectively. Whole uses inverse age on endpoints 2000 and 8000. Peak selects the largest absolute rate error and retains its sign.

| Case | h | dt | Lab | Matched | Whole | Peak ≥1000 | Peak ≥3000 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1 | .05 | 38.077 | 3.241 | 3.626 | −17.710 | +7.683 |
| B | .5 | .05 | 38.405 | 3.567 | 3.947 | −17.612 | +8.087 |
| C | 1 | .025 | 35.631 | .708 | .970 | −19.258 | −5.799 |
| Phase forecast | .5 | .025 | 35.958 | 1.034 | 1.291 | −19.143 | −5.578 |
| D measured | .5 | .025 | 35.958 | 1.034 | 1.291 | −19.135 | −5.575 |

Both forecasts identified the critical intervals 6400–7449 and 4288–7449. Maximum error of the phase forecast on ≥1000 intervals was .008560 ppm at 6365–7414. The age forecast gave .008804 ppm at 6363–7412, measuring the maximum mixed space and time change for these age readings. The phase forecast missed the matched slope by .000040 and the whole inverse by .000305 ppm. The maximum spatial change dropped slightly from .634915 to .632847 ppm at the smaller step. The maximum time change increased from 3.460718 to 3.464646 ppm on the finer mesh. Median late E100 fractions were .82483 and .82976. All 21 current reads exceeded .1 of initial reference for each launch. Every registered threshold passed. Results (`results.log`).

## What can be extrapolated

Assume a leading dt² term, a spatial hᵖ term and their product. Extrapolate each phase stream pointwise using

    [2ᵖ(4D−B)−(4C−A)] / [3(2ᵖ−1)].

Then invert the extrapolated phases. At p=4 the whole residual is +.426923 ppm, matched slope +.211644, and worst errors −19.640664 and −6.299648 ppm for the two minimum durations. Replacing D by its separable prediction changes any eligible interval by at most .012175 ppm. Extrapolating the ages directly changes them by at most .001911 ppm. At p=2 the whole and matched residuals rise to +.512505 and +.298655, with peaks −19.611822 and −6.239656. A small whole-window residual coexists with substantial variation among shorter windows.

This conclusion is conditional on the error expansion, trajectory and launch. Two spatial resolutions cannot determine the leading order. The earlier [mixed ambiguity](../../round1137/spatial/joint.md) is tested at one extra grid combination. Higher-order errors remain unidentified. The [R1141](../../round1141/space/report.md) rest reference at h=.5 dt=.05 reproduces R1137 nominal phases exactly with the wider axial wall. The tiny nonzero rate comparison below 2×10⁻⁹ ppm comes from floating-point addition and subtraction of identical ages. The wall check does not exclude a moving-path or step-dependent boundary effect.

## Checks and replay

Both cloudml3 GPUs 1 and 6 had 143167 MiB free at preflight, and /dev/shm had 873 GiB available. The offset check (`check.log`) gives 268837601 grid points, maximum field index 1344188004 and 24272825768 explicit CUDA bytes per device. The R1123 kernel is unchanged except for the host guard and axial extent. Independent CPU launch reconstruction (`launch_check.log`) agrees within 1.3×10⁻¹² relative on total energy. Raw verification (`audit.log`) checked file lengths, the aperture energies within 3×10⁻¹³ absolute and all ten detector coefficients within 10⁻¹⁵. Mode reconstruction and phase checks (`validation.log`) passed.

Run `bash replay.sh` here for hash verification and scoring. Rebuild from the plan (`plan`) with [launch.sh](launch.sh) and [fetch.sh](fetch.sh) in a fresh remote directory if new trajectories are needed. The original deployment paths and GPU IDs are run-specific. The compact data (`compact`) suffice for local replay.
