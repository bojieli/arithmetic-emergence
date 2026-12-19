# Can an astronomical number of sites or sources undo screening?

An exact finite-volume calculation gives a negative answer for the stationary density mechanism of the original first-order rule. In a periodic box with $1.2\times10^{27}$ sites per side and twelve internal residues, the longest nonconstant axial mode has only $1.371\times10^{-53}$ of the response of a Poisson field. The box contains $2.0736\times10^{82}$ graph vertices. We evaluated formulas at that size. We did not evolve that many degrees of freedom.

We also distributed a fixed total source equally over about $8\times10^{54}$ base sites in a cube of radius $10^{18}$. At a surrounding surface whose first exterior layer lies eight lattice steps from the source cube, total outward flux was at most $8.589\times10^{-23}$ of the source strength. The corresponding Poisson flux was within $5\times10^{-27}$ of unity. This comparison uses a physical gradient observable insensitive to uniform shifts of the potential. The nonlinear comparison at the end extends the exponential upper bound to finite nonnegative sources on a positive stationary branch.

## Model and normalization

Use unit spacing, periodic side N divisible by 12, and the six-neighbor graph of round 10. An X step increments x, a Y step increments y and adds x to the central residue modulo 12, and a W step increments w. L is the positive graph Laplacian, degree minus adjacency. Apply a real, externally imposed, time-independent potential $-S$ to measure the response in
$$
i\dot\psi=L\psi+(|\psi|^2-1-S)\psi .
$$
At first order about $\psi=1$ the stationary real amplitude response u solves $(L+2)u=S$. The density change is $2u$ at this order. All ratios normalize to the amplitude response. The source is a diagnostic. There is no self-generated source law in this calculation.

For point values we use fields independent of the central residue. The graph then reduces to the periodic cubic lattice. More generally, averaging over the internal residues always gives the same linear cubic equation for the averages, since an edge only permutes residues. We normalize the sum of the averaged source over the base to unity and average the flux over residues. The ratio of actual total flux to actual total source is identical. The quantity counted here is graph vertices, distinct from the number of possible configurations of a field on them.

The periodic Poisson equation $Lv=S$ is inconsistent when S has nonzero sum. We instead impose $Lv=S-N^{-3}$ on the base and choose v of mean zero. For the screened equation the spatial mean of u is $1/(2N^3)$. At fixed total norm one may project out this mean at linear order via a uniform frequency adjustment. This subtracts a constant from u and leaves every gradient and every nonzero mode unchanged.

## Large boxes at fixed microscopic rule

Take the longest nonconstant axial mode, constant in the internal direction. Its eigenvalue is $K=4\sin^2(\pi/N)$. The screened susceptibility divided by the Poisson susceptibility is
$$
\frac{K}{K+2}\sim\frac{2\pi^2}{N^2}.
$$
The same formula applies to any eigenvalue K. Larger boxes permit longer wavelengths at which the response falls even further below the Poisson value. Any other internal modes of lower eigenvalue would only strengthen the suppression.

For explicit point comparisons write $G_s(r)$ for the periodic axial kernel of $L+s$, removing the zero mode for $s=0$. At transverse momenta $2\pi j/N,2\pi k/N$ define
$$
h=s+4\sin^2(\pi j/N)+4\sin^2(\pi k/N),\qquad q=2\,\mathrm{asinh}(\sqrt h/2).
$$
For positive h, summing all one-dimensional images gives the contribution
$$
\frac{e^{-qr}+e^{-q(N-r)}}{2\sinh q(1-e^{-qN})},\qquad 0\le r<N.
$$
When h vanishes the mean-zero cycle inverse instead contributes $(N^2-1)/(12N)-r(N-r)/(2N)$, as verified by taking the second difference and averaging. Average these contributions over the $N^2$ transverse momenta. At r = 8, $4\pi rG_2$ was 0.00002873168 on side 24, then 0.00002873132 on sides 48 through 1536. For the mean-zero Poisson kernel the corresponding values at sides 24, 48 and 1536 were 0.14946, 0.54136 and 0.98933. These point potentials use the stated convention for their additive constants.

There is an upper bound on the periodic correction to the unprojected screened kernel. On the infinite lattice put $a=\mathrm{acosh}(2)$, $b=e^{-a}=2-\sqrt3$. Summing the positive kernel over two coordinates leaves the one-dimensional marginal $b^{|x|}/(2\sinh a)$ by the difference equation. At an axial separation r, every nontrivial periodic image lies beyond or at distance $N-r$ along at least one coordinate. The union of these three marginal tails bounds the total positive correction by
$$
0\le G_{2,N}(r)-G_{2,\infty}(r)\le\frac{3b^{N-r}}{\sinh a(1-b)} .
$$
For the fixed-mean response the additional uniform subtraction must be included separately.

## A flux law for any number of sources

Choose any nonnegative source supported on the cube $[-R,R]^3$. Sum the potential difference from inside to outside across all edges leaving a region D enclosing the source. This gives $F=\sum_D Lu$ by cancellation of interior edges. In the unprojected screened case $\sum u=1/2$, so $F=2\sum_{D^c}u$. In the Poisson case $F_0=1-|D|/N^3$. The same screened flux holds after mean projection, using the original unprojected u in the exterior sum.

Let $M=R+d-1$, $2M+1<N$. For the cube $[-M,M]^3$, any contribution to the exterior must travel at least d along one coordinate even after choosing the nearest periodic image. Positivity and the one-dimensional marginal therefore give the distribution-independent bound
$$
0\le F_{\mathrm{cube}}\le \min\left(1,\frac{6 b^d}{\sinh a(1-b)}\right).
$$
This is at most $1.258\times10^{-4}$ at d = 8 and $2.360\times10^{-18}$ at d = 32. Arbitrarily many weak positive sources of fixed total strength obey the same bound. Multiplying the total strength scales both linear fluxes equally.

For a sharper test take uniform weights on the source cube. Set $w=2R+1$ and $h=2M+1$. Sum the one-dimensional periodic kernel over x outside the slab $|x|\le M$ and average over starting positions $[-R,R]$. The two geometric sums give
$$
F_{\mathrm{slab}}=
\frac{2b^d(1-b^w)(1-b^{N-h})}
{w\sinh a(1-b)^2(1-b^N)} .
$$
The cube exterior is a union of three slab exteriors. Thus $F_{\mathrm{slab}}\le F_{\mathrm{cube}}\le3 F_{\mathrm{slab}}$. For Poisson the exact slab and cube fluxes are $1-h/N$ and $1-(h/N)^3$. At d = 8 in the largest box, the screened slab flux fell from $4.1913\times10^{-5}$ for one source to $2.8613\times10^{-8}$ for 8,012,006,001 sources and $2.8627\times10^{-23}$ for about $8\times10^{54}$ sources. The extra suppression comes from the decreasing fraction of sources near the surface. Splitting the same strength into multiple sources at one point would leave the linear field unchanged.

## The nonlinear positive stationary branch

Take a real, strictly positive stationary solution at the original reference frequency, with $0\le S\le\sigma$. At a minimum the Laplacian is nonpositive and at a maximum it is nonnegative. Consequently $1\le\psi\le\sqrt{1+\sigma}$. For $u=\psi-1$ the exact stationary equation gives
$$
(L+2)u=S(1+u)-3u^2-u^3,\qquad
0\le u\le \sqrt{1+\sigma}\,(L+2)^{-1}S.
$$
The inequality uses the entrywise positive inverse from the convergent adjacency series. A positive solution exists on the finite graph. Iterate the stationary equation in u by moving adjacency and the nonlinear terms to the right and adding $3\sigma u$ to both sides. Divide by $8+3\sigma$. The resulting update preserves order on $[0,\sqrt{1+\sigma}-1]$ since $6u+3u^2\le3\sigma$ there. Zero is a lower solution and the upper constant an upper solution, so iteration from zero increases to a fixed point.

Outside all sources $-Lu=(1+u)(2+u)u$. Summing there bounds the exact outward amplitude flux by
$$
F_{\mathrm{nonlinear}}\le
\frac{(1+\sigma)(1+\sqrt{1+\sigma})}{2}\,F_{\mathrm{linear}}
$$
for the identical source, regardless of the number of graph vertices. This compares amplitude gradients. Local density deviations obey $|\psi|^2-1=(2+u)u$ and inherit exponential localization for bounded σ. This argument makes no claim for nonuniform phase, a changed stationary frequency, sign-changing fields, long-range correlations in a dynamical state or other possible channels for gravity.

## Checks and reproduction

Run python3 run.py with the standard library. A direct three-dimensional Fourier sum at sides 12, 24 and 48 agreed with the axial reduction within $1.2\times10^{-16}$ absolutely. Independent sums of Fourier gradients in 126 slab cases differed from the closed forms by less than $3.6\times10^{-14}$ absolutely. At extreme separations the script stores base-ten logarithms rather than underflowed fluxes. Some Poisson ratios round to one in binary64.

As a separate finite-amplitude check we solved the nonlinear equation on side 192 with transverse translation symmetry, a uniform source slab of radius 0, 2 or 16 and source sum per column 0.0001, 0.01 or 0.1. We used 300 relaxed iterations with diagonal shift two, which exceeds $3\sigma$ in these trials. For distances 1, 8 and 32 the 27 nonlinear to linear flux ratios ranged from 0.99399 to 1.00490, with maximum stationary residual below $3\times10^{-17}$. Residuals are numerical consistency checks. The comparison inequalities establish the volume-independent result separately.
