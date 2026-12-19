# Phase separates two contributions and exposes a third

All 24 batches (`snapshot.txt`) completed. Sixteen unrotated checks exactly match R1274 as printed. For each launch we rotate the added harmonic through four quarter turns, then average the signed cumulative traces with either all positive or alternating signs. This distinguishes phase classes modulo four. It does not fully reconstruct the phase dependence.

The alternating component follows the predicted seventh power in the fundamental amplitude and second power in the admixture. At 301 sites and dt=.00625 the phase mean instead gives a slope of 3.106 at baseline admixture, compared with the predicted 2. Halving the admixture raises it to 4.425. The simpler prediction for the ratio of peaks misses 44 of 136 held-out points by more than .25 bits. The worst error is 7.13 bits. Sixteen misses occur at the strongest fundamental amplitude. A biased reference also affects extrapolations to weaker waves.

## Return to the counting argument

Section 3 of the public article uses the number of inputs needed to span a cycle. Paper 05 §2.2 explains that a subset can cross the boundary before all contributions are combined. For k=K−3, one high harmonic and four fundamentals reach K+1. The opposite group folds to K. With both groups, a contribution with no net initial phase can occur at degree ten. After normalization this permits a term proportional to the eighth power of the fundamental amplitude and the second power of the admixture. It competes with the fourth power of the admixture times the square of the fundamental. Lower admixture can therefore increase the observed amplitude slope. This argument permits a coefficient without establishing its size. [R1276](../../round1276/predict/protocol.md) tests the signed prediction at new amplitudes.

[Protocol](protocol.md) · Raw component peaks and forecast errors (`summary.csv`)
