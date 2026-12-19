# Is a period of five too small?

Five residues can demonstrate a noncommuting shift. They cannot establish convergence in the hidden coordinate. There are three different ways to increase the period. One repeats the original calculation exactly, another weakens the magnetic field, and a third samples more internal phases at fixed flux while changing graph connectivity. The distinction matters most near zeros of the real carrier, where the logarithmic force is least smooth.

## Which period does the experiment see?

Let Y advance y and add $cx$ to z modulo p. The X and W steps are ordinary. A complex harmonic $e^{2\pi i r z/p}$ acquires phase $2\pi cr/p$ around a unit square. An a by b rectangle gives that angle multiplied by ab. The smallest positive rectangle area returning the phase to unity is
$$
P_{\mathrm{loop}}=\frac{p}{\gcd(p,cr)} .
$$
For a real tag use cosine and sine, and include a neutral carrier. The number of distinct residue samples is $P=p/\gcd(p,r)$. Both initial frames repeat every P sites. Each graph shift commutes with translation by P, and the nonlinear force acts pointwise. Consequently every later frame repeats with period P, even if higher harmonics are generated. Equivalently, after indexing the phase samples by $j=(r/\gcd(p,r))z\bmod P$, a Y step shifts j by $c(r/\gcd(p,r))x$ modulo P.

* With $p=5m,r=m,c=1$, the evolution is exactly m repeated copies of the original five-residue pattern. Raw sums scale with m, while normalized measurements agree. Increasing storage here offers no convergence test.
* Changing c by a multiple of P is invisible to the entire repeated field. A unit square distinguishes other c values if a phase-sensitive probe of the input harmonic is available. When $c=0\bmod P$ the dynamics on these data agree with the flat graph. A neutral field has P = 1 and is completely insensitive to the twist. This equivalence applies to the supplied preparation, not arbitrary inputs.
* With $r=c=1$ and unit base spacing, increasing p weakens the flux as $2\pi/p$. Holding a nonzero physical field at fixed r during true base refinement would instead require $p h^2$ fixed for transverse spacing h. Changing the W spacing alone does not achieve this.
* With $p=5m,r=1,c=m$ the loop period stays five while the preparation has p phase samples. The graph splits into m components indexed by z modulo m. Each carries a five-point calculation with a different initial phase. This is a diagnostic ensemble, not a connected large-period realization with the same twist.

## Propagation in the full real update

Use a W-independent field on the six-neighbor graph. The W differences vanish exactly. Keep all x,y and residue sites, including any nonlinear harmonics. For the positive and negative X,Y neighbors apply the centered time update with step 0.2 and acceleration
$$
F(u)=\Delta_{XY}u-u+0.1u\log\max(u^2,10^{-100}).
$$
The two input frames at zero and one step earlier sample
$$
u=e^{-0.06(x^2+y^2)}
\left[\cos(1.1t)+0.01\cos(2\pi r z/p+1.3t-0.55x)\right]
$$
inside the square $|x|,|y|\le12$ and zero outside. The tag has an imposed phase ramp. The simulation grows the active region by one site per tick, giving the infinite-base result through the reported times. There is no fitted initial slope or matched-energy adjustment.

Project u and its centered time difference onto the launched complex residue harmonic using normalized sums. The tag center is the centroid of the sum of the two squared magnitudes. It need not coincide with the energy center of the whole field. The table gives the tag center at time eight. The final column describes the scaled-harmonic control $r=p/5,c=1$.

|p|Fixed $r=c=1$|Flat $r=1,c=0$|Fixed phase $r=1,c=p/5$|Repeated five-sample field|
|---:|---|---|---|---|
|5|(−0.16655, 0.09235)|(2.57897, 0)|(−0.16655, 0.09235)|(−0.16655, 0.09235)|
|10|(0.23843, −1.11702)|(2.58035, 0)|(−0.16621, 0.09167)|(−0.16655, 0.09235)|
|20|(1.39424, −1.76393)|(2.58036, 0)|(−0.16614, 0.09163)|(−0.16655, 0.09235)|
|40|(2.24670, −1.18857)|(2.58033, 0)|(−0.16613, 0.09164)|(−0.16655, 0.09235)|
|80|(2.49821, −0.64347)|(2.58032, 0)|(−0.16612, 0.09164)|(−0.16655, 0.09235)|
|160|(2.55999, −0.32792)|(2.58032, 0)|(−0.16612, 0.09164)|(−0.16655, 0.09235)|

The repeated runs agree in all recorded normalized observables to within $1.35\times10^{-11}$. In contrast, changing p from five to 160 at $r=c=1$ moves the endpoint by about 2.76 sites. The different signs of Y at different periods are observations at one time, with no inference of a monotonic orbit angle. At p = 20, reversing r reverses Y while preserving X. For r = 4, changing c from 1 to 6 gives identical traces. For r = 1 that same change moves the endpoint from (1.39424, −1.76393) to (−0.05087, 0.19930). All residue-independent control traces agree between twisted and flat graphs.

An additional connected control takes $r=p/5+1,c=1$. At p = 40, 80 and 160 the tag is primitive. The X,Y endpoints are (−0.24561, 0.22975), (−0.20134, 0.14719) and (−0.18816, 0.12191). Its phase approaches the original phase but the preparation is not a repeated copy.

## Where five phase samples matter

Test the nonlinear force alone on a local carrier C and small real tag $\epsilon\cos t$ with $\epsilon=0.01$. For P equally spaced phases $t_j=\phi+2\pi j/P$, examine the in-phase coefficient
$$
A_P(\phi)=\frac{2}{P}\sum_j 0.1\,u_j\log(u_j^2)\cos t_j,\qquad
u_j=C+\epsilon\cos t_j .
$$
Compare to the angular integral. At $C=1$, expanding $(1+v)\log(1+v)$ gives the first five-sample alias from the fourth power of v. Its leading magnitude is $0.2\epsilon^4/(12\cdot8)$. At $C=0$ the in-phase integrand is π-periodic, so five and ten samples agree exactly for every initial phase.

More precisely at zero carrier the continuous coefficient is $0.1\epsilon[2\log\epsilon+1-2\log2]$. For $P\ge3$ put $K=P/\gcd(P,2)$. The maximum in-phase discrepancy is
$$
\max_\phi |A_P(\phi)-A_\infty|
=0.2\epsilon\sum_{j\ge1}\frac1{jK((jK)^2-1)} .
$$
To see this, expand $\log(4\cos^2 t)$ by taking the real part of twice the power series of $\log(1+\rho e^{2it})$ as $\rho$ approaches one from below. Multiplication by $2\cos^2 t=1+\cos 2t$ gives coefficient $2(-1)^k/[k(k^2-1)]$ at $\cos(2kt)$ for $k\ge2$. The resulting series is absolutely convergent. Only multiples of K survive discrete averaging, and $\phi=\pi/2$ aligns every surviving term. Thus the worst error decays as $K^{-3}$.

|Distinct samples P|Maximum absolute in-phase force error at a carrier zero|
|---:|---:|
|5 and 10|$1.99234\times10^{-5}$|
|20|$2.42506\times10^{-6}$|
|40|$3.01164\times10^{-7}$|
|80|$3.75845\times10^{-8}$|
|160|$4.69617\times10^{-9}$|

The corresponding error for P = 5 at unit carrier is only $2.08348\times10^{-11}$. This comparison uses 200 offsets per period, the analytic zero-carrier integral and a 4,096-point unit-carrier reference. It isolates an aliasing mechanism. It does not assign an error bar to a fitted moving clock rate.

## Numerical scale and scope

At $p=20,r=1$ the endpoint changes to (1.44834, −1.72989) as the time step decreases from 0.2 to 0.05. For $r=4$ it becomes (−0.14390, 0.05875). The two sampled initial frames vary with step size. The maximum sampled fractional variation of the energy diagnostic $\langle\dot u^2-uF(u)+0.1u^2\rangle$ over these tagged runs falls from about 1.8% to 0.11%. Fine numerical differences at a single step should therefore be interpreted cautiously. The exact repeated-pattern and blindness statements are independent of time discretization.

Run python3 run.py with a C++17 compiler. The script builds wave.cpp temporarily. The 37 configurations list p, r, c, steps per time unit, ticks and tag amplitude. Each trace records time, tag X and Y, projected tag weight, neutral weight, remaining harmonic weight, the energy diagnostic normalized by p, and central tag cosine and neutral amplitudes. This is a transverse sensitivity test in one invariant subspace. It does not replace a three-dimensional transport and clock-rate study.
