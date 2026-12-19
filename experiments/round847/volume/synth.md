# R847 synthetic validation

For a real rotating unit vector in the mass block, use φ=ω_lab t−κ z. Choose v=.4435, u=.713625356, ω_rest=.407, and r=sqrt(1−v²/u²). Set ω_lab=ω_rest r+κ v so the observed ratio at z=vt is r. Track straight trajectories of slopes v plus offsets ranging from −.002 through +.002, including zero. Synthetic signals use 125 real channels, spacing .5 over ±180, float32 storage, six-point interpolation and the original causal R796 phase estimator. 

| κ | Speed-only residual range | Resampled residual range | Fraction remaining |
|---|---:|---:|---:|
| +.4524232 | .00444647 | .00000819 | .001842 |
| 0 | .00444647 | .00444647 | 1 |
| −.4524232 | .00444647 | .00889289 | 1.99999 |

The expected κ=ω_rest v/(u²r) cancels the first derivative. The small nonzero residual span then comes from curvature. The zero-gradient and wrong-sign cases check the comparator directly. A [separate test](test_gradient.py) in the charge-resolved subspace estimates the local slope by a centered spatial derivative with half-width .05 and integrates along the separation between two paths. For δv=.002 the expected change in carrier frequency is −.0009048464 and resampling yields −.0009048464. Spatial quadrature gives −.0009047692, a relative discrepancy of .009%, compatible with the finite difference response sin(κϵ)/(κϵ).

The [pipeline test](test_pipeline.py) creates temporary simulated rest and moving data and an independent scalar six-point interpolation of the original center in double precision. The float32 bank resampling reproduces those double-interpolated samples to 9.1×10⁻⁹ and their phases to 3.1×10⁻⁹ rad. Comparing the same synthetic samples directly to a continuum sinusoid instead introduces a six-point interpolation error up to 1.61×10⁻⁷. An initial fixture erroneously compared against that continuum at the 10⁻⁷ archive replication tolerance. The corrected fixture verifies the actual archive operation, and the continuum discrepancy remains printed. The archive agreement criterion and analysis code are unchanged. 

These are constructed tests of the diagnostic, with no physical centered-packet inference. See tests (`tests.txt`), gradient test (`gradient_check.txt`), pipeline check (`pipeline.txt`) and [analysis plan](analysis.md).
