# A single counter harmonic dominates the late rate difference

Retrospective discrete Fourier analysis across the five source shifts in R948. [Code](harmonic.py) checks inversion and Parseval's identity. Scores (`latest.log`) are centered across shifts. The two real harmonic pairs are k=±1 and ±2 modulo five.

| Window | Observed k=1 RMS ppm | Observed k=2 RMS ppm | Linear k=2 phase error | With sampling |
|---|---:|---:|---:|---:|
| Before return | .00204 | .16466 | −48.58° | −26.33° |
| After return | .00911 | 2.72982 | −54.40° | −39.05° |
| Late | .01102 | 5.24065 | −59.01° | −43.88° |

The second harmonic carries 99.99956% of late variation. The late discrepancy remains in this same harmonic. A wrong amplitude and phase suffice to describe nearly all of it. Replacing the full prediction with its second harmonic changes the late residual by under .00004 ppm. These are five deterministic counter shifts with aliased harmonics, so one cannot infer the order of nonlinear interactions or continuous phase symmetry.

A complex gain fitted only to the pre-return coefficient of the sampling-corrected model gives .899 ppm post and 3.025 late residuals, versus 2.161 and 5.418 uncalibrated. This exploratory fit used known results. The shift of the phase error over time argues against a constant phase offset alone. The average across all phases remains independent of this diagnostic.
