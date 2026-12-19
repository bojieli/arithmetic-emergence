# Can two settings replace a five-phase scan?

At nominal speed 0.35 along W, repeat the localized 3D experiment at radius ten. B is the first source and A the second. At each pixel of the original y=0 disk, let J(θ) denote the first cosine component across counter values in the joint trial. Use θ as the phase on A. Two readings form the complex value J(0)−iJ(π/2). Sum the squared complex values over pixels. Round the argument in fifths of a turn and multiply by three modulo five. No time-specific or input-specific decoder adjustment is permitted.

If J(θ)=c+d cos(θ+φ), subtracting c from each reading yields d exp(iφ). Squaring then removes the sign of d. An opposite-phase pair difference removes c without knowing its value. The actual nonlinear wave can contain higher harmonics, so this observation motivates tests without proving recovery.

The alternatives in the saved data are the raw two settings, the same two with a B-only measurement removed, full connected subtraction, four settings using opposite pairs, and those same four settings with the corresponding A-only subtraction. The first three need respectively two, three and six histories per unknown pair without reuse. The last two need four and eight. A neutral blank could sometimes be calculated analytically. All require phase and detector calibration.

## Reproduction

Run python3 run.py from this directory. The optional generate.py creates the CUDA source from the round 58 localized solver, and launch.sh requests new measurements on GPU 2. The 2,268 records comprise 126 histories, two carrier conditions and nine times. The 225 product-time readings per condition are correlated.

## Results

With the moving pulse, the raw pair gave 36 correct in 225. Subtracting the first source alone raised this to 225 of 225, including all 144 nonzero product readings. All three remaining alternatives also scored 225. On the matched blank the corresponding counts were 60, 89, 89, 185 and 185. For nonzero products on the blank the three-history procedure gave 42 of 144. A neutral solo control can therefore matter even when it contains no information about the later input. The blank can still support arithmetic above the accuracy of some naive detectors.

This tests one velocity and direction. It reduces the number of controlled histories while keeping a known start phase and the calibrated disk location. These results concern readout alone. The method is not a single-trajectory computation and has not established spatial concentration for the three-history observable.
