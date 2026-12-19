# Energy concentration and momentum typicality

Animation (`entropy.gif`) · Poster (`entropy.png`) · Numerical and frame checks (`check.txt`)

**Suggested caption** — Starting with nearly uniform energy across 128 sites, both simulations developed spatial peaks. Under the nonlinear rule the momentum distribution also became much more typical among states at the same energy and field configuration. The linear control showed little lasting change in typicality. This score depends on how momenta are grouped and measures only part of the system's entropy.

**Alt text** — Two synchronized plots show median changes across eight runs. Spatial energy concentration rises in both models, with late changes of +0.458 for the nonlinear rule and +0.428 for the linear control. Momentum typicality rises sharply under the nonlinear rule to a late change of +2.548. The linear control fluctuates close to its starting value, with a late change of +0.014.

## Measurements

The [R462 study](../../../round462/entropy/report.md) simulated a periodic one-dimensional reduction with 25 components per site and a pinned mean. The two traces use identical preparations with nearly flat initial site energies and a deliberately uneven distribution of momentum among sectors. The teal trace uses rule `orig` in flat_traces.csv (`../../../round462/entropy/flat_traces.csv`). The rust trace uses rule `linear` in linear_traces.csv (`../../../round462/entropy/linear_traces.csv`). Both use dt = 0.05, seeds 1–8 and the 81 recorded forward samples at times 0, 5, …, 400. The animation adds one recorded time per frame, with no fitted curves or simulated intermediate points.

Each point shows the median of the changes since time zero, measured separately for each run. The right column summarizes the shaded window throughout the animation. It gives the median across runs of each run’s mean change over the 21 samples from 300 to 400. The summary differs from the value at time 400 and from averaging the plotted medians.

- Spatial energy concentration uses `ipr`, the number of sites times the sum of squared site energy shares. The baseline is very close to one before subtraction.
- Momentum typicality uses `S`, the log density of three kinetic fractions relative to the most likely fractions, divided by the remaining number of momentum dimensions. Counting fixes the configuration, energy and two instantaneous rotation readings. The absolute score is nonpositive. The plotted positive changes mean that the fractions became more typical. The spatial entropy in the nonlinear runs decreased by 0.242 over the same window.

These simulations are reversible. Concentration alone does not establish permanent structures or an irreversible direction of time.

## Reproduction

Run the following from this directory with Python 3, Pillow and the macOS supplemental fonts Georgia, Arial and Arial Bold. Set `FONTS` to their folder on other systems.

```sh
uv run --offline --with pillow python draw.py > check.txt
```

The [renderer](draw.py) prints the two source hashes, recomputes the values, decodes and checks all 81 GIF frames against the quantized originals, and compares the final frame with the full-color poster. The 1024 × 1024 loop lasts 8.72 seconds. GIF generation and verification use the CPU.
