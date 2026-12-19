# A quarter turn of the packet and its internal mode

## Equal observations

Use the [two-slice energy calculation](../../round70/correction/methods.md) with independent Gaussian widths $d_x$ and $d_y$. The neutral launch field has transverse shape
$$
G(X,Y)=\exp[-0.05(X^2/d_x^2+Y^2/d_y^2)/1.01].
$$
The two transverse axes have 200 sites each. W has 500 sites and motion is along W. The mesh and tick are both 0.2. The three reported observations are the launch energy E, the velocity V obtained from the energy centers one tick apart and the field B at the interpolated neutral center. E and V use the whole field. Only B is a center measurement. The neutral peak and B differ slightly because the measured center at launch need not coincide exactly with the lattice origin.

For each circular reference choose $d_x=1.25d$, $d_y=d/1.25$. Newton iteration solves for d, peak and nominal boost, matching E, V and B to the circular values. It uses the same fixed oscillator convention and no later center measurements. We confirm these predicted matches on the actual nonlinear runs, using the full spatial diagnostic. The ratio $d_x/d_y$ is 1.5625 in both elongated packets. Swapping the axes exactly preserves the three neutral measurements in the square geometry.

## What a rotation must do

In integer lattice coordinates, the X step sends $(x,y,r)$ to $(x+1,y,r)$. The Y step sends it to $(x,y+1,r+x)$. The internal residue r is taken modulo 5. Both transverse periods are multiples of 5. A valid quarter turn is
$$
R(x,y,r)=(-y,x,r-xy).
$$
Direct substitution gives $RX=YR$ and $RY=X^{-1}R$. This preserves the summed differences along all neighbors, including the fifth steps, while W is unchanged. Pointwise forces commute with site permutations. The fourth power of R is the identity. The verification script checks both conjugation identities and the fourth power at every transverse site and residue.

For the second internal harmonic written as $\Re[Z\exp(4\pi i r/5)]$, the transformed wave at a new point $(x,y,r)$ uses the old point $(y,-x,r-xy)$. Its new complex coefficient is
$$
Z'(x,y)=Z(y,-x)\exp(-4\pi ixy/5).
$$
The positive pilot originally has a transverse cell factor depending on x. The rotated pilot uses the y cell factor with the phase above. The code performs the modular permutation before evaluating the cosine. The detector originally projects across five x sites at y zero. Its rotated version projects across five y sites at x zero, where the extra phase factor is one. The spherical writing mask and phase shift commute with this rotation. The preparation and observation must rotate together to guarantee equal records.

Two comparisons follow. The covariant test rotates packet, pilot and detector together. The orientation test swaps the two envelope widths while keeping the original pilot cell, phase and detector. The latter changes the physical relation between those settings and the envelope. Differences there do not imply a violation of the graph symmetry.

## Limits from indistinguishable inputs

Any deterministic rate prediction using only E, V and B rounded to eight significant digits must give the same output on a matched pair. For any fixed write angle and observation window, let $s_1,s_2$ be the fitted slopes and $f_1,f_2$ the corresponding positive 120-unit mean slopes. If a shared prediction has normalized error at most $e$ for both launches, the triangle inequality requires $|s_1-s_2|\le e(f_1+f_2)$. The largest ratio over 501 windows is a lower bound on the worst error. Use the full slopes in the numerator to bound mean-rate errors. Absolute phase errors use half the maximum circular distance, and accumulated phase errors use half the peak separation in unwrapped changes after writing. A bound below the tolerance leaves the question open at that tolerance.

For extra local information, measure the ratios $p_x=u(1,0,0)/u(0,0,0)$ and $p_y=u(0,1,0)/u(0,0,0)$ at launch. Here 1 is a physical distance of five mesh steps. In this aligned Gaussian family each width is given by $d_j=\sqrt{-0.05/(1.01\log p_j)}$. An average of the two ratios is invariant under swapping axes. Their signed difference records the orientation relative to the coordinate axes. A local rotation-invariant measurement cannot distinguish a packet from an exactly rotated one at a fixed point of that rotation. The actual initializer and the family assumptions matter to this last inference.
