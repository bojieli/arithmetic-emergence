# The two laws separate under spatial refinement

After reviewing section 7, we measured what remains after the incident pulse has cleared both sensors. Entries are maximum pairwise rate errors in ppm after subtracting the matched rest response, over both signs and all intervals lasting at least 32 from 630 through 1150. Time step .03125 throughout.

| Radial inertia | Spacing | Center | Fixed radius 10 | Tracked y=10 |
| --- | ---: | ---: | ---: | ---: |
| Coupled | .125 | 20.40 | 962.36 | 965.86 |
| Coupled | .0625 | 5.09 | 240.07 | 240.95 |
| Uncoupled | .125 | 241.16 | 11961.95 | 12007.21 |
| Uncoupled | .0625 | 242.06 | 12028.12 | 12073.71 |

Halving spacing reduces the coupled error by a factor of four at each site, consistent with second-order discretization. Removing the coupling leaves substantial ringing at both outer sites on both grids. The full timing and elapsed tests pass all nine fine coupled cases and only the three rest cases without coupling. Reproduce with report.py using the round408 environment.

Matching radial inertia to spatial stiffness protects a shared time transformation in this model. Two meshes and one pulse family cannot establish uniqueness or demonstrate emergence in the article's original graph. Compare R1818 at the original travel distance. A further discriminating test would measure how the signed residual changes on either side of equal inertia and stiffness for the short pulse.
