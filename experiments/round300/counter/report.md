# What does reversing the detector direction test?

At equal speed magnitudes v, set s=v/c. A conformal scalar gives a factor S=(1−s²)². A rank-one response gives R=(1∓s²)² for co-motion or counter-motion respectively, and the trace-reversed response gives T=2R−S. All three coincide in co-motion. Reversing one sign separates them strongly at high speed. The preferred-frame lapse gives 1 in either case. These factors multiply a signed retarded impulse U that changes with the trajectory. This comparison divides each measured impulse by the matching U. It never assumes that two paths through a transient field have equal raw impulses.

The full interaction follows 1 and the blend follows S. At L=16, mesh .5 and step 1/32, reversing direction changed the normalized response by at most .000391 relative for the full law and .000383 for the blend. At v=17/16 the alternative factors predict counter/co ratios of about 854 and 1706. The measured blend/full ratio across both directions and harmonic assignments was .00438038 to .00438087, versus S=.00438062. At v=1 the corresponding range was .02986535 to .02986870, versus S=.02986520. Each response was resolved, including the much smaller blend.

## Benchmark errors

Each group includes two speeds and two separations. The order is lapse, scalar, rank-one and trace-reversed. Values are RMS errors of the signed response divided by U. Family 0 has harmonic 1 as source and 2 as detector. Family 1 interchanges them and changes the widths and distances.

* Family 0 counter-motion gave (.001667, .984430, 2.545506, 6.073712) for the full law and (.982943, .00001748, 3.528431, 7.056878) for the blend.
* Family 1 counter-motion gave (.001713, .984481, 2.545456, 6.073662) and (.982943, .00001775, 3.528431, 7.056878).
* Family 0 co-motion gave (.001665, .984491, .984491, .984491) and (.982941, .00002125, .00002125, .00002125).
* Family 1 co-motion gave (.001997, .984735, .984735, .984735) and (.982941, .00002088, .00002088, .00002088).

The largest primary pointwise relative error in (blend/full)/S was .000118. Co-motion alone would have given the same score to three distinct couplings. This test discriminates their kinematic factors on an identical scalar propagator. It does not evolve a relativistic metric or confront gravity with physical measurements.

## Numerical controls

At L=16, eight fast full-law first halvings exceeded .005 of |U|, with maximum .008124. This threshold applies to the last halving. The last change was at most .002021 relative to U for full and to SU for blend. All 32 measured orders lay between 2.00042 and 2.00950. Supplementary time extrapolation gave RMS errors .0000902 and .0000872 relative to the assigned references. R318 tests independently whether the observed time-step dependence can be forecast.

Larger dilation at fixed step did not consistently improve the two absolute benchmark scores. From L=8 through 16 to 32, monotone RMS improvement held for the full law only for family 1 co-motion, and for the blend only in co-motion in the two families. For example, family 0 counter-motion gave full RMS .001507, .001667 and .001692. Relative errors in (blend/full)/S fell in all four groups, from .000253–.000312 through .0000600–.0000780 to .0000167–.0000195. This supports a common transport error in the two laws. It does not by itself account for the remaining finite-width difference. R326 tests that difference using the individual channels.

Halving the normalized mesh at L=16 and step 1/16 changed full/U by at most .00001701 and blend/(SU) by .00001701. The positive incident-energy discrepancy was at most 2.23×10⁻¹⁶. The last two integral cutoffs differed by less than 4.86×10⁻¹⁰ relatively. No response changed sign, and the smallest |U/U_static| was 1.5005. The 52 complete GPU trajectories supplied 104 paired-law records at the two distances. An interrupted launch of trajectory 33 produced no data and was repeated.

## Audit and replay

Use corrected_results.json and corrected_verification.txt. The initial adjoint code left out the W factor of the spatial reception term. R302 identified this before these trajectories were inspected. The stored twelve channels per time step allow inserting W only in the affected response term while leaving the endpoint current unchanged. The superseded results.json remains available for audit. Use sh replay.sh here to check archived inputs and reproduce both scorings with the Python standard library. The GPU command run.sh alone would regenerate the original scoring. Follow it with python3 -B ../../round302/weight/make.py 300 from this folder to regenerate the corrected score in the research tree.

The simulations calculate the leading mixed perturbation of a prescribed continuum model on a periodic box. Dilation changes width, duration and volume together. None of these cases establishes a universal clock, a nonlinear gravitational field or a microscopic origin of the coupling.
