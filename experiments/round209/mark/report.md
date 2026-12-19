# Exactly which translations can two waves resolve?

A translation T(a,b) adds 10a to x and b to the counter when crossing the positive w boundary. Take a,b modulo five. Each translation commutes with every unit step, since 10a vanishes modulo five. Its inverse is applied on the negative crossing. All shifts preserve the alternating background. This experiment recovers a transformation in a known coordinate system. It does not count nonisomorphic spaces.

## One phase is insufficient even with unlimited time

The real part of exp(2πi(x/50+z/5)) is unchanged when a+b vanishes modulo five. For any two translations with the same sum, the difference is a symmetry of this preparation. All operations in the nonlinear evolution commute with this difference, including the counter average. Induction shows that no measurement of these histories can tell those translations apart. The first-tick comparison over every amplitude and momentum gave a maximum discrepancy of 2.23×10⁻¹⁶ or less within each class. Trigonometric evaluation uses floating point.

## A second phase removes the ambiguity

Add .07 cos(4πz/5) to the first cosine with amplitude .10. The two complex characters have exponent rows (1,1) and (0,2) over the integers modulo five. The determinant 2 has inverse 3. Consequently the two phase labels i,j give b=3j and a=i−3j modulo five. More generally an invisible translation lies in the intersection of the kernels of all prepared characters. When a receiver resolves each phase, this intersection describes the remaining ambiguity exactly.

To see why this receiver resolves both phases, initialize zero momentum. The initial counter mean vanishes. Thus the angular interaction force vanishes at launch and the generated scalar force contributes only to the mean. Write h=.02/r, with r the second periodic background factor, k and J the unit and fifth link weights. At the origin the y steps have no phase, and only negative w steps cross the boundary. For x frequency q equal to 2π/50 or zero set

    Lx(q) = 2k(1−cos q) + 2J(1−cos 5q).
    U = (2/5) Σ_z u₁(0,0,0,z) exp(−2πimz/5) / amplitude.
    χ = 1 + (U − 1 + h Lx(q)) / (h(k+J)).

For m=1 and 2 this gives exp(−2πi i/5) and exp(−2πi j/5) respectively, where the imaginary unit multiplies each integer label. The simulation recovers all 25 shifts for each coupling, zero and .032. The maximum complex discrepancy is below 1.8×10⁻¹⁴. Moving the receiver to w=10 in a length-20 control yields a single class at this tick. The result uses a known seam and five resolved counter amplitudes. It does not require a learned detector.

## How much error can the reading tolerate?

Remove the common counter mean. The sine and cosine vectors each have norm √(5/2) and the two harmonic planes are orthogonal. All pairs of fifth roots occur. Half the smallest Euclidean separation is therefore

    R = √(5/2) h (k+J) × .07 sin(π/5) = .00156741333719.

Any additive error to the five readings with norm below R preserves this nearest-phase decision, holding the calibration exact. A directed error just above R can change the result. Across all 25 translations and both couplings, all decisions survived an error of .99R directed toward a nearest competitor, and all failed at 1.01R in that direction. This bound applies to this detector and excludes modeling errors.

Run sh replay.sh with Python 3 and C++17. The source generator changes the R205 graph dimensions and seam translations and retains the original update. In summary.txt the fields are [period, coupling, second component], distinct decoded classes, number correct when attempting both labels, largest complex discrepancy, and maximum within-class state discrepancy when using one component. In the remote control the all-zero prediction coincides with one translation by construction.
