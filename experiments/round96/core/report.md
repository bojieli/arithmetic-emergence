# A moving core remains concentrated while losing action and slowing

## Question and setup

The enlarged periodic trials in [round 90](../../round90/persistence/report.md) found a strong center and increasing second moments in the same wave. Does the moving center need continual replenishment by disturbances returning through the periodic volume? We doubled the observation time again and repeated the launch after introducing a layer that removes deviations from the checkerboard. The layer changes the dynamics and must be calibrated. We chose an upper-band packet with amplitude 70, width 9.5 and axial phase increment .16, with a weak .2 reference. The 500×500×1000 grid has five counter values at each visible site. Every run takes 7232 ticks of duration .2. The boundaries are periodic.

The [protocol](protocol.md) fixes the periodic comparison. The [intervention and criteria](test.md) specify the standard and more distant layers, and a one-time taper applied to both slices at T=723.2. The [derivation](methods.md) gives the projected-action balance, moving aperture and shape statistics. All action fractions below use the initial total projected action as denominator.

## What the controls establish

The undamped weak packet retains only 8.56% in the moving cylinder of radius and half-length 19 at T=1446.4. The undamped amplitude-70 packet retains 81.66%. Its central amplitude remains at 90.37% of launch, even as the transverse and axial RMS widths grow by factors 1.377 and 2.298. Motion progressively slows. Its mean velocity is −.2074 over the first quarter and −.1711 over the last, against a linear prediction of −.2111.

Through T=180.8 the maximum differences between standard-layer and periodic runs were below 0.000009 in normalized enclosed action and 0.000094 in normalized central amplitude at both strengths. Against the earlier larger grids of 540×540×1360, the corresponding early limits are 0.000009 and 0.000134. By T=723.2 the maximum difference in the strong central signal against the larger periodic trial has reached 0.0134.

The weak layer test **failed** its preregistered whole-volume criterion. The weak center fell to 2.88% of launch, below the 25% limit. Only 10.59% of action remained in the aperture, but the whole domain retained 73.67%, well over 30%. A low central amplitude does not demonstrate that the surrounding disturbance has escaped. This limits any inference that an apparently surviving core is autonomous. [Round 98](../../round98/absorber/report.md) examines this failure using an independent dispersive approximation.

## Persistence and flux

The standard-layer strong run retained at least 82.02% in the moving aperture throughout the last quarter. Its central amplitude stayed above 85.82% of launch. The shape overlap against its own midpoint was at least .9783. Over the same interval the aperture lost .03345 of initial action. Nonlinear mode exchange accounted for .00596 of that loss. Net outward transport relative to the moving aperture accounted for .02748, below the prespecified .03 limit. Its speed failed the 10% tolerance at −.1708. The velocity tolerance compares with a weak wave at the original phase gradient. A slower coherent nonlinear wave would also fail that particular test.

Moving the layer outward gave a similar minimum action of 81.29%, minimum signal of 89.47% and speed of −.1710. Minimum shape overlap was .9765. Net outward transport rose to .03788, above the .03 threshold. Thus the pass or fail of the quantitative transport test depends on the layer.

The one-time taper removed 7.94% of the original total action, of which 2.11 percentage points were inside the measured aperture. The paired trajectories agree exactly in all recorded scalar fields through the previous observation. The trimmed trajectory kept at least 76.84% in the aperture and 91.89% of the initial center signal in the last quarter. Its minimum shape overlap .97454 fell just below .975, transport reached .04206 and velocity was −.1686. The final core fractions span .05173 across the three strong trials, slightly above .05. The combined robustness criterion fails.

The weaker tail after trimming reduces the final axial width ratio from 2.056 to 1.575. That change alone cannot identify a stable object. The data support persistent concentration combined with ongoing transport and slowing. They leave the asymptotic lifetime and isolation of the core open. [Round 97](../../round97/translation/protocol.md) tests whether a similar density hides a changing complex field.

## Additional controls and reproducibility

The exploratory amplitude-80 standard-layer trial retained at least 81.22% in the core. It slowed even more to −.1610 and had minimum shape overlap .9708. Its small .01547 net outward transport coexisted with nonlinear loss .01604. Tracking only outgoing flux would miss about half the late decrease in projected core action. Its final excess Hamiltonian relative to the checkerboard was negative, −.376 times its initial positive excess. The action and amplitude plots cannot be interpreted as measurements of positive particle energy.

Repeating the periodic amplitude-70 trajectory with the new detectors and all interventions disabled gave bitwise-equal printed scalar values for all 905 samples of the shared detectors. Its net outward transport was .03020. This lies between the standard and more distant layers, very close to the numerical cutoff. Marginal threshold differences do not justify a qualitative change in physical interpretation.

Run sh replay.sh in this directory using Python 3 and shasum. The replay checks the fixed inputs, periodic data, intervention data, raw profile overlaps, random-array momentum-independent action audit and reduced results. The larger-box reference rows can be extracted again using python3 extract.py. To acquire fresh trajectories in a clean copy without output files, baseline.py and launch.py 0 1 2 3 4 5 assume access to a CUDA host under the SSH alias cloudml with GPU 0 available. The GPU source is included. The layer specification was frozen after launching the first periodic comparison and before any layer trial.
