# Secondary association tests, before inspecting the new scores

For the second held-out panel, test the importance of assigning each cloud its own mean field. Permute the 16 predicted rates globally and separately within W groups over 20000 draws (seed 532). Use first-window median absolute fractional error and total full passes among the 16 ordinary launches as separate statistics. Keep each target phase origin, gating and observed history fixed. Report one-tailed permutation proportions including the actual assignment via add-one, not adjusted for multiplicity. For a shorter measurement window, use the last 200 and the last 500 before the same cutoff with the frozen coefficient. No change of rate model or cutoff after inspection.

## Temporal resolution check

Repeat 221…224 with dt=.1, h=2. Keep the regression and gates fixed. Compare first-window median rate error and worst phase against the same seeds at dt=.2. Also remove the leading known change for a discrete vacuum oscillator measured by leapfrog, Δω≈(.1²−.2²)ω³/24. The latter is a sensitivity estimate, not a full correction for the changed collapse.
