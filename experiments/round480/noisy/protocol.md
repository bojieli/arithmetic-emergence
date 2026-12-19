# R480 | Finite one-source displacement data with a local detector

Retain R469 radius-one homogeneous quartic and known Hessian and graph. Estimate all 31 unknown coefficients from raw displacement, never acceleration or differentiated data. Synthetic experiments on a canonical spatially uniform 625 cell. Actuate one or two labels per reset. A fixed detector samples the response every .5 to T=8 or 16. By translating actuator labels over identical resets, reconstruct all components relative to each source template. Noise independent Gaussian RMS 1e−7 or 1e−5 per reading. Every template costs 625 resets. Compare equal numbers of resets and equal initial displacement norms. One-source templates at the origin with amplitude ±.25 and ±.125. Two-source templates add a neighbor at x+, w+, or x+w+, or x++y+ according to the four templates, split in ratio 4:3 with common sign. No initial velocity.

Use the tangent response of exact nonlinear orig trajectories to each of the 31 orthonormal Hessian-null coefficients. Check conditioning, principal uncertainties and number above unit SNR at coefficient norm .01. Compare ridge and unregularized estimates on 128 independent noisy replicates. Ridge assumes isotropic prior with total RMS .01. Truth is a fixed random direction of norm .01, seed 480. Include linearized data and independent exact nonlinear propagation with perturbed force. Report bias from linearization. If this dominates, iterate a Gauss–Newton fit on at least one real noise draw per setting. Test convergence by halving dt from 1/16 to 1/32. Check sensitivity to mismatch between solver and data. No guaranteed global positivity of unrestricted synthetic quartics.

Predict, without refitting, displacement on a held-out coherent wave initial profile and a second mixed profile through t=8. Score RMS relative to the nonlinear displacement difference from orig, as well as absolute error. Include fully nonlinear evaluation for at least one noise draw and both source budgets. Sufficient practical performance threshold 10% relative error on both wave excesses at stated noise. Use a held-out worst direction to check identifiability beyond favorable RMS.

## Address numerical mismatch after seeing coarse inversion fail

Compare dt=1/128 data to dt=1/32,1/64 inference and joint Richardson extrapolation (zero-step residual using order 2). Include synthetic extrapolated data at dt=1/64,1/128 to separate reference error. T=16, one-label, identical noise 1e−7. Test prediction of both held-out waves. Keep original prior, three iterations.

## Positive interaction check

After random-law results, add the manifestly positive deformation formed by summing (X_x+ − X_x−)² (X_y+ − X_y−)² over all centers. This horizontal interaction excites differently under w-only stimuli. Normalize coefficient-space norm .01. Repeat both T=16 inferences at RMS 1e−5. Also mix in 10% of the norm via w-neighbor fourth differences to make nonzero edge response. Verify its tensor expansion with an independent energy derivative and score against the previous waves. 

The positive example failed at ±.25 RMS 1e−5. Test doubled amplitudes ±.5 and ±.25, retaining T=16 and RMS noise 1e−5. In parallel reduce RMS to 1e−7 at original amplitudes. Keep the same wave prediction and ridge prior. 
