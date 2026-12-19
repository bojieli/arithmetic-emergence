# Does a contact source excite the faster continuum?

We test a point of contact in relative coordinates with a specified center momentum. Use the neutral pair wave equation from front, spacing $h=1/n$, binding $U=8n$, and squared frequency shift coefficient $A=4n^3$. Let each component of the dimensionless center momentum be K. Write $c=\cos(K/2)>0$. The relative hopping Hamiltonian on the infinite cubic lattice has band $[-12c,12c]$, with one additional energy −s below the band after adding attraction at contact.

## An independent spectral weight calculation

Let $M_{2j}$ count ordinary cubic walks returning in 2j steps. Taking 2k steps normal to a plane gives
$$
M_{2j}=\sum_{k=0}^j{2j\choose 2k}{2k\choose k}{2j-2k\choose j-k}^2 .
$$
The rank-one contact equation and squared overlap of the bound level with the contact site are
$$
s=U\sum_j M_{2j}(2c/s)^{2j},\quad
w=(s/U)^2\Big/\sum_j(2j+1)M_{2j}(2c/s)^{2j}.
$$
The second follows by normalizing the free resolvent applied to the contact site. We use 28 terms and fixed point iteration, checking the final residual. Since $12c/U\le 0.375$, the omitted unweighted sum is at most $0.375^{56}/(1-0.375^2)$. Floating-point error dominates. Let $s_0$ be the value at K = 0. The bound squared frequency is $B=1+A(s_0-s)$, while the continuum begins at $C=1+A(s_0-12c)$.

## Three different source preparations

With an instantaneous velocity kick at contact the unbound energy fraction is $1-w$. With unit initial displacement and no initial velocity it is $1-wB/[1+A(s_0-U)]$ because the potential energy weights frequencies differently. With a unit-integral Gaussian force pulse of standard deviation T, the final energy in each initially resting oscillator is proportional to its coupling squared times $\exp(-T^2\omega^2)$. Hence unbound energy divided by bound energy is at most
$$
(1-w)e^{-T^2(C-B)}/w .
$$
This is an upper bound over the full unbound band, including slower excitations. The Gaussian acts for all times. It is a bandwidth experiment, not a test of a discontinuous causal front.

At $K=0.8\pi$, h = 1/128, bare displacement puts 9.55% of the energy into the continuum, versus about 0.000219% for a velocity impulse. For fixed T = 0.01 the upper bound falls below $10^{-92}$ already at h = 1/16. By h = 1/128 even the bound signal at this lattice momentum has very high frequency. At fixed physical center momentum (1,1,1) the bound frequency stays finite, while the continuum velocities themselves shrink. At h = 1/128 their speed is bounded by 0.00482 in the latter case, from the magnitude of the exact dispersion derivative. An odd state, including the fast packet of the front experiment, has exactly zero contact coupling. Observing a faster branch requires specifying a suitable preparation and detector. No general ban on faster microscopic propagation follows.
