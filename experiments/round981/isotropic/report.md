# R981 · Same free center pulse, spherical drive

**Removing angular structure reduces the late even age by 73% W, 80% M and 65% P after the R941 correction.** The nonlinear spherical calculation agrees with R976's monopole prediction. A smaller even signal persists at identical free center waveform. This separates a change in the physical field from the adjustment applied by the clock detector.

## Full nonlinear calculation

Write f for the unit R938 center waveform with depth weights .6, −1 and .4, and H for its primitive from zero. The regular free wave is

    b(t,r) = ε [H(t+r) − H(t−r)]/(2r).

At r=0 the limit is ε f(t). At launch the shell has b=ε H(r)/(2r) and ∂t b=ε f(r)/(2r). Both vanish through r=155 and after 707 because the net signed area is zero. The neutral-stripped resting profile already vanishes by r=96/c≈134.69. The simulation starts with no overlap and evolves the full coupled nonlinear graph field without further imposed forcing. It uses the R858 solver for 65 exact symmetry representatives, expanded to 125 channels at the center. The outer domain extends past 1.16T+150 and only the center is saved. The empty shell at h=.5, dt=.04 reproduces the prescribed central field with max error 1.06×10⁻⁷ and RMS 1.07×10⁻⁸. Its numerical integrated field is 1.71×10⁻¹¹.

## Matched clocks

Use the [protocol](protocol.md), R941 coefficients unchanged and the R950 inverse of each accumulated reading on the matching isolated run. The comparison uses the mean through frames 992–1072, in microtime from launch. Even and odd denote half the sum and difference of opposite signs. The R938 plane pair has exactly the same analytical free center waveform and adds all higher even spherical harmonics. It also uses an axial discretization of the spatial equations. The R976 angular calculation helps distinguish geometry from solver differences.

| Clock | Plane even raw | Spherical even raw | Plane even corrected | Spherical even corrected | Spherical odd corrected | Plane odd corrected |
|---|---:|---:|---:|---:|---:|---:|
| W | 5.33 | 3.89 | 71.08 | 19.38 | −92.46 | −93.99 |
| M | 876.79 | 241.95 | 581.94 | 116.00 | +0.83 | −1.47 |
| P | 937.62 | 200.54 | 621.33 | 216.66 | +195.65 | +192.79 |

Across 740–1072 the RMS discrepancy in the entire corrected odd trajectories is 1.19%, 1.77%, 1.37% relative to the plane trajectory norms. The corrected even slopes at 992–1072 are −.0008, +.1512 and +.3448 ppm, compared to plane +.0139, +1.1061 and +1.0270. The mean neutral field shift before any clock readout also changes. Spherical W/M/P give −.140, +.468, +.550 ppm of vacuum versus plane −.422, +3.386, +4.346.

## Monopole forecast and controls

R976's earlier coarse calculation (`../../round976/stationary/late.txt`) gives 19.478, 115.958, 213.782 corrected at h=1 dt=.0625, versus 19.478, 116.051, 215.987 in the same-grid nonlinear run. For a more direct comparison we also ran the same monopole perturbation equations on the primary mesh. The last two columns are nonlinear measurements using an offline average of the two neighboring interpolation stencils. They use known corresponding sample indices to center both stencils. This is a numerical diagnostic only.

| Clock | Primary raw prediction / measured | Corrected prediction | Deployed corrected | Symmetric corrected | Four times symmetric half |
|---|---:|---:|---:|---:|---:|
| W | 3.8884 / 3.8889 | 19.380 | 19.379 | 19.379 | 19.379 |
| M | 241.9454 / 241.9462 | 115.904 | 115.996 | 115.902 | 115.904 |
| P | 200.5423 / 200.5425 | 214.428 | 216.656 | 214.577 | 214.467 |

For P the deployed half-strength result scaled by four is 218.819. The nearly linear interpolation artifact in the even part can increase relative to a quadratic signal as amplitude decreases. Switching to the symmetric interpolation accounts for most of the difference from perturbation theory here.

Changing h from .5 to 1 at dt=.04 changes corrected means by at most .017 microtime. Halving dt to .02 at h=.5 gives 19.328, 115.974, 217.019. Reusing the plane isolated calibration directly on an isolated radial history leaves raw baseline ages from +9519 to +32216 microtime. Subtracting each radial baseline after that swap shifts the corrected even results by at most .23. These checks motivate the same-grid isolated calibration. The spherical test removes all angular structure at once. The independent ℓ2 attribution comes from the mode-by-mode model in R976.

## Replay

Run `sh round981/isotropic/replay.sh` from project root to regenerate the scores (`all.txt`) from saved traces. To rebuild first run bash on run.sh, fine.sh and tangent.sh in this folder with the R858 nonlinear and R976 wave executables available. They use three local CPU processes each. The solver sees the externally specified drive, symmetry and propagation law. The late means are finite-window gains and do not establish permanent offsets.
