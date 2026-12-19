# Which moves preserve low kinetic energy?

Let U and V be unit translations acting on complex amplitudes in counter harmonic r. Fourier decomposition of the counter is exact for the kinetic operator. A real field pairs r and −r. With a choice of orientation, UV = ω VU, where ω = exp(2πi r/p). Its order is n = p/gcd(p,r). We analyze a revised spatial rule with a long step of q microscopic edges, physical length H and coefficient 1/H². Unit steps retain fixed positive weight κ. A low energy state here means a normalized family with bounded **positive spatial quadratic form** as H decreases. No assumption about a nonlinear field remaining in a single harmonic is justified by this calculation.

## Two conditions

Put A = Uᵠ and B = Vᵠ. Interchange gives AB = ω^(q²) BA. For a normalized vector f, put a = ‖(A−I)f‖ and b = ‖(B−I)f‖. Both ABf and BAf lie within a+b of f by unitarity. Thus

$$
\frac{a^2+b^2}{H^2}\ge \frac{|1-\omega^{q^2}|^2}{8H^2}.
$$

At fixed p,q the right side diverges unless n divides q². When n divides q², an invariant state exists on a periodic p by p cell. Start at the origin, assign amplitude one and propagate by A and B. Every full period along either axis returns phase one, and every long plaquette has phase one. The resulting assignment on this orbit extends by zero on other orbits. Repeating this cell gives a zero momentum state. On an infinite lattice a smooth normalized envelope varying over many cells gives bounded cost.

But B applied past a single U produces phase ω to the power ±q. Consequently ‖(B−I)Uf‖ is at least |1−ω^q|−b. Analogously V can force a large A cost. Both operations preserve bounded kinetic cost precisely when n divides q, conditional on existence. In that case each commutes with A and B, and the short contribution is bounded by 12κ including W. Otherwise each unit move sends the joint fixed space into an orthogonal space. A rectangle can still return with a phase after passing through high cost intermediate states.

## Computational check

Run python3 run.py in this directory. The solver propagates phases and rejects inconsistent orbits, then projects the two unit shifts of each normalized orbit vector back into the surviving space. It tests all p from 2 to 15, every q from 1 to p and every harmonic. Among 1,239 correlated parameter choices, 916 lacked a joint fixed state, 32 had one but lost its entire projection on either unit move, and 291 preserved it. Maximum error in the predicted leakage was below 9×10⁻¹⁵. For p=4, r=1, q=2, the fixed space has dimension four and both unit moves leave it. For p=5, r=1, the smallest allowed q in both tests is five.

This criterion concerns applying the original translations as operations. It does not show that autonomous wave evolution implements them, that the energy is conserved, or that no other implementation exists. The finite solver checks zero momentum. The inequality covers arbitrary normalized states. Growing p together with resolution changes the bound.
