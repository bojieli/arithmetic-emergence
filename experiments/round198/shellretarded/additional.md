# Angular refinement

The finest grid comparison of 128 and 256 midpoint angular samples changed a delay by 1.70% on the component scale, exceeding the 1% target. The direct and integral solvers differ by at most .51% on that scale. Retain the failed angular result. Repeat the .1 mesh with 256,512,1024 samples using the same source grid, quadrature and criteria. Require identical 256-point records when repeated and apply the original 1% test to the last step.
