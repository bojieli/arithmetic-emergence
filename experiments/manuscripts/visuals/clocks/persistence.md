# Timing and retention poster

Static PNG (`persistence.png`) · [Generator](persistence.py) · Measurements (`../../../round1092/persistence/pairs.csv`) · [Protocol](../../../round1092/persistence/protocol.md)

The two examples were chosen after seeing their opposite outcomes. Each compares matched rest and moving trajectories on h=1.25, Δt=.05, evaluated from 200 through 900 in the original interaction. The plot gives the base-grid values. [Grid controls](../../../round1092/persistence/grid.md) include WC and PD at h=1 plus PD at Δt=.025. Their primary outcomes were unchanged.

* **Diluted W** is case C, a weak mixed core with the initial displacement from vacuum and momentum multiplied by .1. Its minimum retained fraction is .069610 and timing discrepancy +336.975 ppm.
* **Enhanced P** is case D, a pure core with all nonzero counter harmonics multiplied by 1.15 in displacement and momentum. Its minimum retained fraction is .961191 and discrepancy +733.652 ppm.

The energy sphere follows the largest energy concentration at each sample, independently of the phase detector. The reported fraction is the minimum over the two trajectories and all samples in the interval, each relative to its own initial energy in radius 36. For W the 7% minimum occurs on the rest trajectory. The moving W trajectory alone retains 10.4% at time 900. The phase readout compares the moving-to-rest fitted phase slope ratio to the prediction from the measured speed. Both cases meet the minimum amplitude and coherence requirements. The horizontal bars in the poster are deterministic values on scales of 0–100% and 0–850 parts per million. The marks show the fixed thresholds. Higher retention and lower error are desirable.

The result depends on the timing readout. A comparison of endpoint advances using interpolated rest phase at accumulated proper time gives +89 ppm for P. The same data can therefore pass a different timing check. These finite-duration observations cannot imply indefinite binding or a change in the laws of motion.

From this directory run `../../../round408/clocks/.venv/bin/python -B persistence.py` with rsvg-convert available.
