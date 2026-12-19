# R550 · Phase of two incident k1 waves

The matched timing shift contains a small coherent cross term. A rotation of the initial exterior mode by a quarter cycle isolates the same cross term inferred from sign reversal. The experiment also identifies why phase averaging by itself cannot recover a clock rate free from that exterior wave.

## Intervention

Use the R547 D260 pair of reversed B clocks around A, with common counter shift j. For each B state and momentum let c=Σ_z X_z exp(2πiz/5). Add .4 w(r) Re[(a−1)c exp(−2πiz/5)] to each before reflection and translation. Here w=sin²[(π/2)clip((r−100)/60,0,1)]. This gives multiplier a for the selected internal harmonic beyond r160. In the transition it follows the straight line from 1 to a. A pure phase at larger radius therefore need not preserve power within the ramp. Spatial positions, initial neutral field, source k2 carrier and core Cauchy state for r≤100 are unchanged.

The CPU calculation follows R547/tide. First solve individual B in the prescribed scalar orbit. Then project their emitted fields and compensating forces onto all nine Legendre harmonics ℓ=0…8 about A. Use the r140 overlap and the same matched uniform baseline. Before looking at the new outcomes, store the fixed-origin calculation for (aL,aR)=(i,i) and (i,1), with all five shifts in predictions.sha256. Use R88 t900…1100 in ppm. The measured moving-centroid comparison is in ../compact.

| Exterior multipliers | Predicted mean ± SD | Measured mean ± SD | Centered RMS error |
|---|---:|---:|---:|
| i, i | −.657717 ± .269416 | −.683937 ± .270628 | .001302 |
| i, 1 | −.672286 ± .199478 | −.696021 ± .201022 | .001693 |

The mixed case's position and velocity relative RMS errors are 8.51% and .558%. The position RMS itself is only .000112. At j0 and radii 20,40 the angular W₂/W₀ prediction errs by .690% in both cases. For the mixed case the W₁/W₀ error is 5.22%. The common-phase dipole vanishes by reflection to numerical precision.

## Cross term

Let y(a,b) be a shift-specific timing response. If the response decomposes into equal independent single-source terms plus C Re(a b*), the contrast

    C90 = [y(i,i)+y(1,1)]/2 − y(i,1)

cancels the individual terms exactly and leaves C. With real signs the equivalent contrast is

    Creal = [y(1,1)+y(−1,−1)−2y(−1,1)]/4.

R550 measured C90=−.02630355 ppm against prior Creal=−.02630364, with .00008048 ppm RMS difference across the five shifts. The independent CPU model gives −.02635646 and −.02631213, with .000887 ppm RMS difference. Both are finite contrasts. Agreement at these phases is compatible with coherent interference proportional to the real inner product of the pair. Other phase dependence or higher orders cannot be ruled out globally. In particular these runs do not measure all entries of a general phase-dependent bilinear form.

## What can be removed

For the same ramp and common real amplitude a, the R544 response is approximately y₀+La+Qa². Its central value can be estimated from three nonzero amplitudes,

    y₀ ≈ −y(1)/2 + y(−1)/6 + 4y(.5)/3.

This cancels any exact linear and quadratic terms at each j. The identity is an interpolation, not a source-free theorem. Applied retrospectively to the axial R540 and R544 data it gives +.35203865 ppm averaged over shifts, versus the independently evaluated +.35203738 at zero exterior multiplier. The shift RMS error is .000114 ppm, with similar results at R80 and R96. The analogous projected-solver comparison gives +.35881784 versus +.35844850, shift RMS .001383 ppm. These terms are much smaller than truncation and physical preparation systematics. These are not prospective tests of the estimator because the zero runs were already known.

In contrast, in the model the average over common phases 1,−1,i,−i at unit magnitude is −.627977 ppm. Its difference from the a=0 baseline is −.986425 ppm. The phase-independent power response survives. At fixed magnitude alone, a term proportional to |a|² cannot be distinguished from a shifted intercept. Varying the relative phase reveals cross-source interference but leaves each source's own power term constant.

**The removable effect is restricted to the designated exterior component.** The a=0 control still contains k1 inside r100 and the taper, any emitted waves generated during evolution, and k2 carrier leakage. A different operation in R544/tide removed incident k1 at the receiver after propagating the full source and yielded +.38267 ppm at a=1. Its difference from +.35845 for the projected a=0 launch illustrates that these procedures change different parts of the dynamics. Neither procedure empties all source radiation while preserving the exact same global Cauchy data. A strictly wave-free rate requires an independently specified boundary or subtraction prescription.

## Replay

Use ../../round408/clocks/.venv/bin/python. Rebuild the real source file ../../round547/tide/wave_1.0.npy using the R547 report and its dependencies if needed. The wave_real.npy symlink points there. baseline.npz and base.npz come from R547/tide. Run bash run.sh, then emit.py -1j, project.py -1j and mixed.py 2 for the additional negative quadrature model. contrast.py and extrapolate.py produce the comparison tables in contrast.txt and extrapolate.txt, the latter also reading R540/compact and R544/compact timing.csv. The primary .npz files contain net at R80,88,96, the central phase z, the centroid x,v, its local phase phi, and s indexed by integer time, radii 20,40,60 and Legendre order. The large intermediate arrays can be regenerated.
