# R572 · Blind recovery from one real field component at a new separation

At D290, without any D290 calibration from the axial measurement code, the projected model passed all five new amplitude and timing challenges. The worst complex amplitude error was .01401 and the worst timing error was .00685 ppm. This test used one real field component, sampled over a sphere and over many times.

## Construction

The R568 CPU model projects two independently evolved source histories into a nonlinear receiver calculation. It approximates the source geometry with prescribed orbital forcing, degree 8 angular expansions, and a Gaussian overlap taper beginning at r140. Retain the actual row-zero counter-zero component of the receiver plus its incoming fields. For each history, record its unnormalized spatial dipole and quadrupole at r20,40, and the R88 matched timing residual at j0. Unlike R568 the observation contains no internal Fourier components or ratios.

The calibration runs are 15 unordered pairs drawn with replacement from {0,±1,±i}, and one extra pair (0,.6+.8i). The extra pair removes a linear dependence between the quadratic terms that occurs when each multiplier is either real or imaginary. For half-sum u and half-difference v, the reflection-symmetric model from R566 now has full rank in the nine even and six odd monomials. The timing model uses five even terms

    y = .21242681 − .02904498 Re(u) − .25046149 Im(u)
        − .40070986 |u|² − .39239710 |v|².

The R568 D280 archive preserved complex k2 data only. We used real D260 observations from R563 and R566 for method development instead. On both sets a strong temporal response near angular frequency .8 was informative. Before receiving the new data, the primary test fixed r40, first differences on t400…1080, a Hann window, and real FFT bins .75 < ω < .90. Fit the four real input coordinates by unweighted nonlinear least squares initialized at zero. All numerical templates at the new separation were regenerated using the CPU dynamics before opening the new measurements. Only the two real angular harmonics were provided. No measured timing, launch multiplier, trajectory, or control was used.

## Outcomes

Worst errors per variant among five hidden pairs. All timing and corrected errors are ppm. Pass requires each complex error below .02 and both timing errors below .025.

| Template and data | Pass | Amplitude | Timing | Corrected |
|---|---:|---:|---:|---:|
| D290 r40 selected band | 5 | .014010 | .006846 | .005299 |
| D290 both radii selected band | 5 | .014069 | .005383 | .003836 |
| D290 r20 selected band | 1 | .025003 | .007317 | .005770 |
| D290 both, full first differences | 5 | .009303 | .002779 | .002360 |
| D290 r40, full first differences | 5 | .009825 | .004329 | .002782 |
| D290 both, first 64 frames | 0 | .109882 | .036663 | .035116 |
| D290 r20 t800…807 | 0 | .105294 | .048225 | .046678 |
| D260 r40 selected band | 0 | .873396 | .473535 | .294589 |

The measured exterior-zero baseline was +.21087990 versus the predicted +.21242681. The primary observed rates were +.149592, −.266518, +.144368, −.154446 and +.056072. The primary timing RMS was .004523 ppm. Even feeding the true hidden amplitudes into the projected rate equation left worst timing error .007184 ppm. No target adaptation was used. The full unfiltered difference control outperformed the selected band on this draw. The short windows that worked with measured templates at a fixed geometry in R566 did not work here.

## Scope and replay

The active probe is still an assumed measurement of spatial moments in a known frame and at known coordinate times. This trial presupposes D, the internal label, initial profiles, source orientation, common translation, and the exterior intervention. It does not recover the separation or construct a clock from one local point reading. Zero means a specified exterior taper with interior fields retained.

Use ../../round408/clocks/.venv/bin/python. Verify method.sha256 and forecast.sha256. Run estimate.py for the blinded forecasts and score.py for the checks after reveal. The independent scorer and sealed experiment are under ../compact. The frozen templates are small .npz files. To regenerate them in a separate copy preserving relative paths run bash generate.sh, then bash receiver.sh. D260 development used matching D260 scratch from R547 and R550 for the first 15 input pairs and an additional .6+.8i history. Rebuild from the same D290 scripts after changing D to 260 in run.py, emit.py, mirror2.py and project.py. The large .npy histories were scratch and can be regenerated. We initially exceeded the stored outer interpolation range at D290, then capped the interpolation index at 218.999 beyond r188 where the Gaussian weight is below 10⁻¹⁰. A later scratch disk failure on the additional calibration was recovered by releasing obsolete scratch and rerunning that history before the freeze. All 16 templates are verified.
