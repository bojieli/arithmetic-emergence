# How many states would a detector see in the proposed rotor?

Assume the proposed branch exists for every central harmonic r modulo $p=12/h^2$, with one real oscillator per positive frequency and
$$
\omega^2=1+\frac{4}{h^4}\sin^2(\pi r/p)+\frac{4}{h^2}\sum_{i=1}^3\sin^2(k_i h/2).
$$
A detector sensitive to all harmonics sees a crossover from spectral dimension three to four above the rest gap in the continuum. A detector confined to r = 0 sees three. The earlier single magnetic clock instead approaches dimension five when all its internal harmonics are available. Thus the same period scaling can support different observables depending on the dynamics. This test assumes the rotor spectrum. It does not derive the bound states or guarantee that all harmonics can be prepared.

## Continuum mode counting

Set $u=\sqrt{\omega^2-1}$ and $\alpha=2\pi/12$. Subtracting the squared rest frequency isolates the spatial spectrum. A logarithmic slope in ω itself would diverge just above rest even for a single massive scalar. Internal frequencies enter through $m_r^2=1+\alpha^2r^2$ in the continuum, so the first new threshold is at $\omega=1.128785$ or $u=0.523599$. The cumulative count per unit physical base volume is
$$
D(u)=\frac1{6\pi^2}\sum_{r\in\mathbb Z}[u^2-\alpha^2r^2]_+^{3/2}.
$$
The ±r pair supplies two real oscillators. Below threshold only the neutral term contributes. At large u the sum becomes a Riemann integral using $\int_{-1}^1(1-x^2)^{3/2}\,dx=3\pi/8$, yielding $D(u)\sim 3u^4/(8\pi^2)$. The ratio to the neutral count grows as $9u/4$. The exponent from doubling u is 3 exactly from 0.2 to 0.4, 4.16143 from 0.5 to 1, and 4.000006 from 32 to 64. Threshold crossings can cause modest overshoot.

For comparison, the earlier magnetic clock has zero bare mass and the distinct count
$$
D_M(\omega)=\frac{\omega^3}{6\pi^2}+
\frac{1}{6\pi}\sum_{k=1}^{\infty}\sum_{n=0}^{\infty}
k\sqrt{[\omega^2-\alpha k(2n+1)]_+}.
$$
Landau levels quantize two base directions, with a degeneracy proportional to k and thresholds in squared frequency proportional to k. The high-frequency count is $\omega^5/(5\pi)$ to leading order. In the rotor all three base momenta remain free and the internal squared frequency grows quadratically with r. These comparisons count one scalar branch in each theory.

## Fixed lattice and order of limits

For the squared frequency less the rest term, the heat trace per base volume is
$$
Z(t)=h^{-3}\left[\int_{-\pi}^{\pi}\exp(-4t\sin^2(x/2)/h^2)\frac{dx}{2\pi}\right]^3
\sum_{r=0}^{p-1}\exp(-4t\sin^2(\pi r/p)/h^4).
$$
The spectral dimension $-2\,d\log Z/d\log t$ is twice t times the heat-weighted mean of $u^2$. Here t is a mathematical resolution parameter rather than the propagation time. For small h, moving from long to short heat times reveals four regimes.

* At $t\gg 1/\alpha^2$, nonzero r is suppressed and the base integral gives dimension three.
* At $h^2\ll t\ll1/\alpha^2$, each base direction and the internal sum supplies a factor proportional to $t^{-1/2}$, giving dimension four.
* At $h^4\ll t\ll h^2$, the base integrals approach one, while the internal sum still contributes $t^{-1/2}$. Only one dimension of mode growth remains. In this regime $D(u)\sim12u/(\pi h^3)$ when $1/h\ll u\ll1/h^2$.
* At $t\ll h^4$, all modes saturate, giving dimension zero and total count $p/h^3=12/h^5$.

For $h=1/1024$ the measured dimensions at $t=40,1,h^3,h^5$ were 3.00076, 4.0000004, 1.01183 and 0.00390. At the lattice transition $t=h^2$ there is an overshoot to 4.627. The factor $h^{-5}$ in the total number of states counts three directions resolved at h and one resolved at $h^2$. It does not imply a continuum exponent of five. Taking h to zero at fixed t removes the last two regimes.

The script evaluates the base integral by midpoint quadrature. For the internal factor it sums all indices or uses a resolved periodic quadrature multiplied by p when the peak spans many lattice samples. Reflection symmetry removes duplicates. The tail is omitted only beyond an exponent of 50, using the lower bound $\sin(\pi x)\ge2x$ on $0\le x\le1/2$. Doubling the angular resolution up to the full internal count changes the traces relatively by less than $10^{-10}$ in the tested cases. A separate centered logarithmic difference agrees with the analytic derivative within 0.002.

## Thermal implications under an additional assumption

Assume independent bosonic oscillators, zero chemical potential and thermal equilibrium across all accessible harmonics in units with $\hbar=k_B=1$. The thermal excitation energy density excluding the zero-point term is
$$
U(T)=\int \frac{\omega}{e^{\omega/T}-1}\,dD.
$$
At low T the rotor's rest mass gives $U\sim(T/(2\pi))^{3/2}e^{-1/T}$. The first doubled excitation adds a relative contribution asymptotic to $2m_1^{5/2}e^{-(m_1-1)/T}$. Relative to just the neutral massive oscillator, the full rotor energies are 1.01553, 1.77268, 11.76991 and 46.07011 times larger at T = 0.025, 0.1, 1 and 4. The original magnetic clock instead has a gapless neutral branch with low-temperature energy $\pi^2 T^4/30$.

Taking the continuum limit before the high-temperature limit, a count $C\omega^d$ gives energy $dC\Gamma(d+1)\zeta(d+1)T^{d+1}$. The rotor therefore gives $36\zeta(5)T^5/\pi^2$ and the magnetic clock gives $120\zeta(6)T^6/\pi$. At fixed small h in the intermediate range $1/h\ll T\ll1/h^2$, the rotor gives $2\pi T^2/h^3$ to leading order. For $T\gg1/h^2$ at fixed h it ultimately approaches $12T/h^5$, one unit of T per mode. No thermalization mechanism or physical temperature scale has been supplied.

For numerical continuum energies, integration by parts transfers the derivative to the Bose factor, avoiding divergent derivatives of the magnetic count at thresholds. Midpoint integration in $(\omega-m_0)/T$ uses 1,728 cells through 36. Comparing 768 cells through 32 changes every computed energy relatively by less than 0.00027. This sensitivity check gives no certified quadrature error. Run python3 run.py with the standard library. Results include normalized continuum counts, finite-lattice heat dimensions and continuum thermal estimates.
