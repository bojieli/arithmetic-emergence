# Inference outlasts the raw clock

Sections 2, 7 and 11. All 72 grid and seed combinations at .01 and low noise recovered the graph and speed in each 1200-unit window. The first window passed every test. By the second, all 72 failed the .05 extra disagreement limit despite retaining readable phases and sufficient energy. The measured disagreement ranged from .146 to .269 time units there. In the third it ranged from .701 to 1.2834. The last window lost raw readability in every trial, including the undisturbed controls. Phase-derived ages in that final window are unreliable.

The 720 first-window checks agree within 1.12 × 10⁻¹⁵. The 24 seeds recur across grids. The detector uses a matched reference and a known projection for timing. High-noise inference at .01 passed 63, 32, 58 and 22 of 72 comparisons respectively. Results (`snapshot.txt`) · Matched low-noise trials (`paired.txt`) · [Protocol](protocol.md)

A small counter-rotating component can change phase increments as the forward component weakens. Separating the two with velocity gives a direct diagnostic in [R1297](../../round1297/directional/protocol.md). A weaker disturbance can expose the graph with less change to the mean if the estimator can detect it, tested in [R1298](../../round1298/weak/protocol.md). Neither change automatically establishes absolute timing, which needs separate calibration and holdout checks.
