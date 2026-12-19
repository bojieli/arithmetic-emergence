# Can the phase at writing predict retention?

The asymmetric protocol was applied at 16 preparation ages from 56.2 to 62.2 with step .4. At each age we tested three frequency representatives (b=1 and a=0,1,2). The neutral crest phase was estimated from the interpolated field and its backward time difference at the first write. The launch speed, write pattern, receiver and blank were fixed within each scan.

All 144 clock comparisons passed and all 86,400 moving product readings decoded. At .35, 31 of 48 cases met the spatial test throughout the fixed interval. Only four of the 16 ages worked for all three frequencies. At .23 the corresponding counts were 18 and two. At .40 they were 21 and zero.

For each trial the safety margin is the minimum across 61 observations of the logarithm of moving intensity divided by the largest threshold in the spatial test. A positive margin means success. A fit using a constant plus the sine and cosine of twice the clock angle at .35 reduced root mean squared error from .537 to .439 in the training sample. Applied without refitting, it gave 1.076 versus 1.232 for a constant prediction at .23, and .621 versus .704 at .40. Lower error leaves substantial uncertainty about the sign of the margin.

The most favorable .35 trigger across all three frequencies was age 56.6. Choosing the nearest half-turn phase at .23 led to age 60.6 and all three passed. At .40 the selected age 57.8 failed a=2. Timing helps in some launches but does not supply a general trigger.

Run python3 run.py with samples.txt. The phase header records age in units of .2, nominal speed, center amplitude and time derivative. Subsequent records follow R69 asymmetric. This is a controlled deterministic scan and the ages within a speed share a launch.
