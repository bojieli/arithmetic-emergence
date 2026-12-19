# R681. Testing the quartic against a larger symmetry orbit

**The effective quartic predicts higher retention for A in each of four new pairs.** Both definitions of closeness to the R482 minimum favor B. The strength of near-resonant second-harmonic forcing, the full eliminated harmonic norm and the bare quartic also favor B. No R678 endpoint entered this selection.

## Why expand the orbit?

[R678](../../round678/rotation/report.md) froze pairs against the 25 translation images used in the R665 forecast. A subsequent check found that a quarter turn generates a second orbit. In the native coordinates the right hops advance x, or advance y while adding x to z. Under (x,y,z)→(y,−x,z−xy), an x hop becomes a reverse y hop in the transformed coordinates. A y hop becomes a forward x hop with no z change. Hence the transformation preserves the original graph. At k_z=2 its action on the x,y coefficients includes the phase exp(−4πixy/5). The 25 translates of the new state are distinct from the first 25, and all 50 have the same minimal weak quartic to the accuracy of the input coefficients. [expanded.py](../../round678/rotation/expanded.py) verifies these statements. No assertion about a complete classification of all minima is required.

## Selection and launch

Repeat the R678 search in the same 300000-direction bank using the larger overlap. Four of the six resulting pairs favor B under both overlap definitions. Retain those four, with no launches in common with R678. Constrain the difference between orientation gradient norms within .035. Hold the radial Gaussian, internal rotation prescription, energy and actual noise field fixed. Each pair uses the native law, W70, E14 before noise and the same displacement and velocity perturbation as R654 selected. All eight R654-compatible inputs have h=1 and R=800 for propagation at dt=.05. The matching tests concern the w-independent 125-field radial sector. They do not establish a mechanism for selecting an internal orientation from generic disorder.

| Pair | E₄ A / B | O25 A / B | O50 A / B | Drive A / B |
|---|---:|---:|---:|---:|
| 1 | 0.4893 / 0.5700 | 0.587 / 0.678 | 0.599 / 0.678 | 0.01167 / 0.00951 |
| 2 | 0.5518 / 0.6451 | 0.541 / 0.629 | 0.541 / 0.629 | 0.01381 / 0.01120 |
| 3 | 0.6090 / 0.7192 | 0.495 / 0.568 | 0.495 / 0.594 | 0.01516 / 0.01345 |
| 4 | 0.6517 / 0.7572 | 0.476 / 0.621 | 0.476 / 0.621 | 0.01588 / 0.01427 |

Predictions and coefficients (`predictions.csv`) SHA-256 is `a377ed5c3b728877070b8f28ba843116e56bf70bfbe2b8ec7bcc2c15c243b6b1`. See [protocol.md](protocol.md) and frozen.sha256 (`frozen.sha256`). These are forecasts. The selected pairs emphasize rare contrasts among correlated scores. They cannot identify the causal channel by themselves.

## Scoring

Define retention as mean E100 over (9900000,10000000] relative to median E100 over [30000,40000]. Use at least three positive A−B differences and positive mean as the directional criterion. Treat differences within .01 as practically inconclusive. Four positive signs give 1/16 under a fair-sign model. This is a reference calculation on selected pairs. A secondary six-pair analysis adds the two R678 pairs where both overlap definitions already favored B.

Run `python3 ../../round678/rotation/validate.py` from this directory to check the eight inputs (`validated.txt`) and `python3 build.py` to regenerate them. Run `python3 score.py` with the completed 500-unit cadence histories. The primary R681 output is independent of the availability of R678 outcomes. The second analysis awaits R678 pairs 5 and 6. Both report individual signs, means, medians, late absolute E100 and share of launch energy, alternative reference and terminal windows and energy retention within radii 50 and 150. The common scoring routine in [paired.py](../../round678/rotation/paired.py) has been rehearsed on completed R665 traces.
