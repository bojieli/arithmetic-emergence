# How many distinct extensions are compatible with the original observations?

Write the nine labels as (u,v) modulo three. Let C increment u. A transport R commuting with C must permute its three cycles and map each cycle to its destination with some fixed offset. Therefore

    R(u,v) = (u + bᵥ, σ(v)),    σ a permutation of the three cycles.

Each image of (0,v) fixes the images of its two successors. Thus exactly 3! × 3³ = 162 permutations commute with C. To reach every counter state by C and R, σ must be a three-cycle. This leaves 2 × 27 = 54. After three applications

    R³ = Cˢ,    s = b₀ + b₁ + b₂ mod 3.

There are 18 choices for each s. Relabeling v and rotating the starting point in each cycle puts the three offsets in the form (0,0,s). The exhaustive permutation calculation confirms all three conjugacy classes. For zero s the translations generate two independent three-cycles. For either other s the group is cyclic of order nine. There are two group types and three marked relations when the signs of both generators are meaningful.

## Which measurements separate them?

In the R217 geometry let R act on a positive axial crossing. Reversing the axial coordinate about the launch layer exchanges R with its inverse. Explicitly use w↦−w mod 10, and for w>0 apply R to the slot in the reflected graph. To check the seam, a positive move 0→1 in the original becomes 0→9 in the graph with transport R⁻¹. The latter negative crossing applies R. With that choice, 9→0 also intertwines the operations and all steps inside the layer commute with R. This reflection fixes the launch layer pointwise. Local returns on that layer cannot separate the two nonzero classes, even with nonlinear interactions restricted to launches on the layer. For any other representative, the equivalence also uses a counter relabeling preserving C.

The finite calculation uses signed unit and fifth links on all axes, with integer weights proportional to the exact decimal coefficients. The first distinction in the adjacency powers is also the first difference in the linearized one-tick recurrence, since the common diagonal and lower powers cannot distinguish earlier. This excludes a vanishing leading coefficient, which is nonzero at each tick here. At the starting layer the ordinary and two C-neighbor readings separate the split and cyclic groups at tick six but never give the orientation of the cyclic relation. At w=1 the C-neighbor first separates the two nonzero classes at tick nine. At w=5 that same signed measurement needs only five ticks. These are oriented, calibrated detectors. The results do not establish an absolute choice of coordinates.

The protocol's phrase “commuting X,Y moves” referred to commutation with R. The two moves do not commute with each other. The code implements Y with its 3x increment. Run sh replay.sh using Python 3.
