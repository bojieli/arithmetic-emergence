# A product does not determine a propagation coefficient

The counter algebra is unchanged when we vary the long W hop weight D. For a neutral Fourier perturbation of wave number k along W the spatial restoring coefficient divided by k² is

    [sin²(0.1 k) + 4 D sin²(0.5 k)] / k².

It approaches .01+D. In a single step at a crest, the value of the field and its local force are identical for the uniform perturbation and the sinusoid. Subtracting the two updates directly measures this coefficient. At wavelength 200, changing D from .25 to 1 to 2 gave .2599794, 1.0099177 and 2.0098355. Both tested wavelengths agree with the exact discrete formula to within 10⁻⁷.

Meanwhile the moving slab recovered all 175 sampled products per law. This includes the 175-case empty-field control for each law. The untwisted graph recovered just the 35 a=0 cases and single-input controls gave no correct readings. The launch speed and longitudinal width are rescaled for each law. The phase derivation holds independently of these adjustments for any transversely uniform preparation. We did not infer a causal front speed or measure light in vacuum. The result demonstrates nonuniqueness of the spatial coefficient at fixed arithmetic symmetry.

Run python3 run.py with samples.txt. A wave line contains D, integer wave count and updated crest. The following rows have the R63 single format until the next group of three wave lines. GPU source and protocol are included.
