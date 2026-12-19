# R544 · A signed intervention on the partners’ exterior waves

Changing only the initial k=±1 exterior of the outer clocks altered the central clock's rate even after removing the measured incoming scalar. At separation 260 a sign reversal changed the mean by +.217894 ppm. Translation dependence responded almost linearly to amplitude. The mean needed both a linear and a larger quadratic term.

![Measured signed response and empirical models](signed.svg)

## Blind timing scores

The two mirrored sources B carried reversed internal rotation relative to A. Their common internal translation j varied over five sites. At a=−1 and .5 the exterior multiplier transitioned smoothly from 1 to a at radii 100–160, equally on field and velocity. Geometry's independent CPU projection and empirical R540 endpoints were hashed before retrieving the GPU measurements. All scores below use the residual in ppm after subtraction of the measured incoming neutral wave, kinematic shift and matched uniform A residual. The late interval is 900–1100, shell radius 88. The centered error is RMS after removing each series' own mean. The SD covers a complete five-site orbit.

| a | Measured mean | SD | R102 predicted mean | Centered error | R140 predicted mean | Centered error |
|---:|---:|---:|---:|---:|---:|---:|
| −1 | −.542818 | .261611 | −.448454 | .023394 | −.516557 | .001619 |
| .5 | +.046614 | .150978 | +.080526 | .012959 | +.056345 | .001582 |

Both projected models passed the preregistered thresholds. R102 is primary. R140 was chosen after observing R540 and tested blind here. The empirical even-mean prediction from the R540 a=0,1 endpoints gave −.760713 and +.073850 ppm. The generous .25 ppm gate accepts both, although the first discrepancy resolves a clear departure from evenness. Empirical centered errors were .000089 and .000094 ppm.

## What varies with sign

Post hoc interpolation through −1,0,+1 gives the orbit mean y(a) = .35203738 − .10894721 a − 1.00380307 a² ppm. The remaining .5 measurement differs by .00000096 ppm on this grid, with .0000855 ppm SD of the per-translation discrepancies. The linear coefficient decomposes into −.222266 ppm raw and −.113319 ppm incoming. The quadratic coefficient decomposes into −3.300621 ppm raw and −2.296818 ppm incoming. Over shells 80 through 96 the net linear term runs from −.10955 to −.10705, whereas the quadratic runs from −.96137 to −1.04242. Thus the sign effect persists across these shell choices. A finite shell matters for precision in the even term.

The linear coefficient’s translation SD is .273925 ppm. Almost all of this variation is Fourier harmonic ±1 of the five-site translation, with complex coefficient .020498−.192607i at +1 and modulus .000013 at +2. The quadratic SD is .0000445 ppm. This is consistent with coherent interference against a field already present at a=0. The measurements alone do not identify where that coupling takes place.

## Angular prediction scored separately

For the complex spatial quadrupole W₂/W₀ in the internal k=2 carrier, pooled r20/40 and t400–1080, relative errors in percent follow. The first three columns use the primary projected model. The difference columns subtract each model's own a=0 waveform before measuring relative to the observed change.

| a | Full pattern | j harmonic 1 | j harmonic 2 | R102 difference | R140 difference | Empirical linear difference |
|---:|---:|---:|---:|---:|---:|---:|
| −1 | .690 | 2.342 | .349 | 2.540 | 1.065 | 22.715 |
| .5 | .689 | 2.388 | .340 | 2.523 | 1.070 | 5.694 |

Both primary shape tests pass. The empirical prediction on the full pattern appears excellent at .166% and .021%, but the differences expose its limits. For the difference's j harmonic 1 alone, empirical errors are .017% and .047%. The other harmonics account for the larger waveform error.

## Scope and checks

The isolated and uniform archives reproduce R540 exactly. Center speeds stay below 2×10⁻¹³. Changing quadrature or shell derivative step shifts timing by at most .000119 ppm. An independent phase-slope implementation agrees within 6×10⁻¹² ppm. These checks validate the numerical scoring, without establishing continuum precision. All interventions use the same h=2 and dt=.05 axisymmetric solver and identical receiver profile. No inference about arbitrary clock species or a mechanism for preparing the initial waves follows from these results.

The protocol, forecast hashes, compact observables, timing table and complete diagnostics are in this directory. Run score.py and response.py with the round417 relational Python environment, then plot.py. The latter two use R540 endpoints. Projected inputs and separate channel ablations are in ../tide.
