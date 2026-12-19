# Can another winding destabilize a stationary Gaussian?

**Yes.** At unit amplitude, a winding-1 Gaussian without the internal spring has an exponentially growing perturbation in windings 0 and 2. Adding the spring excludes exponential growth in every other winding sector for this carrier. For winding 2 the same spring still permits growth in windings 1 and 3. The fixed-harmonic calculation in the pinning study excludes these perturbations by construction.

These are results for the linearized continuum equation. An exactly prepared harmonic remains invariant. Long-time nonlinear departure, the behavior of the Gaussian tails under finite perturbations and finite lattice effects require separate tests.

## A local equation with all windings

Let the periodic coordinate z have length 12 and let $D_x=\partial_x-y\partial_z/2$, $D_y=\partial_y+x\partial_z/2$. Write w for the third external coordinate, $a=0.1$, and $s=0$ or 1 for the spring coefficient. Use

$$
\Phi_{tt}=(D_x^2+D_y^2+\partial_w^2+s\partial_z^2)\Phi
-(1-a\log |\Phi|^2)\Phi .
$$

For $B=\pi r/6$ and $\rho^2=x^2+y^2$, the stationary rotating solution is

$$
\Phi_0=e^{i\omega t+iBz}G,\qquad
G=e^{-(\beta\rho^2+aw^2)/2},\qquad
\beta=\frac{a+\sqrt{a^2+B^2}}2,\qquad
\omega^2=1+a+2\beta+sB^2.
$$

Use the positive frequency. The derivative of the logarithmic force contributes $a[(1+\log G^2)\delta\Phi+e^{2i(\omega t+Bz)}\overline{\delta\Phi}]$. Thus the **linearized** problem splits exactly into pairs $r+d,r-d$ for integers $d\ge1$, in addition to the fixed sector $d=0$ studied separately. Higher orders need not respect this pair decomposition.

## Radial eigenvalue problem

In the frame rotating at $\omega$, use the upper coefficient and the conjugate lower coefficient as the two unknowns. In the physical field their angular factors are $e^{-im\theta}$ and $e^{im\theta}$. Let $\ell\ge0$ be the axial Hermite order, $\sigma=\pm1$, $p_\sigma=\pi(r+\sigma d)/6$ and $c_\sigma=\sqrt{a\beta+p_\sigma^2/4}$. The operator for time dependence $e^{i\zeta t}$ has off-diagonal entries $-a$ and diagonal entries

$$
P_\sigma(\zeta)=-\partial_\rho^2-\rho^{-1}\partial_\rho
+m^2/\rho^2+c_\sigma^2\rho^2+\sigma m p_\sigma+
s(p_\sigma^2-B^2)+2a\ell-2\beta-a
-2\sigma\omega\zeta-\zeta^2 .
$$

Indeed $-\partial_w^2+a^2w^2$ contributes $(2\ell+1)a$, and the magnetic angular derivative gives the signed m term. Complex roots occur in conjugate pairs. Their imaginary magnitude is the growth rate.

The radial oscillator eigenvalues are $2c_\sigma(2j+1+|m|)$, $j\ge0$, by substituting associated Laguerre polynomials times $\rho^{|m|}e^{-c_\sigma\rho^2/2}$. Since $2c_\sigma>|p_\sigma|$, the angular contribution above the radial ground state is nonnegative. Define

$$
u_\sigma=2c_\sigma+s(p_\sigma^2-B^2)-2\beta-a.
$$

## A uniform positive bound for winding 1 with the spring

For $r=s=1$ both $u_\sigma$ are minimized over $d\ge1$ at $d=1$. Using those minima, choose $z_0=(u_+-u_-)/(4\omega)=0.325883$ approximately. At this real frequency the entire operator has lower bound

$$
P(z_0)\ge[(u_++u_-)/2-z_0^2-a]I>0.0658 I .
$$

For any candidate eigenvector the scalar quadratic obtained by taking its expectation in $P(\zeta)$ has real coefficients, negative leading coefficient and positive value at $z_0$. Both roots are real. This excludes exponentially growing normal modes for all $d\ge1,m,\ell$. In the frame shifted by $z_0$ the velocity term is skew-Hermitian and $P(z_0)$ supplies a positive conserved linear energy. For the neutral carrier $r=0$ the same argument works at zero shift with either spring setting, since $2\sqrt{a^2+(\pi/6)^2/4}-4a>0$.

## Certifying instabilities without a radial cutoff

Take $d=1,m=\ell=0$. Project each radial sector onto its **own** normalized oscillator ground state. Their overlap satisfies $S^2=4c_+c_-/(c_++c_-)^2$. The ground block has diagonal $x(\zeta)=u_+-2\omega\zeta-\zeta^2$, $y(\zeta)=u_-+2\omega\zeta-\zeta^2$ and off-diagonal $-aS$. Its determinant is $f=xy-a^2S^2$.

For a complex center z and radius $R=0.01$, let x, y and their primes below denote evaluation at z. Put $X=|x|+|x'|R+R^2$ and likewise Y. On the circle the linear term of the determinant expansion dominates all others if

$$
L=|f'|R-|f|-|x'y'-x-y|R^2-|x'+y'|R^3-R^4>0 .
$$

Then the determinant has exactly one zero inside by Rouché's theorem, and on the boundary the least singular value of the ground block is at least $L/\sqrt{X^2+Y^2+2a^2S^2}$, using the determinant and Frobenius norm.

All higher radial levels are separated by at least one spacing $4c_\sigma$. On the closed disk the complement is invertible with inverse norm at most $1/H$, where $H=\min(4c_+-X,4c_--Y)-a>0$, by a Neumann bound on the off-diagonal coupling. The norm joining ground and complement is $a\sqrt{1-S^2}$. Eliminating the complement changes the ground block by at most $a^2(1-S^2)/H$. If this is below the boundary singular value, continuously turning on that analytic correction preserves the zero count. The full operator then has a nonreal eigenfrequency inside the disk and its conjugate supplies the growing mode.

* For $r=1,s=0$ use $z=0.143+0.03155i$. The singular value bound exceeds 0.01714 and the correction is below 0.00516.
* For $r=2,s=1$ use $z=0.42582+0.025365i$. The bound exceeds 0.02229 and the correction is below 0.00129.

Both disks avoid the real axis. The centers were selected from numerical exploration. The proof of existence is independent of its accuracy. The script checks the inequalities using integer interval endpoints in units of $10^{-18}$, starting with $3.141592653589793238<\pi<3.141592653589793239$.

## Numerical comparison

A common radial Laguerre basis of scale b gives oscillator diagonal $(2b+\Delta)(2j+1+|m|)$ and neighboring entry $-\Delta\sqrt{(j+1)(j+1+|m|)}$ with $\Delta=(c_\sigma^2-b^2)/b$. The code solves the resulting quadratic eigenvalue problem by companion linearization. It scans 2,160 blocks over $r=0,1,2,3,5$, both spring settings, offsets 1 through 6, angular orders −4 through 4 and axial orders 0 through 3. It retains ten radial functions per sector and recomputes growing candidates with 28. The two certified rates are 0.03155318 and 0.02536488. The scan also finds growth for $r=2,s=0$ at **offset 2**, about 0.02563. Absence of growth in a truncated scan alone is inconclusive.

An independent time evolution uses the laboratory frame for $d=1,m=\ell=0$. It seeds only the upper sideband with G and velocity $i\omega G$, allowing the lower sideband to develop. A cell-centered radial flux difference on $0<\rho<14$ uses zero central flux and a zero exterior ghost value. The centered time step is one quarter of radial spacing. The norm is the square root of the sum of both sideband intensities integrated with radial weight. Least squares fits its logarithm at integer times 150 through 300.

* For $r=1,s=0$, spacings 1/8, 1/16 and 1/32 give slopes 0.0315155, 0.0315439 and 0.0315509.
* For $r=2,s=1$, the slopes are 0.0253918, 0.0253720 and 0.0253670.
* For $r=1,s=1$, the largest sampled norm gain on the finest grid is 1.298 or less. The analytic bound establishes stability against these linear perturbations independently of this finite run.

Run `python3 run.py` with C++17 and system LAPACK or macOS Accelerate. The JSON records the interval checks, spectral candidates, basis variations and time fits. Linear growth is not itself a quantitative prediction of the saturated field. In particular the logarithm has an unbounded derivative near the vacuum, and a perturbation with a broader Gaussian tail need not remain uniformly small relative to the carrier.
