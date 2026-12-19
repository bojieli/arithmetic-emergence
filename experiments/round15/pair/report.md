# Can two opposite internal phases form a mobile bound state?

Yes in a two-body tight-binding model with an added attraction. For period 12 and opposite first harmonics, at binding parameter U = 16 the pair moves at 0.278393 along X or Y and 0.281380 along W when launched with axial momentum π/2. Stronger binding makes the directions increasingly similar while reducing all three speeds. The leading residual difference reveals the internal arithmetic.

The test changes the theory. It supplies two distinguishable constituents, a conserved sector label, first-order Schrödinger time, and an attractive contact interaction. It measures velocities of the bound band. It does not derive these particles from the earlier real wave, establish relativistic time dilation or simulate a localized three-dimensional object over time.

## Model and exact reduction

Use unit lattice spacing and unit hopping. Let a and b each be a position in the three-dimensional base with coordinates X, Y, W. The internal modes have opposite phase increments $B=2\pi r/p$ and $-B$. Positive Y hopping in the action of the Hamiltonian on a wave function carries factor $e^{iBa_x}$ for a and $e^{-iBb_x}$ for b. Reverse hopping conjugates the factor. Other hopping factors equal one. The Hamiltonian is minus this sum of twelve directed hops, with diagonal term $-U$ if $a=b$. A common additive kinetic constant is omitted. Contact refers to a shared base site, independent of the internal residue. Equality in a fourth internal coordinate could mix the assumed characters.

For $d=a-b$, write the wave function as
$$
\Psi(a,b)=
\exp\left[i\left(K\cdot b-Bb_xd_y+(K\cdot d-Bd_xd_y)/2\right)\right]g(d).
$$
The simultaneous magnetic translations commute because the charges cancel. Substitution gives the exact relative operator $H_K=-T_K-U|0\rangle\langle0|$. Each direction of $T_K$ contributes the sum of its two adjacent values of g times the following real coefficient,
$$
t_x(d)=2\cos[(K_x-Bd_y)/2],\quad
t_y(d)=2\cos[(K_y+Bd_x)/2],\quad
t_w(d)=2\cos(K_w/2).
$$
The coefficients agree on both ends of each edge. A direct comparison with the unreduced two-body hopping at 1,000 random configurations found a maximum absolute discrepancy below $3.3\times10^{-14}$.

## Why the arithmetic cancels and then returns

The norm of T is at most 12. For U above 12 a trial state at the origin lies below the free band, and rank one gives exactly one state below −12. Write its energy as $E=-s$, with $s>12$. The contact equation is
$$
1=U\langle0|(s-T)^{-1}|0\rangle.
$$
Only even powers contribute to closed walks. Writing $M_j=\langle0|T^j|0\rangle$, expansion gives
$$
E=-U-M_2/U-(M_4-2M_2^2)/U^3+O(U^{-5}).
$$
Here $M_2=4(3+\sum_i\cos K_i)$. Each unit translation of the composite requires both constituents to move. Their opposite phases cancel. The effective pair hopping amplitude is $2/U$, with leading speed $4\sin K_i/U$.

For a check at fourth order, put $x=2(1+\cos K_x)$, and similarly y and w. Counting length-four closed walks via $M_4=\|T^2|0\rangle\|^2$ gives
$$
M_4-2M_2^2=-2(x^2+y^2+w^2)+8(xy+xw+yw)
+(\cos B-1)[8(x\cos K_y+y\cos K_x)+4xy].
$$
The flux term comes from paths where the two particles temporarily separate in the XY plane. Differentiating at momentum π/2 along each respective axis,
$$
v_W-v_X=\frac{80(1-\cos B)}{U^3}+O(U^{-5}).
$$
At r = 1 the predicted limit of $U^3(v_W-v_X)$ is 10.71797. At U = 16, 32, 64 and 128 the full solver gives 12.2362, 11.0734, 10.8052 and 10.7397. The neutral r = 0 control gave equal rates to numerical precision. At r = 6, U = 16, the corresponding X and W speeds were 0.23534 and 0.27349.

## Unexpanded spectral test and error checks

At K = 0 the same-site probability for r = 1 rises from 0.89171 at U = 16 to 0.99853 at U = 128. With momentum π/2 along X the speed drops from 0.27839 to 0.03130. The ratio to the corresponding W speed rises from 0.98938 to 0.99984. In the infinite-binding limit the pair is immobile at fixed microscopic time. At small K its leading energy difference from rest is $2|K|^2/U$. This quadratic law alone gives no evidence for a relativistic dispersion.

The solver iterates $-H_K$ on relative-coordinate cubes of radius 6 and 10, using the exact coefficients. It estimates the derivative by the expectation of $\partial H_K/\partial K_i$ in the normalized computed eigenvector. For r = 1 we sample each axis at 0, π/4, π/2, 3π/4 and π, plus the corner and one fully oblique momentum. Radii give energy differences below $7.2\times10^{-10}$. The maximum sampled energy discrepancy at U = 16 is 0.07293 or less at second order and 0.00680 or less at fourth order. At U = 128 those discrepancies are below 0.000130 and 0.000000200.

Extend the computed vector by zero. The squared residual includes the interior error and one outer neighbor contribution per outgoing face edge. Writing its norm as ε and $g=-E_{\mathrm{trial}}-12>0$, the spectral gap to the rest of the spectrum is at least g. The squared orthogonal projection outside the exact ground state is at most $(\epsilon/g)^2$. The energy error is at most $\epsilon^2/g$ by the variance bound for an isolated lowest eigenvalue. Each velocity operator has norm at most two so its expectation error is at most $4\epsilon/g$. At radius 10 these residual estimates across the sampled runs are below $1.3\times10^{-14}$ for energy and $2\times10^{-7}$ for velocity. These estimates concern finite-box and iteration error, excluding floating-point rounding. Run python3 run.py with a C++17 compiler to reproduce all 138 solves.
