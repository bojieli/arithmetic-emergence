# Modular multiplication and two wave polarizations on the same graph

Can a graph that retains the arithmetic commutator also support two ordinary low-frequency waves? Yes, after adding a commuting direction, edge potentials and a suitable energy for closed paths. The coefficient of that energy matters. This is a construction and a test of its assumptions.

## Graph and closed paths

Use the integer Heisenberg steps X,Y and their central commutator Z, with Z now having finite order p. Add an independent infinite commuting step W. Powers of Z record products modulo p. A word of length r reaches at most p copies of the three-dimensional base ball. Projection reaches at least one copy of each base point. Thus growth dimension is three for every fixed finite p. The third unbounded direction W was chosen explicitly. Z is a path of length four, not an independent link.

Use the same letters for forward shifts on functions, so $XY=ZYX$. Define $D_i=i-I$ for a shift i. Let $a=(a_X,a_Y,a_W)$ be real edge potentials. The variation around the four-step word is
$$
h=(1-ZY)a_X+(X-Z)a_Y.
$$
Under $a\mapsto a+Df$, this changes by $(Z-I)f$. It is not an ordinary gauge-invariant square unless restricted to the central-invariant sector. Use the following closed path observables instead:
$$
F_{iW}=D_i a_W-D_W a_i\ (i=X,Y),\quad
K_i=D_i h-(Z-I)a_i\ (i=X,Y,W),\quad
H=p^{-1}\sum_{j=0}^{p-1}Z^j h.
$$
All are unchanged by a gradient. The last expression takes the mean along the closed path of length 4p. The range of this prescription need not remain bounded as p increases. Take unit inertial mass and potential energy half the sum of squared norms of the two F terms, all three K terms and $\sqrt\alpha H$. Use canonical continuous time and constrain the initial electric velocity by $D^*\dot a=0$. Gauge invariance preserves this constraint.

In exact integer checks on seven periodic grids, 47,286 component-site comparisons were made under gradient changes, using pH to avoid division. The naive planar curl failed to annihilate gradients. The finite checks wrap X and Y at p and W at three. The analysis below takes infinite base directions.

## What fixes the speed?

If Z acts as the identity, h is the ordinary XY curl. For plane waves write $x,y,w$ for the three symbols $\exp(i k_j)-1$, and let $P^2=|x|^2+|y|^2$, $S^2=P^2+|w|^2$. On the two-dimensional space perpendicular to the gradient, the stiffness is the ordinary cubic one plus $(\alpha+S^2-1)|h|^2$ as a quadratic form. The squared frequencies are
$$
\omega_1^2=|w|^2+(\alpha+S^2)P^2,\qquad \omega_2^2=S^2.
$$
For $P>0$ the two eigenvectors are proportional to $(-\bar y,\bar x,0)$ and $(x\bar w,y\bar w,-P^2)$. When only w is nonzero, use the X and Y axes. At zero momentum three constant potentials have zero stiffness.

We formed the constraint and stiffness matrices directly for two directions, seven wavelengths and three weights. Along X at wavelength 1024, the first frequency divided by S was 0.006136 without the last loop, 1.000019 for the squared mean, and 5.000004 for the squared unnormalized sum at p = 5. The other ratio was one. Equal limiting speeds therefore require a particular relative normalization in this family.

## Why the extra modes decouple only at fixed period

In a sector where Z acts by $\zeta\ne1$, a physical vector with $D^*a=0$ obeys
$$
\|K\|^2=\|Dh\|^2+|\zeta-1|^2\|a\|^2.
$$
The cross term vanishes by transversality. Hence every such frequency is at least $2\sin(\pi/p)$. At fixed p only the central-invariant sector can approach zero frequency. There is no gap uniform in p.

To see the latter claim, use the first nontrivial phase $F=2\pi/p$, $\zeta=e^{iF}$, X a cyclic shift on j, Y multiplication by $e^{iFj}$ and W the identity. An isolated periodic mode here bounds the infinite-system spectral infimum by approximating the corresponding Bloch wave with large packets. Projection to the transverse subspace is continuous in this fiber since the scalar gradient has a positive lower bound. Set $g_j=\exp[-F\min(j,p-j)^2/2]$. A W-only vector with profile g is transverse. Its squared Rayleigh quotient for frequency is $|\zeta-1|^2+(\|D_Xg\|^2+\|D_Yg\|^2)/\|g\|^2$. The second term is $O(F)$ by Gaussian scaling. In particular the gap tends to zero.

A sharper numerical upper bound uses $a=(g,-ig,0)$. It is generally not transverse. Orthogonal projection leaves all loop measurements unchanged. For a unit scalar f let $l=\|Df\|^2$. The commutator expectation is at most l by expanding $[D_X,D_Y]$ and applying Cauchy–Schwarz, and at least $|\zeta-1|(1-l)$ since $\|YXf-f\|^2\le2l$. Thus the projected squared norm is at least
$$
\|a\|^2-\frac{1+|\zeta-1|}{|\zeta-1|}\|D^*a\|^2 .
$$
Using this denominator, the upper bound on the frequency divided by the analytic lower bound was 1.11411 at p = 32 and 1.000958 at p = 4096. These numerical values use floating point. No claim of a uniform separation as the finite arithmetic approaches arbitrary integer arithmetic is justified.
