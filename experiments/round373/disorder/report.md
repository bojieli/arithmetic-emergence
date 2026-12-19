# Background drift persists without repeated cells

All 30 full-grid runs with uncorrelated random initial displacements and zero momenta reached mean X=.8. Across sides 10 to 80 the observed times were 1.0037–1.0049 times the initial-curvature estimate. At side 80, halving the RMS amplitude from .04 to .02 increased the time from approximately 25.92 to 51.87. The largest instantaneous mean acceleration recorded through the threshold was negative in each run. No X fell below .618. The time step .125 yielded peak relative energy drift up to .00448. The matched .0625 controls on side 20 reduced that to .00109 or less.

This uses the full twisted primitive and the spatial fifth-step energy. For the latter we use T²=4T−T₂ per direction, where T₂ takes double-length steps. The cell concavity proof does not extend directly since the primitive has signed long links. Independent random displacements scramble the spatial pattern. Zero initial momenta still synchronize the velocity phase. Convergence in the number of sites cannot rule out this preparation effect. The result covers the first 20% change only.

Remote replay via bash check.sh. Columns are side, seed, RMS, step, initial primitive quadratic energy density, crossing time, ratio to estimate, minimum X, largest relative energy error, least negative mean acceleration, final mean velocity and mean X.

## Independent initial velocities

The phase.sh follow-up randomizes momenta independently. All 24 trials crossed .8 in 1.0206–1.0236 times the revised rough estimate in phase.md. No X fell below .541 and peak fractional energy drift remained below .000384. Initial displacements and velocities both varied, with the same zero means. The extra velocity energy was an input. The first threshold time is not an entropy or equilibrium measurement.
