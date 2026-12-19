# Stronger writes and disturbance

In R63 the filtered k=2 readout recovered 24 of 144 nonzero products at equal amplitudes .01. At nominal speed .35, holding the first amplitude fixed and increasing the second to .04 or .10 reduced this to 12 or 4. The direct detector also recovered 12 or 4. At speed .27 and amplitude .04 both recovered 16. All 81 zero cases decoded in each test. The filtered blank recovered 0, 0 and 8 nonzero cases respectively.

For the .35 launch the median filtered magnitude rose from .01715 to .04463 and .08564. In the two stronger runs the deviations of the energy diagnostic above a matched unperturbed pulse were 1.45–1.47% and 8.63–8.75% respectively, with peak longitudinal displacement .222 and 1.210. At .27 and .04, the energy deviations were 1.48–1.51% with peak displacement .203. We summed the same centered velocity and potential terms over all field components for both trajectories. These equal-time ratios do not measure the full intervention work.

Greater strength alone cannot restore the calibrated phase in these tests. A fixed detector following the unperturbed trajectory can also lose alignment when the second write changes the motion.

Run python3 run.py to reproduce results.json from samples.txt (R63 finite format) and energy.txt. The three runs are concatenated in the order given above. The energy records give the blank flag, a, b, simulation tick, x and w center in grid sites, unperturbed w center, summed diagnostic. The neutral reference uses a=b=−1.
