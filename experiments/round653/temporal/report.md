# Halving the time step

The unchanged R647 prediction missed the 5% tolerance for seed 650 with 6.394% error. It predicted 1211261 versus 1294000 measured. The remaining five met the bound. Small disturbances are particularly sensitive to the integrator's own excitation of the core.

Recomputing the modal prediction for dt=.025 reduced the largest error to .784%. The independent calculation was frozen before that analyst examined the measured outcomes. The simulation operator had already seen the initial score, so this is a refinement check with separated roles. These results do not establish an absolute continuum lifetime.

Original scores (`comparison.log`) · Step-specific forecasts (`../../round641/native/transforecast.txt`) · Comparison (`../../round641/native/transfercheck.txt`)
