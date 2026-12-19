# Locality, gauge symmetry and two linear polarizations

On the bridge graph the shortest loop that can supply the missing planar stiffness has length $N_p=2\lceil2\sqrt p\rceil$. This bound is sharp for positive energies built from separately gauge-invariant loop signals. The 4p-step word in the earlier construction can be shortened. If only the total quadratic energy must be gauge invariant, an important qualification appears. A fixed-range construction can evade that length bound by allowing increasingly large coefficients. The last two sections establish both sides of this qualification.

## A sharp obstruction for local loop signals

Use real scalar edge potentials, the gradient gauge, translation-invariant coefficients, unit kinetic energy on transverse modes and no velocity-dependent couplings. For a closed word C let $J_C$ sum oriented edge potentials along the word. First restrict to fields constant on the center. A transverse wave along X polarized in Y has Y component $e^{ikx}$. Its loop amplitude is exactly

$$
J_C(k)=\sum_{Y\text{ steps}} e^{ikx}\Delta y
=ik\,A_{xy}(C)+O_C(k^2),\qquad A_{xy}(C)=\sum x\,\Delta y.
$$

Use both signs of Y. The constant term vanishes by closure. The area is zero modulo p. With a east and a west steps and b steps of each Y sign, the span is at most a, so the absolute area is at most ab. This is less than p below length $N_p$. W steps only reduce the available budget. Therefore every such signal on this trial wave is $O(k^2)$. A finite sum of squared magnitudes, or any fixed bounded quadratic mixing of these signals, has energy $O(k^4)$. By the Rayleigh principle at least one transverse frequency is $O(k^2)$ along X. Neither anisotropy nor a large finite prefactor can turn it into a second positive linear speed as k tends to zero at fixed p.

The same statement applies to individually gauge-invariant linear rows supported inside graph balls of radius R with $2R+1<N_p$. Each such row is a divergence-free finite edge chain. Close each of its edges with paths from the ball center to its ends. The added paths cancel in the weighted sum by zero divergence, provided the same path is used for each vertex. Each resulting cycle has length at most $2R+1$. A smooth local energy expanded about zero also obeys the argument if its quadratic term factors through such rows.

## Sharpness and numerical checks

Put $a=\lfloor N_p/4\rfloor$, $b=N_p/2-a$. A rectangle with these sides has excess area $d=ab-p<\min(a,b)$ by minimality. Remove d unit squares from one end of the last row, retaining perimeter. This word closes with area p. Replace the old averaged curl by $J_C/p$ in the round 6 bridge energy while retaining the mixed squares and K terms there. The new loop has leading planar curl with coefficient one in all directions, because it lies in XY and has area p. The mixed squares supply the XW and YW curl components. The second-difference K terms are higher order in the trivial sector and still bound nontrivial sectors away from zero at each fixed p. This gives two limiting speeds one. The threshold concerns the loop supplying planar stiffness. Ancillary K loops have fixed length independent of p.

Integer dynamic programming counts all planar walks by endpoint and signed area through length 40, pruning only states unable to reach the origin by that time. W cannot contribute at minimal length. For every p from 1 to 100 the first nonzero-area closure modulo p matched the formula. For p = 5, 64, 100 the first lengths were 10, 32, 40, with 160, 64, 80 rooted words respectively.

The trial along X is an exact polarization here. Let $s=2|\sin(k/2)|$. The K contribution alone gives frequency divided by s equal to s. The normalized area loop supplies $|J_C|/(ps)$ in quadrature. At p = 4096 the loop has length 256 instead of 16,384. At wavelengths 32, 128, 512 and 8192 the combined ratios are 0.19603, 0.63857, 0.97458 and 0.99990. The 32-cell test hits a zero of the loop response. The limiting light cone is not uniform in p. Run python3 run.py to regenerate results.json. Each response row contains wavelength, K-only ratio, loop-only ratio and combined ratio.

## Why total gauge invariance is weaker

Here is a constructive exception to extending the exact length obstruction to every invariant quadratic form. Use X,Y,W as unitary shift operators with $XY=ZYX$. Write $t=Z-I$, $D=(X-I,Y-I)^T$, $h=(I-ZY,X-Z)$ as a row. Then $hD=t$. Put $P=Dh-tI_2$. We have $PD=0$ and $hP=0$. There is a fixed finite matrix B of shift polynomials with $D^*B=h$. Indeed both entries of h have zero coefficient sum. Telescope each word minus identity into terms (letter minus identity) times the suffix, and use $X-I=-(X^{-1}-I)X$, similarly for Y. Replace Z throughout by the four-step commutator.

Consequently $S=-\mathrm{Herm}(BP)$, with Herm the Hermitian part, annihilates D on the right and $D^*$ on the left. On the central-trivial sector the constant term of B is the matrix with rows (0,−1) and (1,0), by matching linear coefficients. Thus S gives the ordinary planar curl square to quadratic order. For that sector P is the outer product Dh, so $P^*P$ controls the planar transverse direction off zero horizontal momentum. Near zero S is already positive on that direction. By compactness $S+cP^*P$ is positive there for a sufficiently large fixed c, including away from zero.

In a nontrivial central character, restrict temporarily to $D^*a=0$ in the planar pair. Then $\|Pa\|^2=\|Dha\|^2+|t|^2\|a\|^2$. Since both S and P kill gradients, the orthogonal complement of their closure suffices. Cauchy–Schwarz now gives positivity for $c>\|B\|/[2\sin(π/p)]$ for $p\ge2$, taking c large enough also for the trivial sector. The norm of B is bounded by a fixed coefficient sum. Embed this planar form in the three components and add the mixed squares and all three original K squares. This preserves gauge invariance, positivity, nontrivial-sector separation and both unit limiting speeds. Support remains bounded as p grows. The price is a signed local term whose positivity is established globally, plus a stabilizer whose chosen weight grows with p. This is an analytic construction, separate from the enumerated positive-loop experiment.

## A bound even for total-only invariant energies

Suppose instead the full translation-invariant stiffness is positive, annihilates gradients and has fixed finite word support with uniformly bounded coefficients as p grows. Take W momentum zero and the XY principal block. At zero central phase its constant term vanishes by applying gauge invariance at first order in momentum. Positivity for opposite momenta forces its linear term to vanish. Its quadratic part is the conventional planar curl square times $β_p\ge0$, since the symbol annihilates the momentum vector and is a homogeneous quadratic polynomial.

To see what this implies off the trivial sector put $ε=\sqrt{2π/p}$, $X=e^{εU}$, $Y=e^{εV}$ with $U=\partial_s$, $V=is$ on the real line. Their commutator phase is $e^{iε^2}$. Positivity passes to this representation. Fourier transformation in Z fixes the phase. Choosing W momentum zero and Fourier transforming the Y coordinate gives shift and multiplication by the phase ramp with an arbitrary offset. Continuity in both Fourier parameters extends positivity to every offset. Splitting the real line into lattices of spacing ε gives precisely these shifted ramps.

Expand each finite word on rapidly decreasing smooth test functions. Remainders of order three are uniform by bounded length and coefficients. With $C=[U,V]=iI$, the order-two matrix multiplying $ε^2$ must be
$$
β_p\begin{pmatrix}
-V^2&UV-2C\\ VU+2C&-U^2
\end{pmatrix}.
$$
Indeed the commuting symbol fixes every term except a constant matrix times C. Multiplying the displayed matrix by $(U,V)^T$ gives zero by centrality. Any additional matrix times C must annihilate this column by the order-three gradient identity and hence vanish. The order-by-order identity holds exactly for sufficiently large p because a finite word identity of bounded support on the quotient lifts to the infinite center once no two support elements can alias. The same identity then holds for arbitrary phase and can be expanded at zero.

On the vector $(f,-if)$ with $f=e^{-s^2/2}$ the displayed matrix acts by $-β_p$. Positivity gives $0\le-ε^2 β_p+O(ε^3)$ after normalization. Thus $β_p=O(p^{-1/2})$. A transverse Y test along X bounds the smaller squared limiting speed above by this quantity. No family in this uniformly bounded class maintains two speeds bounded away from zero. This sufficient obstruction need not give the optimal decay exponent. Auxiliary fields, singular kinetic terms and nonlocal filters lie outside the proof.
