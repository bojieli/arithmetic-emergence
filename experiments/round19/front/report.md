# Does every excitation respect the speed of the moving bound clock?

No, if all microscopic preparations are allowed. A separated-particle branch supports wave packets whose center of mass travels faster than one, the limiting speed of the low-energy bound clocks. A packet in this branch traveled at 1.16104 in the finest simulation. Its carrier frequency diverges under refinement and an exact-contact detector is blind to this particular packet. The result limits the claim of a universal speed. It leaves a low-energy effective cone intact.

## A sector with an exact solution

Keep the entire wave law of round 18. The spacing is h, period $12/h^2$, attraction $U=8/h$ and wave coefficient $A=U/(2h^2)$. Choose the neutral internal harmonic, where the extra relative-coordinate Laplacian vanishes. Let $-U-s_0$ be the zero-momentum neutral bound energy of the hopping Hamiltonian. Then $s_0=24/U+O(U^{-3})$.

Write $R=(a+b)/2$ and $d=a-b$ in lattice units for the center and separation of the two distinguishable constituents. A state odd under exchanging the constituents is zero at contact. The contact attraction vanishes identically there. Thus
$$
e^{iK\cdot R}\sin(q\cdot d)\, e^{-i\omega t},
\qquad
\omega^2=1+A\left[U+s_0-4\sum_j\cos(K_j/2)\cos q_j\right]
$$
is an exact solution. Positive-frequency complex signals can be read as two real quadratures. The velocity of the physical center hR is
$$
v_j=h\frac{\partial\omega}{\partial K_j}
=\frac{hA}{\omega}\sin(K_j/2)\cos q_j.
$$
Here $hA/\omega\to1/\sqrt2$ uniformly on the neutral free band. Each component is asymptotically bounded by $1/\sqrt2$. The supremum of the speed norm tends to $\sqrt{3/2}\approx1.224745$, approached along a body diagonal with $K_j\to\pi$ and small nonzero q. This is a statement about the neutral free band. The axial speed alone would miss it. The asymptotic directional maximum along a diagonal exceeds that along an axis.

For a concrete preparation choose each $K_j=0.8\pi$ and $q_j=\pi/32$. The limiting speed is $\sqrt{3/2}\sin(0.4\pi)\cos(\pi/32)$, about 1.159. The carrier has $\omega\sim4\sqrt2/h^2$ and physical center wave number proportional to $1/h$. Holding physical center momentum fixed instead gives $K=hk$ and these free group velocities vanish uniformly in q. At $k=(1,1,1)$ the bound-branch velocity norm approaches $\sqrt3/2$, as predicted by the unit-mass relativistic dispersion. At h = 1/128 we obtain 0.866031 for the bound branch and 0.004789 for the selected free relative mode.

## Spectral propagation check

We use a Gaussian amplitude in K with intensity standard deviation σ per component and take exact positive-frequency evolution for time one. Each of 1,024 periodic center points per dimension has spacing h/2, consistent with $R=(a+b)/2$. The relative sine wave can be normalized on a compatible periodic relative lattice. For fixed R the allowed relative coordinates have fixed parities. The sine intensity averaged over those coordinates is the same for each parity. Thus the center intensity is proportional to the squared envelope. This calculation does not localize the individual constituents in their separation.

Multiplying the three-dimensional Fourier coefficients by the exact evolution phase, the first circular moment of center intensity along one axis is the normalized sum of products of each coefficient with its adjacent conjugate. Its phase times $h/\Delta K$ gives the displacement, with no wrapping for the reported times. By permutation symmetry the three displacement components coincide. The measured diagonal speed at h = 1/128 was 1.161039 against the point group velocity 1.161274. Across six spacings, halving σ from 0.08 to 0.04 reduced the worst discrepancy from 0.001041 or less to 0.000262 or less. All twelve measurements exceeded 1.1.

The example also permits localization in both coordinates on the infinite lattice. Take smooth Fourier packets of width $\sqrt h$ around the two opposite relative momenta and subtract their exchange images so contact stays zero. Use the same width in K. At fixed elapsed time the physical RMS spread around each ray is $O(\sqrt h)$, since initial spread scales as $h/\sqrt h$ and the variation of each physical velocity over the packet is $O(\sqrt h)$. This follows from Fourier differentiation and the uniform bound on second derivatives of $h\omega$ in these angles. The two relative packets have identical center velocities. The numerical readout above checks only the center packet. The calculation assumes distinguishable constituents or access to odd relative states. It excludes a universal unit speed for such packets. It does not establish an exact earliest arrival or a maximum over all sectors of the full model.

## What a contact source can excite

A bare displacement of the field supported only at $d=0$ lies in the even sector. Its overlap with the traveling odd example is exactly zero. We separately solved for the unique bound level in the neutral sector at each K. If its normalized contact probability is P, the squared norm fraction outside the bound level is $1-P$. In the infinite relative lattice the free spectrum is a band and the rank-one attraction produces the single level below it. The normalized energy fraction outside that level for a contact displacement **with zero initial velocity** is
$$
F=1-\frac{P\,\omega_b^2}{1+A s_0}.
$$
The denominator follows by evaluating the full frequency-squared operator on contact. A pure contact velocity with zero displacement instead has outside energy fraction $1-P$. The frequencies weight the two preparations differently.

With $M_2=4(3+\sum_j\cos K_j)$, strong binding gives $1-P=M_2/U^2+O(U^{-4})$ and $\omega_b^2=1+A[(24-M_2)/U+O(U^{-3})]$. Thus $F\to M_2/24$. At the diagonal $K_j=0.8\pi$ we measured $1-P=2.19\times10^{-6}$ to three significant figures and $F=0.0954920$ at h = 1/128. At $K=0$ the outside energy fraction rose to 0.999995, even though the unbound center speed there is zero. At all $K_j=\pi$ the relative hopping vanishes and the contact state is exactly the bound state. The outside energy fraction counts all speeds and cannot be interpreted as the fraction arriving faster than one.

Fixed unit-amplitude contact displacement requires energy growing as $h^{-2}$ per normalized center mode. Rescaling the state to fixed energy leaves these fractions unchanged while reducing its field amplitude. A detector restricted to finite frequencies or bound modes need not respond to those high-frequency components. No assumed measurement bandwidth can be inferred from the dynamics alone.

Run python3 run.py with a C++17 compiler. The code uses the contact eigenstate iteration and cancellation-resistant energy differences from round 18, 24 bound-state solves and 12 free-branch packet propagations. Results concern center-of-mass transport on the base graph. They do not demonstrate superluminal transport in nature.
