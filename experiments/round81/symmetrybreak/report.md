# Breaking the symmetry of a distant source

The odd-source argument in R81/antipodal concerns exact initial conditions and exact arithmetic. We removed the odd symmetry constraint, retained transverse reflection reduction, and directly evolved the two opposite sources along the full periodic x direction. The nonlinear rule, initial gains, ramp and 24,576 post-ramp ticks remained fixed.

## Repeating the matched-source calculation

With identical widths, all six runs reproduced the reduced-model worst gradient error in the final 8,192 ticks within .000010 percentage point. Both the predeclared early and late agreement checks passed. The peak sampled absolute mean was below 10⁻¹¹ in the tuned cases. For ±.1% detuning it reached .0124 to .0689 even though the exact equations forbid any mean here. Independent site updates need not preserve the sign relation bit for bit because the subtraction order changes under reflection. The discrepancy is consistent with amplified numerical error. It precludes interpreting these tiny seeds as evidence of spontaneous symmetry breaking.

## Equal integrated strength with a wider companion

The second intervention kept each integrated magnitude equal to one and widened only the distant negative source from 1.60 to 1.68.

* For N = 400 the late peak absolute means at −.1%, exact tuning and +.1% were 3.09, 1.84 × 10⁻⁷ and 4.15. The corresponding worst gradient errors were 2.70%, 1.31% and 7.78%.
* For N = 600 the peaks were 1.62, 5.84 × 10⁻⁸ and 2.98. Gradient errors were 1.72%, .93% and 4.52%.

The prediction that the mean would exceed .001 in each detuned case passed. Only the positive detuning crossed the predicted 3% threshold for the late gradient in both boxes. A large mean alone cannot specify the gradient. These paired sources are external controls. No self-generated matter distribution is involved.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with the neighboring antipodal binaries present. Binary order is two companion widths 1.60 and 1.68, then gains .999, 1 and 1.001, then 24,576 post-ramp ticks and six axial indices 39,41,49,51,59,61 in little-endian doubles. The logs include width times 100, detuning in ppm, ramp, tick, mean. CUDA reconstruction uses `sh launch.sh 400` and `sh launch.sh 600` on cloudml GPU 2.
