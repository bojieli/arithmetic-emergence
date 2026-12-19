# A test of all 125 transfer classes with distinct wave types

The present calculation tests a proposed low-energy selection rule. An effective theory that treats different carrier centers as separately conserved species would forbid a transfer changing either label. The microscopic model has only total momentum conservation. We test whether a common average gives the proposed effective law. A nonzero conversion alone would not rule out a more general frame-independent theory.

## Design

Use the two lowest charged harmonics with different rest frequencies in the one-channel R268 calculation. In microscopic momentum units add (0,0,2πb/5) to the incoming first carrier and its negative to the second. For the outgoing first carrier add (0,−2πa/5,−2πb/5) and use the opposite for its partner. The unit W link changes the limiting squared mass by [f(0)/8] 4K sin²(πb/5), which is included in both kinematic legs. The Y shift translates the eigenvector within the magnetic cell. Every pair gives five additional X harmonics labeled by m. The offsets (m,a,2b) cover every residue modulo five because 2 has a multiplicative inverse.

Use relative momentum magnitude .45 in frequency units and two nonparallel directions. Preserve total energy and momentum by solving the exact lattice equation for the outgoing relative magnitude after each boost. The amplitudes are complex. Sum all five X contributions before taking the absolute value to remove the overall eigenvector phase. Divide by the positive smooth-channel reference for unchanged labels of the same masses. The target is one for a=b=0 and zero otherwise.

## Results

All 400 kinematic solves succeeded. Energy mismatch and opposite-transfer mismatch were below 10⁻¹². The worst normalized divergence was below 4.5 × 10⁻¹³. Every individual unfiltered corrected contribution was nonzero in this panel. At refinement 512 the largest change across frames was 2.4271 times the reference for the unaveraged vertex and .6566 after averaging along X only. A three-site product triangle still gave .0728.

A centered five-site box on every axis gave maximum same-label error 1.38 × 10⁻⁶ and largest changed-label magnitude 2.21 × 10⁻⁷. Its autocorrelation, the product triangle, gave 1.64 × 10⁻⁶ and 1.50 × 10⁻¹⁴ respectively. Both are applied separately at emission and response. The triangle suppresses unwanted transfer more strongly while slightly increasing same-label distortion. The box requires fewer weights.

The independent R271/selection derivation isolates every shifted class using a different pair of waves. It establishes necessity for the specific scalar averaging remedy without assuming an absence of conversion on principle. The above mixed-species panel supplies a separate check beyond its special exchange geometry. The calculations assume the R263 tensor and R268 spatial correction. Run sh replay.sh with R250/stress and R268/scatter available.
