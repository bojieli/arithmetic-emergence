# An exact failure caused by using a small periodic box

With side 80 the detector is exactly opposite the standing launch. The free solution is symmetric about both launch and detector. The W derivative at the detector vanishes at every time. So does the net axial energy flux, regardless of spacing or number of ticks. The original centroid analysis failed when a signed variance became negative. The signed-flux centroid has no meaningful vacuum reference here.

We reran the corrected R260 protocol at d=2 and d=3, then inspected unnormalized sums after discovering the degeneracy. Relative to the side-120, d=2 free axial flux scaled by d³, the source-free axial flux in the ±10 gate is 7.63×10⁻¹⁷ and −1.52×10⁻¹⁶ respectively. Normal stress remains large at 1.95 and 1.91 times that same reference. With the charged source these flux ratios are 3.83×10⁻⁷ and 3.30×10⁻⁷. The gross integrated absolute plane flux is about 1.8×10⁻⁵ of reference. At d=2 narrowing the gate to ±5 even reverses the net sign.

The transverse to normal stress ratio is −.642 and −.616 microradians with the source on. Both directions contribute to the stress. It would be invalid to interpret this as the tilt of a single crossing. The primary centroid prediction cannot be scored, and the standing-field result cannot establish angular convergence. Refining the grid leaves the path ambiguity intact. R310 varies the volume and R312 varies launch direction to separate the effects.

Run sh replay.sh to score the saved trials. See failure.md for the symmetry and R260.md for the original launch and diagnostics. The original analysis.py is preserved and is expected to fail in this geometry.
