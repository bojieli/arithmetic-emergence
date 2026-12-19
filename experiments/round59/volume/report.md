# What the central plane missed

In the previous test the detector observed a disk centered on a wave moving along W. This study repeats the same radius-ten input and looks at a ball, using every spatial coordinate. At each position take the sine and cosine components of the first counter harmonic. For each component take the first Fourier coefficient over the second source’s five phase settings after subtracting the A-only response. The B-only and unperturbed controls are independent of that setting and therefore drop out of the Fourier coefficient. Sum the two squared complex magnitudes. We call this the projected intensity. This measure excludes other harmonics and does not estimate energy or information capacity.

The earlier plane test used only the cosine component on the y=0 plane. The comparison therefore changes both the sampled region and the addition of the second quadrature. The phase decoder is unchanged. It sums the cosine response over a disk of radius five. Squaring that complex sum removes a possible overall sign. The nearest doubled phase index, divided by two modulo five, specifies the product. The decoder has the phase setting order but no operand labels.

The spatial test requires the ball to contain over half the total projected intensity, beat the matched blank in absolute local intensity, and beat the fixed and reflected balls by a factor exceeding two. All three balls must be mutually disjoint. We use the unperturbed carrier trajectory for the centers. The matched blank undergoes the same input and measurement sequence without the carrier. Stored measurements contain the controls, spatial totals and complex sums for every input pair.

## Results

In both grids the 36-unit reading passed all 25 on the plane and 15 in the full volume. At 39, 42, 48 and 51 all 25 passed both. At 54, 57 and 60 the plane passed 25 and the volume passed 20. At 45 the field was sufficiently concentrated in all 25 inputs in either box, but the disk phase failed in eight cases in the smaller box and four in the larger one.

For the 150 × 150 × 300 box the smallest projected share at time 36 was 46.69%, compared with 46.71% at 200 × 200 × 400. The largest paired change in share at any sampled time was 1.10 percentage points. The earlier plane calculation at 36 and 48 was reproduced within 1.6×10⁻¹⁴ for the checked amplitudes and shares. The discrete classification can change when a phase lies near a rounding boundary. The first set of angles at time 45 included errors of about 0.25042 residue units against a 0.25 cutoff.

Run python3 run.py to regenerate results.json from the two archived measurement files. The optional CUDA trajectory generator launch.sh takes 150 or 200. The second launch enforces the plane replay check before proceeding. The comparison does not prove continuum convergence.
