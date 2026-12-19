# Does increasing the arithmetic period hide the extra states?

**It makes them accessible at lower frequencies.** Keep the six-neighbor graph, unit spacing and equation $i\dot\psi=L\psi+(|\psi|^2-1)\psi$ at background 1. Here L is the positive graph Laplacian. Vary only the period p of the internal area coordinate. The first angular frequency with nonconstant internal structure falls from 0.647946 at p = 32 to 0.078377 at p = 2048. At those same periods the mode-count exponent for cutoffs 0.10 to 0.20 changes from approximately 3 to 4.975.

For fixed finite p the exponent approaches 3 as the cutoff goes to zero. If p grows fast enough to keep many internal sectors accessible, the cumulative mode count per vertex instead has order five in the cutoff. The observed exponent in a specific finite window can overshoot five where a new band opens. The asymptotic order result below does not assert convergence of every local slope.

## Product of the gap and the shortest arithmetic loop

An eigenvalue λ of L gives positive linearized frequency $\omega=\sqrt{\lambda(\lambda+2)}$ by solving $\dot u=Lv,\ \dot v=-(L+2)u$ for perturbation $u+iv$. Take the sector with internal dependence $\exp(2\pi i k z/p)$. Neighbor shifts U,V in X,Y then commute up to phase $\exp(\pm 2\pi i k/p)$. Set $s=2|\sin(\pi k/p)|$. For any normalized vector f with Laplacian energy E, put $a=\|(U-I)f\|$ and $b=\|(V-I)f\|$. We have $a^2+b^2\le E$ and
$$
s|\langle f,VU f\rangle|
=|\langle f,[U-I,V-I] f\rangle|\le 2ab\le E.
$$
The inequality uses unitarity to replace the norms for adjoints by a and b. Since $\|(VU-I)f\|\le a+b$, the real part of the overlap is at least $1-E$. Consequently every sector has bottom at least $s/(1+s)$.

For k = 1 put $\theta=2\pi/p$. Use zero Y and W momentum and the trial sequence $f_n=\exp(-\theta n^2/2)$ in X. The energy in X is $\sum_n|f_{n+1}-f_n|^2$, bounded by the integral of the squared derivative by Cauchy-Schwarz on each unit interval. This integral is $\theta\sqrt{\pi/\theta}/2$. The squared norm $Z=\sum_n e^{-\theta n^2}$ equals $\sqrt{\pi/\theta}\sum_j e^{-\pi^2j^2/\theta}$ by expanding the periodized Gaussian in its Fourier series. Thus the normalized X cost is at most $\theta/2$. The Y potential is $2-2\cos(\theta n)\le\theta^2 n^2$. Its average is at most $\theta^2(-Z'/Z)\le\theta/2$ since the sum multiplying $\sqrt{\pi/\theta}$ is increasing. The trial in infinite X and zero transverse momentum can be approached by wide transverse windows. We have proved for all p greater than one that
$$
\frac{2\sin(\pi/p)}{1+2\sin(\pi/p)}\ \le\ \lambda_{\mathrm{hidden}}\ \le\ \frac{2\pi}{p}.
$$
The lower bound uses the smallest s among all nonzero sectors. Both bounds have the same leading term. The shortest closed graph path with nonzero lifted signed area has length $J_p=2\lceil 2\sqrt p\rceil$, by maximizing area at fixed perimeter. It follows that
$$
\omega_{\mathrm{hidden}}\sim\sqrt{4\pi/p},\qquad
J_p\,\omega_{\mathrm{hidden}}\longrightarrow8\sqrt\pi.
$$
At p = 1024 the product is 14.19590 against the limiting 14.17963. The loop is measured in edges. The continuous-time equation supplies no strict first nonzero arrival tick. Converting this length to a specific echo time requires a propagation model.

## Uniform bounds on cumulative modes

Let $D_p(\omega)$ count positive-frequency modes per full graph vertex up to angular frequency ω in the infinite-volume limit. It is the average over p sectors of their integrated Laplacian counts at $E=\sqrt{1+\omega^2}-1$. For $0<E<1/2$, the lower bound on sector energy permits only $O(1+pE)$ sectors because $s\ge4\min(k,p-k)/p$. Each contributes at most $C E^{3/2}$ before division by p. To see this, bound the spectral indicator by $\exp(1-L/E)$. In the walk expansion of the diagonal heat kernel each path carries unit modulus phase, so its contribution in absolute value is bounded by the zero-phase walk sum. The resulting neutral integral is bounded by a constant times $E^{3/2}$ using $4\sin^2(Q/2)\ge 4Q^2/\pi^2$ on the momentum interval.

For a matching lower estimate, take every sector of absolute principal phase at most $E/(8\pi)$. There are at least a constant times $1+pE$ of them. Tile the lattice by cubes of side $M=\lceil 4\pi/\sqrt E\rceil$. In each cube use a normalized product of Dirichlet sine waves on the interior side M−1, leaving one empty plane in every direction between supports. A local linear Y phase cancels the magnetic phase at the center X of each cube. The ordinary energy is at most $3\pi^2/M^2$. The extra Y cost is at most $(EM/(16\pi))^2$ since the remaining phase is at most EM/(16π) and the neighboring amplitude products sum to at most one. Their sum is below E. Supports have no connecting edge. The span therefore gives at least one state per cube below E by the variational principle. Boundary fractions vanish in growing boxes.

Combining both estimates gives, with constants independent of p,
$$
D_p(\omega)=\Theta\!\left(\omega^3/p+\omega^5\right).
$$
Here Θ denotes upper and lower bounds by fixed positive multiples at small ω. It is not a fitted sum of two exact functions. Multiplying by p converts to a count per base site. This does not change fixed-p slopes. At fixed p, below threshold only the neutral branch survives, and its ordinary small-momentum expansion gives the sharper equivalent $\omega^3/(6\pi^2\,2^{3/2}p)$.

## Numerical check of the crossover

The sweep uses powers of two from 32 through 2048. For the neutral sector the code bounds the two-dimensional momentum integral after integrating W exactly. The remaining function is decreasing on the positive quadrant, so opposite corner sums on an 8192 by 8192 grid give upper and lower estimates. For transverse eigenvalue x the fraction of W modes is zero for $E\le x$ and $\arccos(1-(E-x)/2)/\pi$ otherwise in this range.

For internal sector k, reduce k/p to h/q. The transverse q by q matrix has diagonal $4-2\cos(b+2\pi hj/q)$, hopping −1 and boundary twist β. Only q at least 4 are relevant after applying the sector lower bound. The characteristic determinant of this matrix minus xI has form $P(x)-2\cos(\beta)-2\cos(qb)$. The twist terms come from the two cyclic permutations. Translation by one site leaves the determinant invariant under shifting b by $2\pi h/q$. Its only possible nonconstant harmonics are therefore ±q, from products of all diagonal exponentials, each with coefficient −1. Every ordered eigenvalue ranges between its values at the two extrema of the cosine sum. Indeed for an interior level of P all q roots are real and simple, since a repeated root would lose real branches upon varying that level to one side. Each branch is thus monotone in the level.

At zero twist and b = 0 split by reflection about site zero. At β = π and $b=\pi h/q$ split by reflection about −1/2. Since q is even and h odd, these are the two needed extrema. The resulting real tridiagonal matrices are counted by Sturm pivots with bisection. If one edge is above the largest desired E it can be clipped above E with no change in that edge's contribution. The program sums the smaller and larger W fractions with weight 1/q per band, includes both conjugate sectors and divides by p. The reported ranges reflect numerical band bounds and quadrature, using ordinary floating point without certified rounding. The asymptotic arguments above are independent of this computation.

For cutoffs 0.10 and 0.20 the exponent $\log_2(D_p(0.20)/D_p(0.10))$ lies numerically between 2.968 and 3.003 for p = 32 and between 4.971 and 4.979 for p = 2048. At p = 1024 the threshold lies just above the lower cutoff, giving 5.746 to 5.771. A single slope near a threshold can be misleading.

Run python3 run.py with a C++17 compiler to regenerate results.json.
