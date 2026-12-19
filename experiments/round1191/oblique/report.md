# R1191 · How unequal slopes change the fastest oblique branch

**At fixed total slope .5 the most permissive geometry puts all the strain along one axis and lets the wave travel obliquely.** For B=.95 and the H₅ graph, at exchange rate r=Ωh=.4 an upper-branch wave reaches .98301055, above the relaxed speed √B=.97467943. Every axial wave and every wave on a background with the same total slope evenly distributed across three axes stays at or below √B at this rate.

The table brackets the largest r admitting any group speed strictly above √B. Endpoints are outward bounds from exact arithmetic. For all rows r below the lower endpoint admits a faster wave, and r above the upper endpoint excludes one in this principal model.

| Background slope | Allowed propagation | Lower | Upper |
|---|---|---:|---:|
| (.5,0,0) | Axial | .37828251 | .378283 |
| (.5,0,0) | Any direction | .44575389 | .44575390 |
| Any allocation of total norm .5 | Any direction | .44575389 | .44575390 |
| (.5,.5,.5)/√3 | Any direction | .35063089 | .350631 |
| (.5,.5,.5) | Any direction | .65520454 | .65520455 |

The last row spends three times the squared slope budget. At r=.5 in that setting a diagonal witness has speed above 1.00168 while every axial branch is bounded by √B. This checks the distinction in [R1190](../../round1190/diagonal/protocol.md). Here we study the homogeneous short-wave principal approximation of [R1188](../../round1188/front/report.md), with a separate compensated edge oscillator for each spatial axis. Internal on-site curvature is lower order in lattice time for bounded physical backgrounds as h→0 at fixed r. The estimates concern group velocities of plane-wave branches. They do not establish a support front or nonlinear packet stability.

## Matrix and full angular derivative

Let Gᵢ=exp(ikᵢ)−1, dᵢ=2sin(kᵢ/2), D²=Σdᵢ², c=√B, aᵢ=μsᵢ² with μ a positive internal eigenvalue. Signs of slopes can be absorbed into the edge basis. In each contrast sector the four-coordinate Hermitian stiffness has top-left entry BD²+Σaᵢdᵢ², lower-right r²I₃ and lower-left vector (r√aᵢ Gᵢ). Two eigenvalues are flat at r². For the other two, x=ω² obeys

    x²−[r²+BD²+Σaᵢdᵢ²]x+Br²D²=0.

The neutral mean mode has ω=cD and speed at most c. For D>0 let uᵢ=dᵢ²/D², βᵢ=aᵢ/B, β=Σuᵢβᵢ and ρ=x/(x−r²). When β>0 the upper root has ρ>1 and the lower root ρ<0. Write L=1+βρ. The quadratic becomes x=BD²L. In particular L>0 and

    D² = r²ρ/[B(ρ−1)L].
    ∂ω/∂kᵢ = c (dᵢ/D) cos(kᵢ/2) (1+ρβᵢ) √L /(1+βρ²).

The derivative follows by implicit differentiation of x=BΣdᵢ²(1+ρβᵢ), keeping all three components independent. Differentiating only along the wave normal loses the variance term in

    ‖∇d ω‖²/B = L [L² + ρ² Varᵤ(βᵢ)]/(1+βρ²)².

The lattice multiplies each squared derivative component by 1−dᵢ²/4. On the lower branch 0<L<1. Since Varᵤ≤β max βᵢ and max βᵢ<.239 here, the numerator is at most 1+2βρ², so the lower speed never exceeds c. This argument allows max βᵢ≤2.

For either branch a separate rate-independent bound is √(B+max aᵢ). Indeed ω is a singular value of the matrix mapping (u,y) to (c d u, diag(√a)d u+r y) after removing spatial phases. The operator norm of its directional derivative in a unit wavevector direction is at most that bound. Singular values are Lipschitz in operator norm. Taking d along the largest-strain axis with r≪D≪1 asymptotically saturates this bound on the upper branch as r→0.

## Why one strained axis suffices

Fix T=Σβᵢ, pᵢ=βᵢ/T, q=Σpᵢuᵢ, η=D²/4. At given q, T, ρ>1 and r, L and η are fixed. Maximizing the squared speed amounts to maximizing

    Σᵢ uᵢ(1−ηuᵢ)(1+A pᵢ)²,    A=Tρ.

Replace p by (1,0,0) and u by (q,(1−q)/2,(1−q)/2). This preserves q and is feasible. Indeed q lies between the smallest and largest original uᵢ, and the other two new entries are no larger than the original maximum. Thus ηuᵢ≤1 remains true. Each coefficient of the quadratic in A weakly increases.

* For the constant term use Σuᵢ²≥q²+(1−q)²/2. For every j, Σuᵢ²≥uⱼ²+(1−uⱼ)²/2 by Cauchy. Average using p and apply convexity.
* For the linear term use Σpᵢuᵢ²≥q².
* For the quadratic term the gain is Σᵢ≠ⱼ pᵢpⱼuᵢ(1−ηuⱼ)≥0.

This is an exact rearrangement, without optimizing over a sampled sphere. It compares a **given** unequal background to a possibly different uniaxial one, so it need not produce the maximizing wavevector for a prescribed generic slope. For equal slopes the factor 1+ρβᵢ is common and Σuᵢ² is minimal on the diagonal. The squared rate threshold is then three times the one-dimensional value for the same per-axis slope.

## Exact rate bracket

After rearrangement let h₀=ρ−1. Substituting the derivative formula and collecting powers of r gives speed above c precisely when the wave is feasible and

    r² < N₀/D₀,
    N₀ = 4B qT h₀ [3+(T−2+2qT)ρ+qT²ρ²−qTρ³],
    D₀ = q²(1+Tρ)²+(1−q)²/2.

For fixed q,ρ,T, decreasing r preserves feasibility and increases the lattice speed, which justifies a threshold. For ρ≥2 and T≤.239 the bracket in N₀ is negative. Its first two terms grouped as 3+(T−2)ρ are negative, and the remainder qTρ(2+Tρ−ρ²) is nonpositive. Only the box 0≤q,h₀≤1 and 0≤T≤μmax/(4B) needs checking. For the axis restriction take q=1. For the equal cases also take q=1 but use three times N₀ and the **per-axis** T bound.

The [certificate](certify.py) first brackets μmax between .9045084971 and .9045084972. The lower value follows from the abelian mode (2,2) with eigenvalue (5+√5)/8. For the upper value the exact integer matrix proportional to .9045084972 I−M has strictly positive leading pivots by fraction-free elimination. This checks the upper bound independently of floating-point eigensolvers.

For proposed upper bound R the polynomial R²D₀−N₀ has coordinate degrees at most (2,4,3). The script evaluates it by rational tensor interpolation in the Bernstein basis and multiplies by a common positive denominator. Positive coefficients certify positivity throughout a box. A coordinate with differences all of one sign can be collapsed at its minimum face, since those differences are proportional to derivative coefficients. Otherwise exact midpoint subdivision continues. The general case closes after 97 visited boxes at depth at most 27. This is a sufficient upper bound even if infeasible lattice points are included.

For the lower bound set q=.503706 and h₀=.32716632 on the top internal mode. Evaluating N₀ at the lower graph bound and D₀ at the upper gives a ratio above .44575389². Both are increasing in T there since ρ<1.5. The witness is feasible since r²ρ<4B h₀ already at r=.446. For the axial and equal witnesses the same test uses h₀=.31870795 or .27251164 as listed in the code, with diagonal feasibility D²<12 for three identical slopes. In particular at r=.5 with each sᵢ=.5 and ρ=1.31870795,

    ‖∇k ω‖² = B(1+Tρ)³(1−D²/12)/(1+Tρ²)² > 1.00168².

Here T denotes the single-axis ratio μ/(4B). See exact checks (`certified.log`).

## Crossings and independent tests

At β=0 there is no coupling in the chosen propagation direction. The dispersive frequency is cD and the others r. At cD=r the sorted roots are nondifferentiable. The exact splitting of the two nonflat frequencies is

    ω₊−ω₋ = √[(cD−r)² + Σaᵢdᵢ²].

Near a crossing, for an increment δd, put z=c(d/D)·δd and w²=Σaᵢδdᵢ². First-order shifts are (z±√(z²+w²))/2. The radial direction and strained axes are orthogonal there. Since max aᵢ≤B, z²+w²≤B‖δd‖², so each directional shift has magnitude at most c‖δd‖. The lattice cannot enlarge this. At D=0 the acoustic cone has slope c. Consequently exact crossings hide no faster branch. Approaching a crossing in different directions can give different limiting group velocities. The code avoids attributing a unique gradient at the crossing.

A [separate direct check](check.py) used centered finite differences of the extreme eigenfrequencies of the complex 4×4 matrix. Over 1,300 generic wavevectors and slopes spanning every positive graph eigenvalue, maximum absolute derivative discrepancy was 2.48×10⁻¹⁰ or less. With axial strain (.5,0,0), μ maximal and r=.4, the witness k≈(.600488,.374119,.374119) has upper group vector (.805752,.398167,.398167), magnitude .98301055. The centered derivative error was below 3×10⁻¹¹. The two transverse components matter. Near a transverse crossing the measured gap decreased from .004755 to 4.76×10⁻⁹ as the strained component of d fell from .01 to 10⁻⁸.

For a generic prescribed distribution of squared strain (.6,.3,.1) times .25, numerical optimization on the largest eigenvalue gave a threshold near .373313 with u≈(.437727,.319595,.242679). This particular estimate has no interval certificate. The [exploratory optimizer](optimize.py) uses finite search windows and excludes their boundaries. Its raw lower-branch maxima can sit below c because D=0 is excluded. The upper brackets in the table rely on the exact polynomial test.

Run `sh replay.sh` with the R408 Python environment or set PYTHON to one with NumPy and SciPy. See [protocol](protocol.md), random and near-crossing checks (`check.log`) and numerical searches (`initial.log`).
