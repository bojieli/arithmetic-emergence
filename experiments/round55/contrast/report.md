# Does the measured product travel with the pulse?

The original moving aperture can still read a small component of a signal concentrated elsewhere. We compared the standard deviation across five counter settings of the connected field sum in each aperture. This removes any signal common to all settings. The comparison includes the 16 nonzero operand pairs in three directions at elapsed times 20 and 24.

In **all 96 comparisons** this contrast was lower in the moving aperture. At time 20 its median ratio to the fixed reading was 0.054 along W, 0.048 along X and 0.081 on the diagonal. At time 24 the corresponding ratios were 0.260, 0.206 and 0.154. These are correlated measurements on a finite domain. Field sums can cancel. This result compares two detectors and cannot give the total fraction of information left behind.

The secondary decoder compares a centered response with cyclic shifts of the centered origin reference. The shift of maximum normalized correlation recovered all 16 nonzero products along W at both late times in both apertures. Along X it recovered zero then five in the moving aperture. On the diagonal it recovered nine then zero. Allowing either polarity did not fix the directional failures.

We counted grid sites in the actual CUDA masks. The fixed center was the moving center at tick three, slightly displaced from the injection site. The two radius-five balls still shared 16–17% of moving sites at time 20 and 6–7% at time 24. This motivates disjoint regions, spatially resolved squared signals and a control without the carrier. First direction scores from the original decoder informed this analysis. Run python3 run.py with the sibling passage histories and argument files.
