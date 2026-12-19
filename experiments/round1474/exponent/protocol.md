# Is the squared-spacing correction distinguishable from other powers?

Sections 5–7. Six intermediate-grid R1434 directions pass with the h² correction. This does not identify its exponent. The leading truncation error of a centered spatial second difference is proportional to h² for smooth solutions. Radial regularity gives the same power for shifting the innermost detector. Phase accumulation and a change of time step between the training histories can mask the expansion.

Keep both training tables, gains, knots and R1434 low-noise observations and all gates fixed. For p=1,2,4 interpolate or extrapolate the two calibrated knot pairs using weight (hᵖ−.5ᵖ)/(1−.5ᵖ) on the coarse table. Compare maximum accumulated disagreement over both locations, maximum 1200-window individual and differential rates and joint passes for .003, .006 and .01 at 29400. Reproduce the original h² gaps and rates within 1e−8. Validate raw and training hashes, monotone interpolation and all other gate decisions. Missing observers fail. No parameters are fitted on the new grids.

Predict at .006 that p=2 yields a smaller median worst gap than both p=1 and p=4 on each grid, and beats both alternatives on six of eight directions per grid. Report the intermediate and two extrapolation grids separately. This tests discrimination within three empirical alternatives. It cannot demonstrate a continuum limit.
