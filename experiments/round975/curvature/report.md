# Can the impulse data resolve the next term in the clock rate?

No. For each species use the measured velocity ratio squared w=(v_high/v_low)². Subtract w times the low rate shift from the high shift. This removes any common coefficient of v² for the two runs, even if that coefficient differs between species. For a coasting point clock the next term is −v⁴/8 in wave units. The speed is the R945 axial slope and age is its tracked phase inversion. This retrospective diagnostic uses both observed records.

| R36 clock | 480–680 contrast ppm | Square-root prediction ppm | 500–700 contrast ppm |
|---|---:|---:|---:|
|W|+.000419|−.000396|−.001503|
|M|+.000188|−.000377|−.000878|
|P|+.000378|−.000376|−.001153|

All three original contrasts retain positive sign at radii 28 and 42. All three switch sign with a 20-unit window shift. Integrating the demodulated local velocity squared before fitting age changes the quadratic prediction by less than .000011 ppm in these windows. The quartic contrast stays close to −.00038 ppm. Thus the changing slope of that particular centroid cannot explain the window effect. Phase fluctuations, deformation, center definition and numerical errors remain possible. Two amplitudes cannot separate intrinsic fourth-order deformation from a relativistic fourth-order term. The wobble between windows is a sensitivity check, not an estimate of random uncertainty.

Reproduce with the R408 environment from this directory using [contrast.py](contrast.py) and [windows.py](windows.py). See apertures (`latest.log`) and windows (`windows.log`).
