# A time-step bias in the P−M comparison

Matching the one-way radial calculation to the paired time step changes the post-return composition comparison substantially. The R928 primary score used forecasts frozen with dt=.125. Here only the one-way radial response changes to dt=.02. The original dipole and paired data stay fixed. This diagnostic does not replace the frozen trial.

| Distance | Source | P−M residual after dipole at .125 | At .02 |
|---|---|---:|---:|
|240|M|−2.636|−1.014|
|240|P|−1.643|−.002|
|300|M|−.642|−.521|
|300|P|−.275|−.144|

At D240 the P−W full one-way predictions shift by +1.716 and +1.695 ppm. The scalar portions shift by +1.646 and +1.654 ppm. Most of this numerical effect therefore already occurs in the neutral calculation. A third step of .0625 gives successive-change ratios of 3.340 and 3.338 for the full response versus 3.342 expected for quadratic error. The near-zero P-source result lies below the numerical precision established here. Separate convergence of the paired simulation, the return model and the spatial discretization remains necessary.

Over 900–1072 with the R937 coupled point estimate, all four D240 comparisons still miss by −7.572 to −9.750 ppm. Time stepping in the one-way calculation cannot account for that discrepancy.

Step comparison (`latest.log`), intermediate step (`half.log`) and composition contrast (`contrast.log`). Run sh launch.sh and sh intermediate.sh, then compare.py, half.py and contrast.py in the R408 environment. All data were already known when this check was added.
