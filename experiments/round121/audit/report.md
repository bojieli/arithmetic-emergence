# Independent slow-product audit

**The normalized signal stays nonzero through macroscopic time .8 in the specified averaged equation.** The weakest certified magnitude at .8 exceeds \(4.81529\times10^{-10}\). A receiver confined to the row y=0 does better, exceeding \(5.73197\times10^{-10}\). Both receivers require the axial origin and relative input phase. At a single fixed transverse site the same decoder succeeded on at most 13 of 25 labels in the complete q=1 sweeps.

## What was independently simulated?

We retained all 10×10×10 visible sites of an even repeated cover, including the fifth steps, and used the physical field size. Let \(\delta=2\pi/5\), \(\epsilon=1/d\), and decompose the departure from the checker as

\[
u(x,y,W,z)=m(x,y,W)+\operatorname{Re}[\psi(x,y,W)e^{i\delta z}].
\]

The on-site slope is uniform within the affine tube. Counter projection of a squared bond difference leaves the square of its neutral part plus half the squared modulus of the charged difference. The charged equation is linear at fixed neutral history. These facts close this representation exactly on the chosen input family. A directed step from i to j with counter increment r compares \(\psi_i\) against \(e^{ir\delta}\psi_j\). The reverse flux acquires the conjugate transport phase. The independent implementation accumulates undirected edge contributions, computes the neutral and charged equations separately, and uses \(b(s)=s/\sqrt{\epsilon^2+s^2}\). All fifth edges are included. Their contribution vanishes on exact copies of the five-site pattern. This checks the tile reduction and gives no independent large-volume limit.

For d=1,8,32, all pairs and missing inputs were checked at twists q=1,−1,0, with q=1 also at zero interaction. At d=128 only the column a=2 and omitted-A launches were checked. At \(T=.2\epsilon n=.8\), both full and row receivers read all 240 active records and stayed silent on all 240 controls at normalized threshold \(10^{-12}\). All outcomes survive a threshold of \(10^{-10}\). Across the shared frames through T=1.6 the largest discrepancy from [the scalar tile solver](../slow/protocol.md) in the full normalized complex harmonic was below \(4.09\times10^{-15}\). Repeated copies agreed in physical amplitudes within \(4.18\times10^{-17}\). The bound \(|m|+|\psi|\) stayed below .201, inside the unit tube.

## Phase, omissions and interpretation

With amplitude e=.1 in normalized units the two carriers are

\[
\psi_0/\epsilon=e\,[\mathbf1_{x=a,y=0}e^{i\alpha}+\mathbf1_{y=b}e^{i(\delta W+\beta)}]
\]

on residue coordinates. A common phase multiplies every ψ by one unit complex number and preserves m exactly. An A-only experiment has no W variation. A B-only experiment has a W translation equivalent to a common phase. Their neutral first harmonic vanishes identically. At zero coupling m stays zero.

Let \(Z=2\langle(m/\epsilon)e^{-i\delta W}\rangle\), where the average includes either all visible sites or the fixed row y=0. The shear \((x,y,z,W)\mapsto(x+a,y,z+qay,W-qab)\) maps a zero-column launch to the requested column. For either receiver

\[
Z(a,b,q;\phi)=e^{i\delta qab}Z(0,b,q;\phi),\qquad \phi=\beta-\alpha.
\]

Reflection \((x,z,W)\mapsto(-x,-z,-W)\) at a=0 conjugates Z and negates φ. Thus the aligned reference is real. For arbitrary relative phase the exact relation is \(Z(\phi+\delta)=e^{i\delta}Z(\phi)\). Only Fourier orders \(1+5j\) in φ can occur. A continuous pure phase law would require the higher aliases to vanish. The discrete translation proves no such property.

At d=8 a common .43-radian phase retained all 25 answers. Adding one fifth-turn to only B shifted all 25 answers by one residue. Adding π/7 to B also changed all 25 answers. The deviation from a pure continuous rotation was below \(4.7\times10^{-22}\) in these probes. An unknown axial origin produces the same exact ambiguity as an integer fifth-turn error in relative phase. Recovery from the summed neutral harmonic alone is impossible with unrestricted relative phase because a phase change can exactly offset a different product at fixed b.

## Where does the first joint term come from?

Write \(k=\kappa_0\epsilon^2\), \(C=12(1+\kappa_0)\), \(\lambda_W=4\sin^2(\pi/5)\). For the full receiver with aligned inputs the first microscopic update gives

\[
Z_1=.04\gamma k(1-k\lambda_W/C)\frac{e^2}{25}e^{i\delta qab}
\begin{cases}2&b=0,\\-1&b=\pm1,\\0&b=\pm2.\end{cases}
\]

Indeed only the two Y differences can carry a mixed initial gradient. The x differences of B and axial differences of A are zero. The two Y bonds leaving the A column give positive diagonal terms at b=0 and a negative off-diagonal term when B occupies the neighboring row. At distance two no initial edge contains both writes. The final neutral filter multiplies the full harmonic by \(1-k\lambda_W/C\). The maximum discrepancy was \(4.31\times10^{-23}\). Five of the 25 input pairs overlap, ten communicate across a direct link, and only the last ten require intermediate propagation.

## A certified small-time result

The proof below concerns the exactly tuned limiting equation. It does not estimate the continuum approximation error at finite ε. Let L be the unit-weight six-neighbor Laplacian on the 625-site twisted tile, P counter averaging, \(M_i(f)=\tfrac12\sum_{j\sim i}(f_i-f_j)^2\) and \((L_B f)_i=\sum_{j\sim i}(B_i+B_j)(f_i-f_j)\). With \(g=(1,\eta,\eta,1)\), \(\eta=1+.04(.2\log(84.79318771573914)-.8)\) and \(H=(1+1/\eta)^2/4\), use the envelope f normalized to g₀=1. The angle brackets below average over the four fast phases. Write \(s=Pf\), \(B_g=gs/\sqrt{1+g^2s^2}\). The equation checked was

\[
f''=\kappa_0 H\left\langle g^2\left[-Lf+\gamma\left(g(1+g^2s^2)^{-3/2}PM(f)+L_{B_g}f\right)\right]\right\rangle.
\]

The initial f is the real scalar launch divided by ε with aligned phases, and \(f'(0)=0\). The normalized harmonic is now \(Z=2\langle f e^{-i\delta W}\rangle_{\rm sites}\). Put \(A=\kappa_0H\langle g^2\rangle\), \(B=\gamma\kappa_0H\langle g^3\rangle\). The full harmonic after removing product phase begins with

\[
e^{-i\delta qab}Z(T)=\begin{cases}
Be^2T^2/25+O(T^4)& b=0,\\
-Be^2T^2/50+O(T^4)& b=\pm1,\\
-ABe^2T^4/300+O(T^6)& b=\pm2.
\end{cases}
\]

For the last case the neutral acceleration at zero is W-independent. The first change of the charged field is \(-ALT^2f_0/2\). Each of the two writes can propagate once into the intermediate row, giving two equal contributions to the mixed gradient. Equivalently the transverse matrix element of the squared twisted Laplacian at distance two equals the phase on that two-step path. The projected acceleration has mixed term \(-ABe^2T^2e^{i\delta qab}/25\). Integrating twice gives the factor 1/300. Neutral changes alone cannot generate a W harmonic at this order.

### Remainder bound and reproducible interval calculation

Continue the real scalar equations to complex time using squares, without complex conjugation. Inside \(\|f\|_\infty\le3,\|Pf\|_\infty\le.12\), the nonlinear acceleration has norm below .027. In detail, \(\|M\|\le108\), \(\|B_g\|<.13\), \(\|L_{B_g}f\|\le9.36\), \(g\le1.004\), \(|1+g^2s^2|^{-3/2}<1.03\) and \(\gamma\kappa_0H g^2<.00022\). The linear term has operator norm below 2.55 and commutes with P. Along any ray of length r the integral inequality for the second derivative bounds the neutral norm by \(.027[\cosh(\sqrt{2.55}r)-1]/2.55\), and the full norm by this expression plus \(.2\cosh(\sqrt{2.55}r)\). At r=1.6 both are strictly below .06 and 1.37 respectively. The bootstrap closes within the analytic domain, so the even Taylor series exists on that disk. Either harmonic has modulus below .25 there. Cauchy's estimate gives a tail through degree 40 bounded by

\[
.25\,(T/1.6)^{42}/[1-(T/1.6)^2]<7.6\times10^{-14}\qquad (0\le T\le .8).
\]

[bounds.cpp](bounds.cpp) encloses the coefficients in powers of \(X=T^2\) by widening each elementary binary64 operation outward with nextafter. Products with nonexact decimals are enclosed at input. The η interval is [1.00352172164823, 1.00352172164825]. For \(R=1+g^2s^2\) and \(V=R^p\), \(n V_n=\sum_{j=1}^n[(p+1)j-n]R_j V_{n-j}\), by differentiating. This computes both saturation factors. The exact vanishing coefficients below the leading order are removed symbolically. Horner evaluation encloses the remaining sign-adjusted polynomial on \(0\le X\le .64\), and the Cauchy tail is divided by the matching leading power before subtraction. Reversing x changes q to −q, and reversing x and y together changes b to −b at a=0. These symmetries reduce each receiver to nine interval runs.

For every residue a,b,q and \(0<T\le.8\), after removing the product phase the full harmonic is positive at b=0 and negative otherwise. The magnitude bounds are \(7.55\times10^{-8}T^2\) at b=0, \(3.34\times10^{-8}T^2\) at b=±1 and \(1.15\times10^{-9}T^4\) at b=±2. For y=0 alone the same signs hold with lower bounds \(1.86\times10^{-7}T^2,7.94\times10^{-8}T^2,1.35\times10^{-9}T^4\), respectively. Direct interval evaluation at T=.8 gives the tighter floors quoted above.

## What a local observer actually needs

A row average retains the x translation that enforces the phase. A fixed transverse point lacks that invariance. In the q=1 complete finite sweeps at d=1,8,32 the same decoder using W and z at just one fixed transverse point never exceeded 13/25. An exploratory scan of every nonempty x subset on y=0 found some three-column averages that worked across the tested cases, while no one- or two-column choice passed. These subset tests are empirical. They exclude neither other receiver designs nor local processing over additional time. Even the certified row averages require gathering five x positions, five axial samples and counter means. The experiments do not demonstrate an internally synchronized local observer. Physical signals scale with ε, so the limiting normalized bound gives no ε-independent instrument precision.

Run `sh replay.sh`. [constants.py](constants.py) independently checks the trigonometric, logarithm and bootstrap enclosures using rational arithmetic. Analysis reads the original `../slow/results.json` solely for the comparison. The interval output (`bounds.txt`) columns give row flag, q, b, leading coefficient endpoints, scaled tail, uniform lower bound after removing sign and leading power, and magnitude endpoints at .8. Checksums assume the same compiler and floating-point environment.
