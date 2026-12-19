# How precise must the sender be?

Under the [planned test](protocol.md) the first-contact phase acquires an extra 2g(2a−20−h) radians for pilot phase offsets 20g and hg. The same bound on the sum of unwanted harmonics applies because changing individual phases preserves the term magnitudes in the triangle inequality. In particular, 0.283 + 110 × 0.003 < π/5. For h = −15, 0.283 + 10 × 0.012 < π/5 as well.

For h = 35 both signs of 0.003 radians per site gave 100 correct readings each. At +0.006 there were 59 and at −0.006 there were 66. At either sign of 0.008 or 0.012 all were wrong. All 1,100 h = −15 readings passed. No trial abstained. Full trajectories independently matched all 50 decisions at L = 84 and +0.008, with phase differences below 0.000011 radians. The full simulation uses floating point in the field and detector. The reduced evaluation uses the ideal first-contact formula.

The h change gives a different preparation at the same physical column. On a ring a linear phase with a nonintegral winding needs a choice of where the phase jumps. The experiment changes the phase supplied by a sender. The observer cannot make this change after reception.

## Exact ambiguity discovered after the sweep

For integer k, let g = 2πk/5. Both reference phases are unchanged modulo a turn. Fix nonzero b modulo five. A data launch in column a now has the same aggregate record through tick seven as a coherent data launch in column a' = a(1−k/b) mod 5. Here division denotes multiplication by the modular inverse.

Choose d = a'−a using ordinary column representatives. The graph permutation

    (x,y,w,z) → (x+d,y,w,z+d(y−2s))

preserves X and W links and changes the Y increment from x to x+d as required. It is single valued because both transverse periods are multiples of five. B is unchanged. In the new coordinates the phase offset of A is (ka+2sd)2π/5, zero modulo a turn. Summing over x,y,z removes this permutation.

This maps the data plus B evolution exactly. It would also move the pilots. To keep them fixed, subtract the B-only evolution from each isolated column plus B evolution and add the three differences back to B. This identity holds while no local nonlinear update has seen two A columns. The minimum separation in either preparation is at least 15, so through tick seven the contributions have disjoint spatial support. The proof uses finite propagation, without assuming linear dynamics. It concerns the aggregate record, not a positioned detector.

The extra numerical checks were exploratory. The full profiles at L=84 through tick six agreed within 1.5 × 10⁻¹⁵ for 80 comparisons, including 64 with different products. A separate direct contact sum agreed within 1.1 × 10⁻¹⁴ over 100 comparisons including k=0. No noise floor can restore an exactly absent distinction. Later overlapping waves could supply new information.

Run python3 test.py, python3 identity.py and python3 symmetry.py with Python 3 and a C++17 compiler. The two latter programs print identity.txt and symmetry.txt respectively. The results.json arrays give correct, wrong, abstentions, maximum slope residual and maximum full simulation discrepancy, with null for untested comparisons. Keys give h and 1000g.
