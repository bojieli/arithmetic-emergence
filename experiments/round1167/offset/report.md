# R1167 | A fractional offset passes on the fine grid

The 17 integer offsets (`../../round1143/recenter/half-offset.csv`) missed a narrow passing band. At speed .5 and h=.5 dt=.05, an aligned offset near **Z=3.36** gives a maximum absolute timing error of **478.63 ppm** for the W70 k=2 field. The same detector at Z=0 reaches 1503.78 ppm. The offset was chosen retrospectively. A detector that independently zeroes both clocks fails across the entire tested range of offsets.

## Measurement

Use the R1147 recordings archived by [R1166](../../round1166/shared/protocol.md). At transverse radius 10 read stationary z=Z and moving z=.5t+√.75 Z. Interpolate each complex signal with the same eight-site axial polynomial as R1143. Accumulate clockwise phase from launch. In the aligned case subtract mvZ from moving phase, where m is the graph carrier mass and v=.5. This shift accounts for the initial relativity of simultaneity in the chosen comoving frame and requires the speed. The zeroed case omits this shift.

Invert the stationary phase by PCHIP. Check amplitude and monotone step criteria, then evaluate every integer pair in 2000…8000 with elapsed age at least 1000. This is 11,744,281 intervals per admissible choice. Each clock uses its own resting field at that same offset. The timing results use the known nominal motion. This changes the detector location and the calibration signal, so the [fixed-sensor obstruction](../../round1146/common/spatial-results.md) does not apply to these records.

## Sensitivity

The [adaptive enclosure](bounds.md) gives the following numerical results for the recorded interpolant across Z from −8 through +8.

- **Aligned** offsets from 3.072388 through 3.634743 pass. Offsets below 3.072384 or above 3.634746 fail or are unusable. The only unresolved slivers are less than .000003 wide at each boundary.
- **Zeroed** offsets all fail or are unusable. The best example found at 2.73027749 peaks at +512.09 ppm on 2439–3637. It fails 328 intervals. 
- A direct root search places the aligned boundaries at 3.07238618 and 3.63474450. The limiting intervals there are 2391–3644 and 2382–3644. The best example at 3.36432244 peaks on 2387–3644. Its whole-span error is +111.76 ppm. Requiring at least 3000 units gives a worst error of +204.09 ppm.

These are double-precision enclosures with padded bounds and independent interpolation checks, without formal directed rounding. A global minimizer was not proved. Cells for aligned offsets (`aligned.csv`) · Cells for zeroed offsets (`zeroed.csv`) · Independent checks at all 1,441 cell centers (`check.log`)

## Cross-object controls

The same offsets, selected on R1147, also work on the two existing narrow or lower-frequency controls. Both already pass at Z=0. Each row uses h=.5 dt=.05 and its own mass. They are separate simulations.

|Trajectory|Z=0|Z=3.3643 aligned|Z=2.7303 zeroed|
|---|---:|---:|---:|
|k1 W70 R1141|46.71|32.02|27.09|
|k2 W70/φ R1142|67.88|52.79|46.39|
|k2 W70 R1147|1503.78|478.63|512.09|

Full control results (`controls.log`) · [Transfer forecast](transfer.md) · [CPU replay](replay.sh)

## Prospective transfer with the time step halved

Applying the frozen offsets to R1150, the aligned case passes at **+455.98 ppm** on 2385–3644. The zeroed case fails at **+524.00 ppm** on 2443–3637 with 363 violations. These agree with the directional predictions. Rerunning the numerical enclosure excludes every zeroed Z in [−8,8]. The aligned band now contains [2.811049,3.660849] and excludes values below 2.811045 or above 3.660851. Its overlap with the original dt=.05 band includes [3.072388,3.634743]. In particular Z=3 now passes. Transfer results (`time.log`) · Aligned cells (`time/aligned.csv`) · Zeroed cells (`time/zeroed.csv`)

The separate R1170 test (`../../round1170/light/k2-receivers.log`) transfers the same two offsets to h=10/13 dt=.025. Both pass there, with peaks +463.82 aligned and +485.53 zeroed. Exclusion of the zeroed convention is specific to h=.5 in this test.
